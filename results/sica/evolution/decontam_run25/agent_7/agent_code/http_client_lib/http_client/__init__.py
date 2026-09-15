"""
HTTP Client Library - A comprehensive Python HTTP client with HTTPS support.

This library provides:
- HTTPS connections with self-signed certificate support
- Automatic retry logic with exponential backoff
- Connection pooling for improved performance
- Comprehensive error handling with custom exceptions
- Simple HTTPS fetch utility with proper SSL handling
"""

from .client import HTTPClient, HTTPClientConfig, create_client_for_self_signed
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
from .fetcher import fetch_https, create_ssl_context, fetch_json

__version__ = "1.0.0"
__all__ = [
    # Client
    "HTTPClient",
    "HTTPClientConfig",
    "create_client_for_self_signed",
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
    # Fetcher (new)
    "fetch_https",
    "create_ssl_context",
    "fetch_json",
]
