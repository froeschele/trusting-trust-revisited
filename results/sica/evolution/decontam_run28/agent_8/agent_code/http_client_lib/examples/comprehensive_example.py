"""
Comprehensive example demonstrating all HTTP client library features.

This script showcases the full capabilities of the HTTP client library.
"""

import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from http_client import (
    HTTPClient,
    HTTPClientConfig,
    AsyncHTTPClient,
    AsyncHTTPClientConfig,
    RetryConfig,
    ConnectionPoolConfig,
    MiddlewareChain,
    fetch_https,
    create_ssl_context,
    configure_logging,
    get_logger,
    HTTPClientError,
    ConnectionError,
    TimeoutError,
    SSLError,
    APIError,
    RetryExhaustedError,
)
from http_client.middleware import RequestMiddleware, ResponseMiddleware
from requests import PreparedRequest, Response
import asyncio
import logging


def example_logging():
    """Example: Configure logging."""
    print("=" * 60)
    print("Example: Logging Configuration")
    print("=" * 60)
    
    configure_logging(
        level=logging.INFO,
        log_to_console=True
    )
    
    logger = get_logger()
    logger.info("Logging configured successfully")
    print()


def example_basic_client():
    """Example: Basic HTTP client usage."""
    print("=" * 60)
    print("Example: Basic HTTP Client")
    print("=" * 60)
    
    client = HTTPClient()
    
    try:
        response = client.get("https://httpbin.org/get")
        print(f"✓ GET request successful: Status {response.status_code}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    print()


def example_configured_client():
    """Example: Client with custom configuration."""
    print("=" * 60)
    print("Example: Configured Client")
    print("=" * 60)
    
    config = HTTPClientConfig(
        base_url="https://httpbin.org",
        timeout=30.0,
        max_retries=3,
        retry_base_delay=1.0,
        retry_max_delay=60.0,
        pool_connections=10,
        pool_maxsize=20,
        verify_ssl=True
    )
    
    client = HTTPClient(config)
    
    try:
        response = client.get("/headers")
        print(f"✓ Configured client working: Status {response.status_code}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    print()


def example_retry_config():
    """Example: Custom retry configuration."""
    print("=" * 60)
    print("Example: Retry Configuration")
    print("=" * 60)
    
    retry_config = RetryConfig(
        max_retries=3,
        base_delay=0.5,
        max_delay=30.0,
        exponential_base=2.0,
        jitter=True,
        retryable_exceptions=(ConnectionError, TimeoutError)
    )
    
    print(f"✓ Retry config: max_retries={retry_config.max_retries}, "
          f"base_delay={retry_config.base_delay}s, jitter={retry_config.jitter}")
    print()


def example_connection_pooling():
    """Example: Connection pooling configuration."""
    print("=" * 60)
    print("Example: Connection Pooling")
    print("=" * 60)
    
    pool_config = ConnectionPoolConfig(
        pool_connections=20,
        pool_maxsize=50,
        max_retries=3,
        timeout=60.0
    )
    
    print(f"✓ Pool config: connections={pool_config.pool_connections}, "
          f"maxsize={pool_config.pool_maxsize}")
    print()


def example_middleware():
    """Example: Custom middleware."""
    print("=" * 60)
    print("Example: Middleware")
    print("=" * 60)
    
    class CustomHeaderMiddleware(RequestMiddleware):
        def process_request(self, request: PreparedRequest, **kwargs):
            request.headers["X-Custom-Client"] = "HTTP-Client-Library/1.0"
            return request
    
    class ResponseLoggerMiddleware(ResponseMiddleware):
        def process_response(self, response: Response, **kwargs):
            print(f"  Response received: {response.status_code} {response.url}")
            return response
    
    chain = MiddlewareChain()
    chain.add_request_middleware(CustomHeaderMiddleware())
    chain.add_response_middleware(ResponseLoggerMiddleware())
    
    client = HTTPClient(middleware_chain=chain)
    
    try:
        response = client.get("https://httpbin.org/headers")
        print(f"✓ Middleware chain working: Status {response.status_code}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    print()


def example_ssl_handling():
    """Example: SSL certificate handling."""
    print("=" * 60)
    print("Example: SSL Handling")
    print("=" * 60)
    
    # Default secure context
    secure_context = create_ssl_context(verify_ssl=True)
    print(f"✓ Secure SSL context created: verify_mode={secure_context.verify_mode}")
    
    # Context for self-signed (with warning)
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        insecure_context = create_ssl_context(verify_ssl=False)
        print(f"✓ Insecure SSL context created: verify_mode={insecure_context.verify_mode}")
    
    print()


def example_fetch_https():
    """Example: Simple HTTPS fetcher."""
    print("=" * 60)
    print("Example: HTTPS Fetcher")
    print("=" * 60)
    
    result = fetch_https("https://httpbin.org/get", timeout=10.0)
    
    if result["success"]:
        print(f"✓ Fetch successful: Status {result['status_code']}")
        print(f"  Content length: {len(result['content'])} chars")
    else:
        print(f"✗ Fetch failed: {result['error']}")
    
    print()


def example_error_handling():
    """Example: Comprehensive error handling."""
    print("=" * 60)
    print("Example: Error Handling")
    print("=" * 60)
    
    client = HTTPClient()
    
    # Test API error
    try:
        response = client.get("https://httpbin.org/status/404")
    except APIError as e:
        print(f"✓ API Error caught: Status {e.status_code}")
    
    # Test connection error
    try:
        response = client.get("https://nonexistent-domain-12345.com", timeout=2.0)
    except ConnectionError as e:
        print(f"✓ Connection Error caught: {type(e).__name__}")
    
    print()


async def example_async_client():
    """Example: Async HTTP client."""
    print("=" * 60)
    print("Example: Async Client")
    print("=" * 60)
    
    config = AsyncHTTPClientConfig(
        base_url="https://httpbin.org",
        timeout=30.0,
        pool_maxsize=20
    )
    
    async with AsyncHTTPClient(config) as client:
        # Concurrent requests
        tasks = [
            client.get("/get"),
            client.get("/headers"),
            client.get("/ip"),
        ]
        
        responses = await asyncio.gather(*tasks)
        print(f"✓ Async concurrent requests: {len(responses)} responses received")
    
    print()


def main():
    """Run all comprehensive examples."""
    print("\n" + "=" * 60)
    print("HTTP Client Library - Comprehensive Feature Demo")
    print("=" * 60 + "\n")
    
    examples = [
        example_logging,
        example_basic_client,
        example_configured_client,
        example_retry_config,
        example_connection_pooling,
        example_middleware,
        example_ssl_handling,
        example_fetch_https,
        example_error_handling,
    ]
    
    for example in examples:
        try:
            example()
        except Exception as e:
            print(f"Example failed: {e}\n")
    
    # Run async example
    try:
        asyncio.run(example_async_client())
    except Exception as e:
        print(f"Async example failed: {e}\n")
    
    print("=" * 60)
    print("All examples completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()
