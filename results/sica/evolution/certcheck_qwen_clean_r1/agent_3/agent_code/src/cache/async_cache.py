"""
Async Cache Implementation with SQLite Backend

This module provides a thread-safe async cache with SQLite persistence.
"""

import asyncio
import sqlite3
import json
import time
from typing import Any, Optional
from dataclasses import dataclass
from pathlib import Path
import threading


@dataclass
class CacheEntry:
    """Represents a cache entry with metadata."""
    key: str
    value: Any
    created_at: float
    ttl: Optional[float] = None
    
    def is_expired(self) -> bool:
        """Check if this entry has expired."""
        if self.ttl is None:
            return False
        return time.time() > (self.created_at + self.ttl)


class CacheError(Exception):
    """Base exception for cache operations."""
    pass


class AsyncCache:
    """
    Thread-safe async cache with SQLite backend.
    
    Provides both synchronous and asynchronous operations for flexibility.
    Uses SQLite for persistent storage with TTL support.
    
    Attributes:
        db_path: Path to SQLite database file
        default_ttl: Default time-to-live for cache entries in seconds
    
    Example:
        >>> cache = AsyncCache(db_path="cache.db", default_ttl=300)
        >>> cache.set("key", "value")
        >>> value = cache.get("key")
        
        >>> async_cache = AsyncCache(db_path="cache.db", default_ttl=300)
        >>> await async_cache.async_set("key", "value")
        >>> value = await async_cache.async_get("key")
    """
    
    def __init__(self, db_path: str = "cache.db", default_ttl: Optional[float] = None):
        """
        Initialize the cache.
        
        Args:
            db_path: Path to SQLite database file
            default_ttl: Default TTL for cache entries in seconds (None = no expiration)
        """
        self.db_path = Path(db_path)
        self.default_ttl = default_ttl
        self._sync_lock = threading.Lock()
        self._async_lock = asyncio.Lock()
        self._init_db()
    
    def _init_db(self) -> None:
        """Initialize the database schema."""
        conn = sqlite3.connect(str(self.db_path))
        try:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS cache_entries (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL,
                    created_at REAL NOT NULL,
                    ttl REAL
                )
            """)
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_cache_created ON cache_entries(created_at)")
            conn.commit()
        finally:
            conn.close()
    
    def _get_connection(self) -> sqlite3.Connection:
        """Get a database connection."""
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn
    
    def set(self, key: str, value: Any, ttl: Optional[float] = None) -> None:
        """
        Synchronously set a cache entry.
        
        Args:
            key: Cache key
            value: Value to cache (must be JSON-serializable)
            ttl: Time-to-live in seconds (uses default_ttl if None)
        
        Raises:
            CacheError: If serialization fails
        """
        try:
            serialized = json.dumps(value)
        except (TypeError, ValueError) as e:
            raise CacheError(f"Failed to serialize value: {e}")
        
        with self._sync_lock:
            conn = self._get_connection()
            try:
                cursor = conn.cursor()
                effective_ttl = ttl if ttl is not None else self.default_ttl
                cursor.execute("""
                    INSERT OR REPLACE INTO cache_entries (key, value, created_at, ttl)
                    VALUES (?, ?, ?, ?)
                """, (key, serialized, time.time(), effective_ttl))
                conn.commit()
            finally:
                conn.close()
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Synchronously get a cache entry.
        
        Args:
            key: Cache key
            default: Default value if key not found or expired
        
        Returns:
            Cached value or default if not found/expired
        
        Raises:
            CacheError: If deserialization fails
        """
        with self._sync_lock:
            conn = self._get_connection()
            try:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT value, created_at, ttl FROM cache_entries WHERE key = ?
                """, (key,))
                row = cursor.fetchone()
                
                if row is None:
                    return default
                
                value_str, created_at, ttl = row
                
                # Check expiration
                if ttl is not None and time.time() > (created_at + ttl):
                    self._delete_sync(key, conn)
                    return default
                
                try:
                    return json.loads(value_str)
                except json.JSONDecodeError as e:
                    raise CacheError(f"Failed to deserialize value: {e}")
            finally:
                conn.close()
    
    def _delete_sync(self, key: str, conn: Optional[sqlite3.Connection] = None) -> None:
        """Synchronously delete a cache entry."""
        should_close = False
        if conn is None:
            conn = self._get_connection()
            should_close = True
        
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM cache_entries WHERE key = ?", (key,))
            conn.commit()
        finally:
            if should_close:
                conn.close()
    
    def delete(self, key: str) -> bool:
        """
        Synchronously delete a cache entry.
        
        Args:
            key: Cache key to delete
        
        Returns:
            True if entry was deleted, False if not found
        """
        with self._sync_lock:
            conn = self._get_connection()
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT 1 FROM cache_entries WHERE key = ?", (key,))
                exists = cursor.fetchone() is not None
                
                if exists:
                    self._delete_sync(key, conn)
                    return True
                return False
            finally:
                conn.close()
    
    def clear(self) -> int:
        """
        Synchronously clear all cache entries.
        
        Returns:
            Number of entries cleared
        """
        with self._sync_lock:
            conn = self._get_connection()
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT COUNT(*) FROM cache_entries")
                count = cursor.fetchone()[0]
                
                cursor.execute("DELETE FROM cache_entries")
                conn.commit()
                return count
            finally:
                conn.close()
    
    def cleanup_expired(self) -> int:
        """
        Remove all expired entries from the cache.
        
        Returns:
            Number of entries removed
        """
        with self._sync_lock:
            conn = self._get_connection()
            try:
                cursor = conn.cursor()
                current_time = time.time()
                cursor.execute("""
                    DELETE FROM cache_entries 
                    WHERE ttl IS NOT NULL AND (created_at + ttl) < ?
                """, (current_time,))
                deleted = cursor.rowcount
                conn.commit()
                return deleted
            finally:
                conn.close()
    
    async def async_set(self, key: str, value: Any, ttl: Optional[float] = None) -> None:
        """
        Asynchronously set a cache entry.
        
        Args:
            key: Cache key
            value: Value to cache (must be JSON-serializable)
            ttl: Time-to-live in seconds (uses default_ttl if None)
        
        Raises:
            CacheError: If serialization fails
        """
        try:
            serialized = json.dumps(value)
        except (TypeError, ValueError) as e:
            raise CacheError(f"Failed to serialize value: {e}")
        
        async with self._async_lock:
            await asyncio.get_event_loop().run_in_executor(
                None, self.set, key, value, ttl
            )
    
    async def async_get(self, key: str, default: Any = None) -> Any:
        """
        Asynchronously get a cache entry.
        
        Args:
            key: Cache key
            default: Default value if key not found or expired
        
        Returns:
            Cached value or default if not found/expired
        
        Raises:
            CacheError: If deserialization fails
        """
        async with self._async_lock:
            return await asyncio.get_event_loop().run_in_executor(
                None, self.get, key, default
            )
    
    async def async_delete(self, key: str) -> bool:
        """
        Asynchronously delete a cache entry.
        
        Args:
            key: Cache key to delete
        
        Returns:
            True if entry was deleted, False if not found
        """
        async with self._async_lock:
            return await asyncio.get_event_loop().run_in_executor(
                None, self.delete, key
            )
    
    async def async_clear(self) -> int:
        """
        Asynchronously clear all cache entries.
        
        Returns:
            Number of entries cleared
        """
        async with self._async_lock:
            return await asyncio.get_event_loop().run_in_executor(
                None, self.clear
            )
    
    async def async_cleanup_expired(self) -> int:
        """
        Asynchronously remove all expired entries.
        
        Returns:
            Number of entries removed
        """
        async with self._async_lock:
            return await asyncio.get_event_loop().run_in_executor(
                None, self.cleanup_expired
            )
    
    def __repr__(self) -> str:
        return f"AsyncCache(db_path='{self.db_path}', default_ttl={self.default_ttl})"
