"""
Thread-Safe Async Cache with Database Integration

This module provides a production-ready cache implementation with:
- Thread-safe concurrent read/write operations
- Async/await support for non-blocking operations
- SQLite database integration for persistent storage
- TTL (time-to-live) support for cache entries
- Comprehensive CRUD operations (get, set, delete, clear)

Example usage:
    # Synchronous usage
    cache = AsyncCache(db_path="cache.db", default_ttl=300)
    cache.set("key", "value")
    value = cache.get("key")
    
    # Asynchronous usage
    async_cache = AsyncCache(db_path="cache.db", default_ttl=300)
    await async_cache.async_set("key", "value")
    value = await async_cache.async_get("key")
"""

from .async_cache import AsyncCache, CacheEntry, CacheError

__all__ = ["AsyncCache", "CacheEntry", "CacheError"]
