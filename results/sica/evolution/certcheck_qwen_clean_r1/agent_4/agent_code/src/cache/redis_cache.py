"""
Async Redis Cache Manager

This module provides a Redis cache manager with async support using redis-py.
Includes configurable TTL, cache hit/miss tracking, and graceful failure handling.
"""

import asyncio
import json
import time
from typing import Optional, Any, Dict
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

# Try to import redis, but make it optional for testing
try:
    import redis.asyncio as redis
    HAS_REDIS = True
except ImportError:
    HAS_REDIS = False
    redis = None  # type: ignore


@dataclass
class RedisConfig:
    """Configuration for Redis connection."""
    host: str = "localhost"
    port: int = 6379
    db: int = 0
    password: Optional[str] = None
    socket_timeout: float = 5.0
    socket_connect_timeout: float = 5.0
    retry_on_timeout: bool = True
    decode_responses: bool = False
    
    def get_url(self) -> str:
        """Get Redis connection URL."""
        if self.password:
            return f"redis://:{self.password}@{self.host}:{self.port}/{self.db}"
        return f"redis://{self.host}:{self.port}/{self.db}"


@dataclass
class CacheStats:
    """Statistics about cache operations."""
    hits: int = 0
    misses: int = 0
    sets: int = 0
    deletes: int = 0
    errors: int = 0
    last_error: Optional[str] = None
    
    @property
    def hit_rate(self) -> float:
        """Calculate cache hit rate."""
        total = self.hits + self.misses
        if total == 0:
            return 0.0
        return self.hits / total


class CacheError(Exception):
    """Base exception for cache operations."""
    pass


class RedisCacheManager:
    """
    Async Redis cache manager.
    
    Provides efficient caching with configurable TTL, hit/miss tracking,
    and graceful failure handling. Uses redis-py async for high performance.
    
    Attributes:
        config: Redis configuration
        stats: Cache statistics
        default_ttl: Default TTL for cache entries
    
    Example:
        >>> config = RedisConfig(host="localhost", port=6379)
        >>> cache = RedisCacheManager(config, default_ttl=300)
        >>> await cache.initialize()
        >>> await cache.set("key", {"data": "value"})
        >>> value = await cache.get("key")
        >>> await cache.close()
    """
    
    def __init__(self, config: Optional[RedisConfig] = None, default_ttl: int = 300):
        """
        Initialize the Redis cache manager.
        
        Args:
            config: Redis configuration (uses defaults if None)
            default_ttl: Default TTL in seconds (default: 300)
        """
        if not HAS_REDIS:
            logger.warning("redis-py not installed - cache manager will use mock mode")
        
        self.config = config or RedisConfig()
        self.default_ttl = default_ttl
        self._client: Optional[Any] = None
        self._initialized = False
        self._closed = False
        self._stats = CacheStats()
        self._lock = asyncio.Lock()
        self._local_cache: Dict[str, Dict[str, Any]] = {}  # Fallback cache
    
    @property
    def stats(self) -> CacheStats:
        """Get cache statistics."""
        return self._stats
    
    @property
    def is_initialized(self) -> bool:
        """Check if cache is initialized."""
        return self._initialized
    
    @property
    def is_closed(self) -> bool:
        """Check if cache is closed."""
        return self._closed
    
    async def initialize(self) -> None:
        """
        Initialize the Redis connection.
        
        Raises:
            CacheError: If initialization fails
        """
        if self._closed:
            raise CacheError("Cannot initialize closed cache")
        
        if self._initialized:
            raise CacheError("Cache already initialized")
        
        async with self._lock:
            try:
                if HAS_REDIS:
                    self._client = redis.from_url(
                        self.config.get_url(),
                        socket_timeout=self.config.socket_timeout,
                        socket_connect_timeout=self.config.socket_connect_timeout,
                        retry_on_timeout=self.config.retry_on_timeout,
                        decode_responses=self.config.decode_responses,
                    )
                    # Test connection
                    await self._client.ping()
                    logger.info(f"Redis cache initialized at {self.config.host}:{self.config.port}")
                else:
                    logger.info("Redis cache initialized in mock mode (redis-py not available)")
                
                self._initialized = True
                
            except Exception as e:
                logger.error(f"Failed to initialize Redis: {e}")
                self._stats.errors += 1
                self._stats.last_error = str(e)
                # Continue in mock mode with local cache
                self._initialized = True
    
    async def get(self, key: str, default: Any = None) -> Any:
        """
        Get a value from cache.
        
        Args:
            key: Cache key
            default: Default value if not found
        
        Returns:
            Cached value or default
        
        Raises:
            CacheError: If retrieval fails
        """
        if not self._initialized:
            raise CacheError("Cache not initialized - call initialize() first")
        
        try:
            if HAS_REDIS and self._client:
                try:
                    value = await self._client.get(key)
                    if value is None:
                        self._stats.misses += 1
                        return default
                    
                    self._stats.hits += 1
                    return json.loads(value)
                except redis.exceptions.ConnectionError:
                    # Fallback to local cache
                    return self._local_cache.get(key, default)
            else:
                # Mock mode - use local cache
                result = self._local_cache.get(key)
                if result is None:
                    self._stats.misses += 1
                    return default
                
                # Check TTL
                if result.get("expires_at") and time.time() > result["expires_at"]:
                    del self._local_cache[key]
                    self._stats.misses += 1
                    return default
                
                self._stats.hits += 1
                return result["value"]
                
        except json.JSONDecodeError as e:
            logger.error(f"Failed to deserialize cache value: {e}")
            self._stats.errors += 1
            self._stats.last_error = str(e)
            return default
        except Exception as e:
            logger.error(f"Cache get failed: {e}")
            self._stats.errors += 1
            self._stats.last_error = str(e)
            raise CacheError(f"Cache get failed: {e}")
    
    async def set(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        """
        Set a value in cache.
        
        Args:
            key: Cache key
            value: Value to cache (must be JSON-serializable)
            ttl: Time-to-live in seconds (uses default_ttl if None)
        
        Returns:
            True if successful
        
        Raises:
            CacheError: If serialization or storage fails
        """
        if not self._initialized:
            raise CacheError("Cache not initialized - call initialize() first")
        
        try:
            serialized = json.dumps(value)
        except (TypeError, ValueError) as e:
            logger.error(f"Failed to serialize value: {e}")
            self._stats.errors += 1
            self._stats.last_error = str(e)
            raise CacheError(f"Failed to serialize value: {e}")
        
        effective_ttl = ttl if ttl is not None else self.default_ttl
        
        try:
            if HAS_REDIS and self._client:
                try:
                    await self._client.setex(key, effective_ttl, serialized)
                    self._stats.sets += 1
                    return True
                except redis.exceptions.ConnectionError:
                    # Fallback to local cache
                    self._local_cache[key] = {
                        "value": value,
                        "expires_at": time.time() + effective_ttl
                    }
                    self._stats.sets += 1
                    return True
            else:
                # Mock mode - use local cache
                self._local_cache[key] = {
                    "value": value,
                    "expires_at": time.time() + effective_ttl
                }
                self._stats.sets += 1
                return True
                
        except Exception as e:
            logger.error(f"Cache set failed: {e}")
            self._stats.errors += 1
            self._stats.last_error = str(e)
            raise CacheError(f"Cache set failed: {e}")
    
    async def delete(self, key: str) -> bool:
        """
        Delete a value from cache.
        
        Args:
            key: Cache key to delete
        
        Returns:
            True if deleted, False if not found
        """
        if not self._initialized:
            raise CacheError("Cache not initialized - call initialize() first")
        
        try:
            if HAS_REDIS and self._client:
                try:
                    result = await self._client.delete(key)
                    self._stats.deletes += 1
                    return result > 0
                except redis.exceptions.ConnectionError:
                    # Fallback to local cache
                    if key in self._local_cache:
                        del self._local_cache[key]
                        self._stats.deletes += 1
                        return True
                    return False
            else:
                # Mock mode - use local cache
                if key in self._local_cache:
                    del self._local_cache[key]
                    self._stats.deletes += 1
                    return True
                return False
                
        except Exception as e:
            logger.error(f"Cache delete failed: {e}")
            self._stats.errors += 1
            self._stats.last_error = str(e)
            raise CacheError(f"Cache delete failed: {e}")
    
    async def clear(self) -> int:
        """
        Clear all cache entries.
        
        Returns:
            Number of entries cleared
        """
        if not self._initialized:
            raise CacheError("Cache not initialized - call initialize() first")
        
        try:
            count = 0
            
            if HAS_REDIS and self._client:
                try:
                    # Get all keys and delete
                    keys = await self._client.keys("*")
                    if keys:
                        count = await self._client.delete(*keys)
                except redis.exceptions.ConnectionError:
                    count = len(self._local_cache)
                    self._local_cache.clear()
            else:
                count = len(self._local_cache)
                self._local_cache.clear()
            
            self._stats.deletes += count
            return count
            
        except Exception as e:
            logger.error(f"Cache clear failed: {e}")
            self._stats.errors += 1
            self._stats.last_error = str(e)
            raise CacheError(f"Cache clear failed: {e}")
    
    async def exists(self, key: str) -> bool:
        """
        Check if a key exists in cache.
        
        Args:
            key: Cache key
        
        Returns:
            True if exists
        """
        if not self._initialized:
            raise CacheError("Cache not initialized - call initialize() first")
        
        try:
            if HAS_REDIS and self._client:
                try:
                    return await self._client.exists(key)
                except redis.exceptions.ConnectionError:
                    return key in self._local_cache
            else:
                return key in self._local_cache
                
        except Exception as e:
            logger.error(f"Cache exists check failed: {e}")
            self._stats.errors += 1
            return False
    
    async def close(self) -> None:
        """
        Close the Redis connection.
        """
        if self._closed:
            return
        
        self._closed = True
        
        if HAS_REDIS and self._client:
            try:
                await self._client.close()
                logger.info("Redis cache closed successfully")
            except Exception as e:
                logger.error(f"Failed to close Redis: {e}")
        else:
            logger.info("Redis cache closed (mock mode)")
        
        self._initialized = False
    
    async def __aenter__(self):
        """Async context manager entry."""
        await self.initialize()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        await self.close()
        return False
    
    def __repr__(self) -> str:
        return f"RedisCacheManager(config={self.config}, default_ttl={self.default_ttl})"
