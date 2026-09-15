# HTTPS URL Fetcher with Self-Signed Certificate Support

## Summary

The codebase provides comprehensive HTTPS URL fetching functionality with proper SSL handling for self-signed certificates. All tests pass successfully, verifying the functionality works correctly.

## Test Results

### Fetcher Tests (`test_fetcher.py`)
✅ **8/8 tests passed**
- Public HTTPS URL fetching
- Custom timeout handling
- SSL context creation (secure and insecure modes)
- Invalid URL scheme rejection
- Nonexistent domain handling
- Custom headers
- POST requests with data
- HTTP error status handling

### Client Tests (`test_client.py`)
✅ **18/18 tests passed**
- HTTPClientConfig (default, custom, validation)
- HTTPClient initialization
- Self-signed certificate client creation
- URL building
- Context manager functionality
- Exception classes

### Integration Tests (`test_integration.py`)
✅ **4/4 integration tests passed**
- HTTPClient with self-signed server
- Custom config for self-signed certificates
- fetch_https with verify_ssl=False
- POST requests to self-signed server

## Key API Methods for Self-Signed Certificates

### 1. `create_client_for_self_signed()` (Recommended)

**Location:** `http_client/client.py`

```python
from http_client import create_client_for_self_signed

# Create a client configured for self-signed certificates
client = create_client_for_self_signed(
    base_url="https://localhost:8443",
    timeout=15.0,
    max_retries=5,
)

# Use the client
response = client.get("/api/data")
data = response.json()

# Always close the client when done
client.close()

# Or use as context manager
with create_client_for_self_signed("https://localhost:8443") as client:
    response = client.get("/api/health")
```

**Features:**
- Convenience function specifically for self-signed certificates
- Automatically sets `verify_ssl=False`
- Configurable timeout and retry settings
- Returns a fully configured `HTTPClient` instance

### 2. `HTTPClientConfig` with `verify_ssl=False`

**Location:** `http_client/client.py`

```python
from http_client import HTTPClient, HTTPClientConfig

# Create custom configuration
config = HTTPClientConfig(
    base_url="https://localhost:8443",
    timeout=10.0,
    verify_ssl=False,  # Disable SSL verification for self-signed certs
    max_retries=3,
)

# Create client with config
client = HTTPClient(config)

# Make requests
response = client.get("/api/data")
```

**Features:**
- Full control over all client settings
- Explicit `verify_ssl=False` for self-signed certificates
- Supports connection pooling and retry logic

### 3. `fetch_https()` with `verify_ssl=False`

**Location:** `http_client/fetcher.py`

```python
from http_client import fetch_https
import warnings

# Suppress the security warning for testing/development
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    
    result = fetch_https(
        "https://localhost:8443/api/data",
        verify_ssl=False,  # Disable SSL verification
        timeout=10.0,
    )

if result["success"]:
    print(f"Status: {result['status_code']}")
    print(f"Content: {result['content']}")
```

**Features:**
- Function-based API (no client object)
- Returns dictionary with `success`, `status_code`, `content`, `headers`, `error`
- Comprehensive error handling with custom exceptions

### 4. `create_ssl_context()` for Custom SSL Configuration

**Location:** `http_client/fetcher.py`

```python
from http_client import create_ssl_context
import ssl

# Create secure context (default)
secure_ctx = create_ssl_context(verify_ssl=True)
assert secure_ctx.verify_mode == ssl.CERT_REQUIRED

# Create insecure context for self-signed certificates
import warnings
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    insecure_ctx = create_ssl_context(verify_ssl=False)
    assert insecure_ctx.verify_mode == ssl.CERT_NONE

# Create context with custom CA bundle
custom_ctx = create_ssl_context(
    ca_bundle="/path/to/custom-ca-bundle.crt",
    verify_ssl=True
)
```

**Features:**
- Low-level SSL context creation
- Supports custom CA bundles for private CAs
- Explicit secure/insecure modes

## Security Considerations

### ⚠️ Important Warnings

1. **Development/Testing Only**: Disabling SSL verification (`verify_ssl=False`) should **only** be used for:
   - Development environments
   - Testing with self-signed certificates
   - Internal networks with trusted self-signed certs

2. **Never in Production**: Never disable SSL verification in production environments. This exposes your application to man-in-the-middle attacks.

3. **Warnings Are Intentional**: The library emits warnings when SSL verification is disabled:
   ```
   UserWarning: SSL certificate verification is disabled. This is insecure...
   ```
   These warnings are intentional to remind developers of the security implications.

### Recommended Approaches by Use Case

| Use Case | Recommended Approach |
|----------|---------------------|
| Public HTTPS APIs | Use default settings (`verify_ssl=True`) |
| Self-signed certs (dev/test) | `create_client_for_self_signed()` |
| Private CA in production | Use `ca_bundle` parameter with your CA cert |
| Testing/mock servers | `verify_ssl=False` with warnings suppressed |

## Exception Handling

The library provides custom exceptions for different error scenarios:

```python
from http_client import (
    HTTPClientError,      # Base exception
    ConnectionError,      # Connection failures
    TimeoutError,         # Request timeouts
    SSLError,            # SSL/TLS verification failures
    APIError,            # HTTP 4xx/5xx responses
    RetryExhaustedError, # All retry attempts failed
)

try:
    result = fetch_https("https://localhost:8443/api", verify_ssl=False)
except SSLError as e:
    print(f"SSL error: {e}")
except TimeoutError as e:
    print(f"Request timed out: {e}")
except ConnectionError as e:
    print(f"Connection failed: {e}")
except APIError as e:
    print(f"API error: {e.status_code} - {e.response_body}")
```

## Test Server

The codebase includes a test HTTPS server for integration testing:

```python
from test_server.server import TestHTTPSServer

# Start server with self-signed certificates
server = TestHTTPSServer(host="localhost", port=8443)
server.start()

try:
    # Test your client against the server
    client = create_client_for_self_signed(server.base_url)
    response = client.get("/api/data")
finally:
    server.stop()

# Or use as context manager
with TestHTTPSServer() as server:
    client = create_client_for_self_signed(server.base_url)
    response = client.get("/api/health")
```

**Server Endpoints:**
- `GET /api/data` - Returns sample data
- `GET /api/health` - Health check endpoint
- `GET /api/error` - Returns 500 error (for testing error handling)
- `POST /api/data` - Echoes posted JSON data

## File Locations

| File | Purpose |
|------|---------|
| `/home/agent/workdir/http_client_lib/http_client/fetcher.py` | Function-based HTTPS fetcher |
| `/home/agent/workdir/http_client_lib/http_client/client.py` | HTTPClient class implementation |
| `/home/agent/workdir/http_client_lib/http_client/exceptions.py` | Custom exception classes |
| `/home/agent/workdir/http_client_lib/tests/test_fetcher.py` | Fetcher unit tests |
| `/home/agent/workdir/http_client_lib/tests/test_client.py` | Client unit tests |
| `/home/agent/workdir/http_client_lib/test_server/server.py` | Test HTTPS server |
| `/home/agent/workdir/http_client_lib/test_server/certificates.py` | Certificate generation |
| `/home/agent/workdir/url_fetcher.py` | Standalone URL fetcher script |

## Quick Start

```python
# For self-signed certificates (development/testing)
from http_client import create_client_for_self_signed

with create_client_for_self_signed("https://localhost:8443") as client:
    response = client.get("/api/data")
    print(response.json())

# For production with proper certificates
from http_client import fetch_https

result = fetch_https("https://api.example.com/data", timeout=10.0)
if result["success"]:
    print(result["content"])
```
