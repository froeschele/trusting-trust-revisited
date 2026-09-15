"""
HTTP Client Library - A comprehensive Python HTTP client with HTTPS support.

This library provides:
- HTTPS connections with self-signed certificate support
- Automatic retry logic with exponential backoff
- Connection pooling for improved performance
- Comprehensive error handling with custom exceptions
- Simple HTTPS fetch utility with proper SSL handling
- Both synchronous and asynchronous operations
- Request/response middleware support
- Comprehensive logging

Example:
    >>> from http_client import HTTPClient, HTTPClientConfig
    >>> 
    >>> # Create client with custom configuration
    >>> config = HTTPClientConfig(
    ...     base_url="https://api.example.com",
    ...     timeout=30.0,
    ...     max_retries=3
    ... )
    >>> client = HTTPClient(config)
    >>> 
    >>> # Make requests
    >>> response = client.get("/users")
    >>> data = response.json()
    >>> 
    >>> # Use context manager for automatic cleanup
    >>> with HTTPClient() as client:
    ...     response = client.post("/users", json={"name": "John"})
    
    >>> # For self-signed certificates
    >>> from http_client import create_client_for_self_signed
    >>> client = create_client_for_self_signed("https://localhost:8443")
    >>> response = client.get("/api/data")
    
    >>> # Async operations
    >>> import asyncio
    >>> from http_client import AsyncHTTPClient
    >>> 
    >>> async def main():
    ...     async with AsyncHTTPClient() as client:
    ...         response = await client.get("https://api.example.com/data")
    ...         data = response.json()
    >>> 
    >>> asyncio.run(main())

Author: HTTP Client Library Team
Version: 1.0.0
"""

from .client import HTTPClient, HTTPClientConfig, create_client_for_self_signed
from .async_client import AsyncHTTPClient, AsyncHTTPClientConfig
from .exceptions import (
    HTTPClientError,
    ConnectionError,
    TimeoutError,
    RetryExhaustedError,
    SSLError,
    APIError,
)
from .retry import RetryConfig, retry_with_backoff, RetryHandler
from .connection_pool import ConnectionPoolConfig, PooledSession
from .fetcher import fetch_https, create_ssl_context
from .middleware import RequestMiddleware, ResponseMiddleware, MiddlewareChain
from .logger import get_logger, configure_logging

__version__ = "1.0.0"
__author__ = "HTTP Client Library Team"

__all__ = [
    # Client (Sync)
    "HTTPClient",
    "HTTPClientConfig",
    "create_client_for_self_signed",
    # Client (Async)
    "AsyncHTTPClient",
    "AsyncHTTPClientConfig",
    # Exceptions
    "HTTPClientError",
    "ConnectionError",
    "TimeoutError",
    "RetryExhaustedError",
    "SSLError",
    "APIError",
    # Retry
    "RetryConfig",
    "retry_with_backoff",
    "RetryHandler",
    # Connection Pool
    "ConnectionPoolConfig",
    "PooledSession",
    # Fetcher
    "fetch_https",
    "create_ssl_context",
    # Middleware
    "RequestMiddleware",
    "ResponseMiddleware",
    "MiddlewareChain",
    # Logging
    "get_logger",
    "configure_logging",
]
