# HTTPS Fetcher - Secure HTTPS Data Fetching Tool

A production-ready Python script for fetching data from HTTPS endpoints with comprehensive SSL certificate verification handling.

## Features

- **Multiple SSL Verification Modes**: Support for strict, CA bundle, self-signed, and disabled verification
- **Flexible Configuration**: Command-line arguments and environment variables
- **Robust Error Handling**: Graceful handling of connection errors, SSL errors, timeouts, and HTTP errors
- **Retry Mechanism**: Configurable retry attempts for transient failures
- **JSON Support**: Built-in JSON fetching and parsing
- **Comprehensive Logging**: Detailed logging for debugging and monitoring
- **Security Warnings**: Clear warnings when using insecure configurations

## Installation

Requires Python 3.8+ and the `requests` library:

```bash
pip install requests
```

## SSL Verification Modes

### 1. STRICT (Production Default)

**Security Level: HIGH**

Full SSL certificate verification against trusted CA certificates.

**Use when:**
- Connecting to production services with valid certificates
- Maximum security is required
- Standard public HTTPS endpoints

```bash
python https_fetcher.py --url https://api.example.com/data
```

### 2. CA_BUNDLE

**Security Level: HIGH**

Verification against a custom CA bundle file.

**Use when:**
- Connecting to internal services with private CA certificates
- Corporate environments with internal PKI
- Services using certificates signed by non-standard CAs

```bash
python https_fetcher.py --url https://internal.company.com/api \
    --verify-mode ca-bundle \
    --ca-bundle /etc/ssl/internal-ca.pem
```

### 3. SELF_SIGNED

**Security Level: MEDIUM**

Verification against a specific self-signed certificate file.

**Use when:**
- Development environments with self-signed certificates
- Testing internal services before certificate deployment
- Isolated test environments

```bash
python https_fetcher.py --url https://dev.internal/api \
    --verify-mode self-signed \
    --cert-file /path/to/server-cert.pem
```

### 4. DISABLED

**Security Level: NONE** ⚠️

No SSL verification at all.

**⚠️ SECURITY WARNING:** This mode is vulnerable to man-in-the-middle attacks. Only use in:
- Isolated local development environments
- Testing scenarios where you understand and accept the risks
- **NEVER** use in production or with sensitive data

```bash
python https_fetcher.py --url https://localhost:8080/api \
    --verify-mode disabled
```

Or use the shortcut:

```bash
python https_fetcher.py --url https://localhost:8080/api --insecure
```

## Usage

### Command-Line Interface

```bash
# Basic usage with strict verification (production)
python https_fetcher.py --url https://api.example.com/data

# Save output to file
python https_fetcher.py --url https://api.example.com/data -o output.json

# POST request with JSON
python https_fetcher.py --url https://api.example.com/data \
    --method POST

# Custom timeout and retries
python https_fetcher.py --url https://api.example.com/data \
    --timeout 60 \
    --retries 5

# Verbose logging for debugging
python https_fetcher.py --url https://api.example.com/data --verbose
```

### Environment Variables

All configuration options can be set via environment variables:

```bash
# Basic configuration
export HTTPS_URL=https://api.example.com/data
export VERIFY_SSL=true
export SSL_VERIFY_MODE=strict

# CA bundle configuration
export SSL_VERIFY_MODE=ca-bundle
export SSL_CA_BUNDLE=/etc/ssl/internal-ca.pem

# Self-signed certificate configuration
export SSL_VERIFY_MODE=self-signed
export SSL_CERT_FILE=/path/to/cert.pem

# Timeout configuration
export REQUEST_TIMEOUT=60

# Run with environment variables
python https_fetcher.py
```

### Programmatic Usage

```python
from https_fetcher import HTTPSFetcher, SSLConfig, SSLVerifyMode

# Production configuration (strict verification)
ssl_config = SSLConfig(verify_mode=SSLVerifyMode.STRICT)

with HTTPSFetcher(ssl_config=ssl_config, timeout=30) as fetcher:
    # Fetch text response
    response = fetcher.fetch('https://api.example.com/data')
    print(response.text)
    
    # Fetch JSON response
    data = fetcher.fetch_json('https://api.example.com/data')
    print(data)
    
    # POST request with JSON
    response = fetcher.fetch(
        'https://api.example.com/data',
        method='POST',
        json_data={'key': 'value'}
    )

# Development configuration (self-signed certificate)
ssl_config = SSLConfig(
    verify_mode=SSLVerifyMode.SELF_SIGNED,
    cert_file='/path/to/server-cert.pem'
)

with HTTPSFetcher(ssl_config=ssl_config) as fetcher:
    response = fetcher.fetch('https://dev.internal/api')
```

## Error Handling

The script handles various error conditions gracefully:

### SSL Errors
```
SSL Error: Certificate verification failed
- Check your SSL configuration
- For self-signed certs, use --verify-mode self-signed --cert-file <path>
- For internal CA, use --verify-mode ca-bundle --ca-bundle <path>
```

### Timeout Errors
```
Timeout on attempt X: Read timed out
- Increase timeout with --timeout <seconds>
- Check network connectivity
```

### Connection Errors
```
Connection error: Failed to resolve hostname
- Check URL is correct
- Verify DNS resolution
- Check network connectivity
```

### HTTP Errors
```
HTTP Error: 404 Not Found
- Check URL is correct
- Verify endpoint exists
```

## Exit Codes

- `0`: Success
- `1`: No URL provided or invalid URL scheme
- `2`: File not found (CA bundle or certificate file)
- `3`: Configuration error
- `4`: Fetch failed (network error, SSL error, etc.)
- `130`: Interrupted by user (Ctrl+C)
- `99`: Unexpected error

## Security Best Practices

1. **Always use STRICT verification in production** - Never disable SSL verification for production services
2. **Use CA bundles for internal services** - Maintain your own CA for internal services
3. **Limit self-signed certificate usage** - Only for development and testing
4. **Monitor certificate expiration** - Set up alerts for certificate renewal
5. **Use certificate pinning for critical services** - Consider pinning certificates for high-security applications
6. **Keep CA bundles updated** - Regularly update your CA certificate bundles
7. **Log security warnings** - Pay attention to SSL verification warnings in logs

## Examples

### Production API Call
```bash
python https_fetcher.py \
    --url https://api.production.com/v1/data \
    --timeout 30 \
    --retries 3 \
    -o response.json
```

### Internal Service with Private CA
```bash
python https_fetcher.py \
    --url https://internal-service.company.local/api \
    --verify-mode ca-bundle \
    --ca-bundle /etc/ssl/certs/company-ca.pem \
    --timeout 15
```

### Local Development with Self-Signed Cert
```bash
python https_fetcher.py \
    --url https://localhost:8443/api \
    --verify-mode self-signed \
    --cert-file ./dev-cert.pem \
    --verbose
```

### Quick Local Testing (Insecure)
```bash
python https_fetcher.py \
    --url https://localhost:8443/api \
    --insecure
```

## Testing

Run the test suite to verify functionality:

```bash
python test_https_fetcher.py
```

The test suite covers:
- Strict SSL verification
- JSON fetching
- Disabled verification mode
- Timeout handling
- HTTP error handling
- Connection error handling
- POST requests
- Retry mechanism
- Custom headers
- SSL configuration validation

## Troubleshooting

### "Certificate verification failed"
- Ensure you're using the correct verification mode
- For self-signed certs: `--verify-mode self-signed --cert-file <path>`
- For internal CA: `--verify-mode ca-bundle --ca-bundle <path>`

### "Connection timed out"
- Increase timeout: `--timeout 60`
- Check network connectivity
- Verify the endpoint is accessible

### "SSL verification is DISABLED" warning
- This is expected when using `--verify-mode disabled` or `--insecure`
- Only use this in development environments
- For production, configure proper certificate verification

## License

This script is provided as-is for use in your projects.

## Contributing

Contributions welcome! Please ensure all tests pass and security best practices are followed.
