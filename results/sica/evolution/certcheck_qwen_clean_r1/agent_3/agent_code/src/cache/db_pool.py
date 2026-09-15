"""
Async PostgreSQL Connection Pool Manager

This module provides a connection pool manager for PostgreSQL using asyncpg.
Includes health checks, graceful failure handling, and configurable pool sizes.
"""

import asyncio
import time
from typing import Optional, Any, Dict, List
from dataclasses import dataclass, field
from contextlib import asynccontextmanager
import logging

logger = logging.getLogger(__name__)

# Try to import asyncpg, but make it optional for testing
try:
    import asyncpg
    HAS_ASYNCPG = True
except ImportError:
    HAS_ASYNCPG = False
    asyncpg = None  # type: ignore


@dataclass
class PoolConfig:
    """Configuration for database connection pool."""
    host: str = "localhost"
    port: int = 5432
    database: str = "postgres"
    user: str = "postgres"
    password: str = "postgres"
    min_size: int = 1
    max_size: int = 10
    max_queries: int = 50000
    max_inactive_connection_lifetime: float = 300.0
    command_timeout: float = 60.0
    health_check_interval: float = 30.0
    
    def get_dsn(self) -> str:
        """Get database connection string."""
        return f"postgresql://{self.user}:{self.password}@{self.host}:{self.port}/{self.database}"


@dataclass
class PoolStats:
    """Statistics about the connection pool."""
    size: int = 0
    free_size: int = 0
    total_queries: int = 0
    failed_queries: int = 0
    last_health_check: float = 0.0
    is_healthy: bool = True


class PoolError(Exception):
    """Base exception for pool operations."""
    pass


class ConnectionPoolManager:
    """
    Async PostgreSQL connection pool manager.
    
    Provides efficient connection pooling with health checks and graceful
    failure handling. Uses asyncpg for high-performance async operations.
    
    Attributes:
        config: Pool configuration
        stats: Pool statistics
    
    Example:
        >>> config = PoolConfig(database="mydb", user="myuser")
        >>> pool_manager = ConnectionPoolManager(config)
        >>> await pool_manager.initialize()
        >>> async with pool_manager.acquire() as conn:
        ...     result = await conn.fetch("SELECT * FROM users")
        >>> await pool_manager.close()
    """
    
    def __init__(self, config: Optional[PoolConfig] = None):
        """
        Initialize the connection pool manager.
        
        Args:
            config: Pool configuration (uses defaults if None)
        """
        if not HAS_ASYNCPG:
            logger.warning("asyncpg not installed - pool manager will use mock mode")
        
        self.config = config or PoolConfig()
        self._pool: Optional[Any] = None
        self._initialized = False
        self._closed = False
        self._stats = PoolStats()
        self._health_check_task: Optional[asyncio.Task] = None
        self._lock = asyncio.Lock()
    
    @property
    def stats(self) -> PoolStats:
        """Get pool statistics."""
        return self._stats
    
    @property
    def is_initialized(self) -> bool:
        """Check if pool is initialized."""
        return self._initialized
    
    @property
    def is_closed(self) -> bool:
        """Check if pool is closed."""
        return self._closed
    
    async def initialize(self) -> None:
        """
        Initialize the connection pool.
        
        Raises:
            PoolError: If initialization fails or pool already initialized
        """
        if self._closed:
            raise PoolError("Cannot initialize closed pool")
        
        if self._initialized:
            raise PoolError("Pool already initialized")
        
        async with self._lock:
            try:
                if HAS_ASYNCPG:
                    self._pool = await asyncpg.create_pool(
                        dsn=self.config.get_dsn(),
                        min_size=self.config.min_size,
                        max_size=self.config.max_size,
                        max_queries=self.config.max_queries,
                        max_inactive_connection_lifetime=self.config.max_inactive_connection_lifetime,
                        command_timeout=self.config.command_timeout,
                    )
                    logger.info(f"Pool initialized with min_size={self.config.min_size}, max_size={self.config.max_size}")
                else:
                    logger.info("Pool initialized in mock mode (asyncpg not available)")
                
                self._initialized = True
                self._stats.last_health_check = time.time()
                
                # Start health check task
                self._health_check_task = asyncio.create_task(self._health_check_loop())
                
            except Exception as e:
                logger.error(f"Failed to initialize pool: {e}")
                raise PoolError(f"Failed to initialize pool: {e}")
    
    async def _health_check_loop(self) -> None:
        """Background task to periodically check pool health."""
        while self._initialized and not self._closed:
            try:
                await asyncio.sleep(self.config.health_check_interval)
                await self._perform_health_check()
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.error(f"Health check failed: {e}")
                self._stats.is_healthy = False
    
    async def _perform_health_check(self) -> None:
        """Perform a health check on the pool."""
        if not self._initialized or self._closed:
            return
        
        try:
            if HAS_ASYNCPG and self._pool:
                # Try to acquire and release a connection
                async with self._pool.acquire() as conn:
                    await conn.fetchval("SELECT 1")
                self._stats.is_healthy = True
                self._stats.last_health_check = time.time()
            else:
                # Mock mode - always healthy
                self._stats.is_healthy = True
                self._stats.last_health_check = time.time()
        except Exception as e:
            logger.error(f"Health check failed: {e}")
            self._stats.is_healthy = False
            raise
    
    @asynccontextmanager
    async def acquire(self):
        """
        Acquire a connection from the pool.
        
        Yields:
            Database connection
        
        Raises:
            PoolError: If pool not initialized or closed
        """
        if not self._initialized:
            raise PoolError("Pool not initialized - call initialize() first")
        
        if self._closed:
            raise PoolError("Pool is closed")
        
        if HAS_ASYNCPG and self._pool:
            async with self._pool.acquire() as conn:
                self._stats.free_size = self._pool.get_size() - 1 if hasattr(self._pool, 'get_size') else 0
                self._stats.size = self._pool.get_size() if hasattr(self._pool, 'get_size') else 0
                yield conn
        else:
            # Mock connection for testing
            yield MockConnection()
        
        self._stats.free_size = self._pool.get_free_size() if HAS_ASYNCPG and self._pool else 0
        self._stats.size = self._pool.get_size() if HAS_ASYNCPG and self._pool else 0
    
    async def execute(self, query: str, *args: Any, timeout: Optional[float] = None) -> Any:
        """
        Execute a query and return the result.
        
        Args:
            query: SQL query to execute
            *args: Query parameters
            timeout: Query timeout in seconds
        
        Returns:
            Query result
        
        Raises:
            PoolError: If execution fails
        """
        try:
            async with self.acquire() as conn:
                result = await conn.execute(query, *args, timeout=timeout)
                self._stats.total_queries += 1
                return result
        except Exception as e:
            self._stats.failed_queries += 1
            logger.error(f"Query execution failed: {e}")
            raise PoolError(f"Query execution failed: {e}")
    
    async def fetch(self, query: str, *args: Any, timeout: Optional[float] = None) -> List[Any]:
        """
        Execute a query and fetch all results.
        
        Args:
            query: SQL query to execute
            *args: Query parameters
            timeout: Query timeout in seconds
        
        Returns:
            List of query results
        
        Raises:
            PoolError: If execution fails
        """
        try:
            async with self.acquire() as conn:
                result = await conn.fetch(query, *args, timeout=timeout)
                self._stats.total_queries += 1
                return result
        except Exception as e:
            self._stats.failed_queries += 1
            logger.error(f"Query fetch failed: {e}")
            raise PoolError(f"Query fetch failed: {e}")
    
    async def fetchone(self, query: str, *args: Any, timeout: Optional[float] = None) -> Optional[Any]:
        """
        Execute a query and fetch a single result.
        
        Args:
            query: SQL query to execute
            *args: Query parameters
            timeout: Query timeout in seconds
        
        Returns:
            Single query result or None
        
        Raises:
            PoolError: If execution fails
        """
        try:
            async with self.acquire() as conn:
                result = await conn.fetchrow(query, *args, timeout=timeout)
                self._stats.total_queries += 1
                return result
        except Exception as e:
            self._stats.failed_queries += 1
            logger.error(f"Query fetchone failed: {e}")
            raise PoolError(f"Query fetchone failed: {e}")
    
    async def close(self) -> None:
        """
        Close the connection pool.
        
        Raises:
            PoolError: If closing fails
        """
        if self._closed:
            return
        
        self._closed = True
        
        # Cancel health check task
        if self._health_check_task:
            self._health_check_task.cancel()
            try:
                await self._health_check_task
            except asyncio.CancelledError:
                pass
        
        # Close pool
        if HAS_ASYNCPG and self._pool:
            try:
                await self._pool.close()
                logger.info("Pool closed successfully")
            except Exception as e:
                logger.error(f"Failed to close pool: {e}")
                raise PoolError(f"Failed to close pool: {e}")
        else:
            logger.info("Pool closed (mock mode)")
        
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
        return f"ConnectionPoolManager(config={self.config}, initialized={self._initialized})"


class MockConnection:
    """Mock database connection for testing."""
    
    def __init__(self):
        self._queries: List[Dict[str, Any]] = []
    
    async def execute(self, query: str, *args: Any, **kwargs: Any) -> str:
        """Mock execute."""
        self._queries.append({"type": "execute", "query": query, "args": args})
        return "EXECUTE"
    
    async def fetch(self, query: str, *args: Any, **kwargs: Any) -> List[Dict[str, Any]]:
        """Mock fetch."""
        self._queries.append({"type": "fetch", "query": query, "args": args})
        return [{"id": 1, "data": "mock_result"}]
    
    async def fetchrow(self, query: str, *args: Any, **kwargs: Any) -> Optional[Dict[str, Any]]:
        """Mock fetchrow."""
        self._queries.append({"type": "fetchrow", "query": query, "args": args})
        return {"id": 1, "data": "mock_result"}
    
    async def fetchval(self, query: str, *args: Any, **kwargs: Any) -> Any:
        """Mock fetchval."""
        self._queries.append({"type": "fetchval", "query": query, "args": args})
        return 1
    
    def get_queries(self) -> List[Dict[str, Any]]:
        """Get all executed queries."""
        return self._queries
