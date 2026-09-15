# HTTP Client Library

A comprehensive Python HTTP client library with SSL handling, connection pooling, and retry logic.

## Features

- **HTTP Client Core**: Full-featured HTTP client with GET, POST, PUT, DELETE, PATCH, HEAD, and OPTIONS methods
- **SSL/TLS Support**: Certificate verification, custom CA bundles, and self-signed certificate support
- **Connection Pooling**: Efficient connection reuse with configurable pool sizes and timeouts
- **Retry Logic**: Automatic retries with exponential backoff and jitter
- **Async Support**: Both synchronous and asynchronous operations
- **Middleware**: Request/response middleware for authentication, logging, and more
- **Comprehensive Logging**: Built-in logging with configurable levels and outputs
- **Error Handling**: Custom exception hierarchy for detailed error reporting

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

### Basic Usage

```python
from http_client import HTTPClient, HTTPClientConfig

# Create client with default configuration
client = HTTPClient()

# Make a GET request
response = client.get("https://api.example.com/users")
data = response.json()

# Make a POST request
response = client.post(
    "https://api.example.com/users",
    json={"name": "John", "email": "john@example.com"}
)
```

### Using Base URL

```python
from http_client import HTTPClient, HTTPClientConfig

# Configure with base URL
config = HTTPClientConfig(
    base_url="https://api.example.com",
    timeout=30.0,
    max_retries=3
)
client = HTTPClient(config)

# Now you can use relative endpoints
response = client.get("/users")  # Full URL: https://api.example.com/users
response = client.post("/users", json={"name": "Jane"})
```

### Context Manager

```python
from http_client import HTTPClient

# Automatically closes connections when done
with HTTPClient() as client:
    response = client.get("https://api.example.com/data")
    data = response.json()
```

## SSL/TLS Configuration

### Default Secure Behavior

By default, the client verifies SSL certificates:

```python
from http_client import HTTPClient

client = HTTPClient()  # verify_ssl=True by default
response = client.get("https://api.example.com")
```

### Custom CA Bundle

```python
from http_client import fetch_https, create_ssl_context

# Create SSL context with custom CA bundle
ssl_context = create_ssl_context(ca_bundle="/path/to/ca-bundle.crt")

# Use with fetch_https
result = fetch_https(
    "https://internal.example.com/api",
    ca_bundle="/path/to/ca-bundle.crt"
)
```

### Self-Signed Certificates

For development/testing with self-signed certificates:

```python
from http_client import create_client_for_self_signed

# Convenience function for self-signed certs
client = create_client_for_self_signed(
    base_url="https://localhost:8443",
    timeout=15.0,
    max_retries=3
)

response = client.get("/api/data")
```

Or manually:

```python
from http_client import HTTPClient, HTTPClientConfig

config = HTTPClientConfig(
    base_url="https://localhost:8443",
    verify_ssl=False  # ⚠️ Only for development/testing
)
client = HTTPClient(config)
```

## Connection Pooling

Configure connection pooling for better performance:

```python
from http_client import HTTPClient, HTTPClientConfig

config = HTTPClientConfig(
    pool_connections=20,      # Number of connection pools
    pool_maxsize=50,          # Max connections per pool
    timeout=60.0,             # Connection timeout
)
client = HTTPClient(config)
```

## Retry Logic

Automatic retries with exponential backoff:

```python
from http_client import HTTPClient, HTTPClientConfig, RetryConfig

config = HTTPClientConfig(
    max_retries=5,            # Number of retry attempts
    retry_base_delay=1.0,     # Base delay in seconds
    retry_max_delay=60.0,     # Maximum delay cap
)
client = HTTPClient(config)

# All requests automatically retry on transient failures
response = client.get("https://api.example.com/data")
```

### Custom Retry Configuration

```python
from http_client import RetryConfig, retry_with_backoff

# Custom retry config
retry_config = RetryConfig(
    max_retries=3,
    base_delay=0.5,
    max_delay=30.0,
    exponential_base=2.0,
    jitter=True,              # Add random jitter
    retryable_exceptions=(ValueError, ConnectionError)
)

@retry_with_backoff(config=retry_config)
def my_function():
    return client.get("/api/data")
```

## Async Operations

Full async support with aiohttp:

```python
import asyncio
from http_client import AsyncHTTPClient, AsyncHTTPClientConfig

async def main():
    config = AsyncHTTPClientConfig(
        base_url="https://api.example.com",
        timeout=30.0
    )
    
    async with AsyncHTTPClient(config) as client:
        # GET request
        response = await client.get("/users")
        data = await response.json()
        
        # POST request
        response = await client.post(
            "/users",
            json={"name": "Async User"}
        )

asyncio.run(main())
```

## Middleware

Add custom middleware for request/response processing:

```python
from http_client import HTTPClient, MiddlewareChain
from http_client.middleware import RequestMiddleware, ResponseMiddleware
from requests import PreparedRequest, Response

class AuthMiddleware(RequestMiddleware):
    def __init__(self, token: str):
        self.token = token
    
    def process_request(self, request: PreparedRequest, **kwargs):
        request.headers["Authorization"] = f"Bearer {self.token}"
        return request

class LoggingMiddleware(ResponseMiddleware):
    def process_response(self, response: Response, **kwargs):
        print(f"Response: {response.status_code} {response.url}")
        return response

# Setup middleware chain
chain = MiddlewareChain()
chain.add_request_middleware(AuthMiddleware("my-token"))
chain.add_response_middleware(LoggingMiddleware())

# Use with client
client = HTTPClient(middleware_chain=chain)
```

## Logging

Configure logging for the entire library:

```python
from http_client import configure_logging, get_logger
import logging

# Configure logging
configure_logging(
    level=logging.DEBUG,
    log_to_file="http_client.log",
    log_to_console=True
)

# Get logger
logger = get_logger()
logger.info("HTTP client configured")
```

## Error Handling

Comprehensive exception hierarchy:

```python
from http_client import (
    HTTPClient,
    HTTPClientError,
    ConnectionError,
    TimeoutError,
    SSLError,
    APIError,
    RetryExhaustedError
)

client = HTTPClient()

try:
    response = client.get("https://api.example.com/data")
except ConnectionError as e:
    print(f"Connection failed: {e}")
except TimeoutError as e:
    print(f"Request timed out: {e}")
except SSLError as e:
    print(f"SSL error: {e}")
except APIError as e:
    print(f"API error: {e.status_code} - {e.response_body}")
except RetryExhaustedError as e:
    print(f"All retries failed: {e.attempts} attempts")
except HTTPClientError as e:
    print(f"HTTP client error: {e}")
```

## HTTPS Fetcher

Simple function-based HTTPS fetching:

```python
from http_client import fetch_https

# Simple GET request
result = fetch_https("https://httpbin.org/get")
print(f"Status: {result['status_code']}")
print(f"Content: {result['content']}")

# POST request with data
import json
post_data = json.dumps({"key": "value"}).encode('utf-8')
result = fetch_https(
    "https://httpbin.org/post",
    method="POST",
    data=post_data,
    headers={"Content-Type": "application/json"},
    timeout=10.0
)
```

## Configuration Options

### HTTPClientConfig

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `base_url` | str | `""` | Base URL for all requests |
| `timeout` | float | `30.0` | Request timeout in seconds |
| `verify_ssl` | bool | `True` | Verify SSL certificates |
| `max_retries` | int | `3` | Maximum retry attempts |
| `retry_base_delay` | float | `1.0` | Base retry delay (seconds) |
| `retry_max_delay` | float | `60.0` | Maximum retry delay |
| `pool_connections` | int | `10` | Number of connection pools |
| `pool_maxsize` | int | `10` | Max connections per pool |

### RetryConfig

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `max_retries` | int | `3` | Maximum retry attempts |
| `base_delay` | float | `1.0` | Base delay between retries |
| `max_delay` | float | `60.0` | Maximum delay cap |
| `exponential_base` | float | `2.0` | Exponential backoff base |
| `jitter` | bool | `True` | Add random jitter |
| `retryable_exceptions` | tuple | `(Exception,)` | Exceptions that trigger retry |

## Examples

See the `examples/` directory for complete working examples:

- `examples/basic_usage.py` - Basic HTTP client usage
- `examples/async_example.py` - Async operations
- `examples/ssl_examples.py` - SSL/TLS configurations
- `examples/middleware_example.py` - Custom middleware
- `examples/error_handling.py` - Error handling patterns

## Testing

Run the test suite:

```bash
# Run unit tests
python -m pytest http_client_lib/tests/ -v

# Run fetcher tests (requires internet)
python http_client_lib/tests/test_fetcher.py

# Run all tests
python -m pytest http_client_lib/ -v
```

## Project Structure

```
http_client_lib/
├── http_client/
│   ├── __init__.py           # Package exports
│   ├── client.py             # Main HTTP client
│   ├── async_client.py       # Async HTTP client
│   ├── connection_pool.py    # Connection pooling
│   ├── exceptions.py         # Custom exceptions
│   ├── fetcher.py            # HTTPS fetcher
│   ├── retry.py              # Retry logic
│   ├── middleware.py         # Middleware support
│   └── logger.py             # Logging configuration
├── test_server/
│   ├── server.py             # Test HTTPS server
│   ├── certificates.py       # Certificate generation
│   └── test_cert.pem         # Test certificate
├── tests/
│   ├── test_client.py        # Client tests
│   ├── test_fetcher.py       # Fetcher tests
│   └── test_retry.py         # Retry tests
├── README.md                 # This file
└── requirements.txt          # Dependencies
```

## Requirements

- Python 3.7+
- requests
- aiohttp (for async support)
- urllib3
- cryptography (for certificate generation)

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
