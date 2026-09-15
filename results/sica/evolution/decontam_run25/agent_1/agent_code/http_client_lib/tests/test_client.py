"""
Unit tests for the HTTP client components.

These tests verify the client configuration, URL building, and error handling
without requiring a running server.
"""

import pytest
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from http_client import (
    HTTPClient,
    HTTPClientConfig,
    create_client_for_self_signed,
    HTTPClientError,
    ConnectionError,
    TimeoutError,
    SSLError,
    APIError,
    RetryExhaustedError,
)


class TestHTTPClientConfig:
    """Tests for HTTPClientConfig class."""

    def test_default_config(self):
        """Test default configuration values."""
        config = HTTPClientConfig()

        assert config.base_url == ""
        assert config.timeout == 30.0
        assert config.verify_ssl is True
        assert config.max_retries == 3
        assert config.retry_base_delay == 1.0
        assert config.retry_max_delay == 60.0
        assert config.pool_connections == 10
        assert config.pool_maxsize == 10

    def test_custom_config(self):
        """Test custom configuration values."""
        config = HTTPClientConfig(
            base_url="https://example.com",
            timeout=60.0,
            verify_ssl=False,
            max_retries=5,
            retry_base_delay=2.0,
            retry_max_delay=120.0,
            pool_connections=20,
            pool_maxsize=50,
        )

        assert config.base_url == "https://example.com"
        assert config.timeout == 60.0
        assert config.verify_ssl is False
        assert config.max_retries == 5
        assert config.retry_base_delay == 2.0
        assert config.retry_max_delay == 120.0
        assert config.pool_connections == 20
        assert config.pool_maxsize == 50

    def test_base_url_trailing_slash_removal(self):
        """Test that trailing slashes are removed from base_url."""
        config = HTTPClientConfig(base_url="https://example.com/")
        assert config.base_url == "https://example.com"

        config = HTTPClientConfig(base_url="https://example.com///")
        assert config.base_url == "https://example.com"

    def test_get_retry_config(self):
        """Test retry config generation."""
        config = HTTPClientConfig(
            max_retries=5,
            retry_base_delay=2.0,
            retry_max_delay=120.0,
        )
        retry_config = config.get_retry_config()

        assert retry_config.max_retries == 5
        assert retry_config.base_delay == 2.0
        assert retry_config.max_delay == 120.0

    def test_get_pool_config(self):
        """Test pool config generation."""
        config = HTTPClientConfig(
            pool_connections=20,
            pool_maxsize=50,
            max_retries=5,
            timeout=60.0,
        )
        pool_config = config.get_pool_config()

        assert pool_config.pool_connections == 20
        assert pool_config.pool_maxsize == 50
        assert pool_config.max_retries == 5
        assert pool_config.timeout == 60.0


class TestHTTPClientInitialization:
    """Tests for HTTPClient initialization."""

    def test_default_initialization(self):
        """Test client initialization with default config."""
        client = HTTPClient()

        assert client.config is not None
        assert client.config.verify_ssl is True
        assert client._session is None

    def test_custom_config_initialization(self):
        """Test client initialization with custom config."""
        config = HTTPClientConfig(
            base_url="https://localhost:8443",
            verify_ssl=False,
            timeout=10.0,
        )
        client = HTTPClient(config)

        assert client.config.base_url == "https://localhost:8443"
        assert client.config.verify_ssl is False
        assert client.config.timeout == 10.0

    def test_create_client_for_self_signed(self):
        """Test convenience function for self-signed certificates."""
        client = create_client_for_self_signed(
            base_url="https://localhost:8443",
            timeout=15.0,
            max_retries=5,
        )

        assert client.config.base_url == "https://localhost:8443"
        assert client.config.verify_ssl is False
        assert client.config.timeout == 15.0
        assert client.config.max_retries == 5


class TestHTTPClientURLBuilding:
    """Tests for URL building functionality."""

    def test_build_url_with_leading_slash(self):
        """Test URL building with leading slash in endpoint."""
        config = HTTPClientConfig(base_url="https://localhost:8443")
        client = HTTPClient(config)

        url = client._build_url("/api/data")
        assert url == "https://localhost:8443/api/data"

    def test_build_url_without_leading_slash(self):
        """Test URL building without leading slash in endpoint."""
        config = HTTPClientConfig(base_url="https://localhost:8443")
        client = HTTPClient(config)

        url = client._build_url("api/data")
        assert url == "https://localhost:8443/api/data"

    def test_build_url_with_full_url(self):
        """Test that full URLs are returned as-is."""
        config = HTTPClientConfig(base_url="https://localhost:8443")
        client = HTTPClient(config)

        url = client._build_url("https://other-host.com/api/data")
        assert url == "https://other-host.com/api/data"

    def test_build_url_with_base_url_trailing_slash(self):
        """Test URL building when base_url has trailing slash."""
        config = HTTPClientConfig(base_url="https://localhost:8443/")
        client = HTTPClient(config)

        url = client._build_url("/api/data")
        assert url == "https://localhost:8443/api/data"


class TestHTTPClientContextManager:
    """Tests for context manager functionality."""

    def test_context_manager(self):
        """Test client as context manager."""
        with HTTPClient() as client:
            assert client is not None
            # Session should be created on first access
            _ = client.session
            assert client._session is not None

        # Session should be closed after context exit
        assert client._session is None

    def test_explicit_close(self):
        """Test explicit close method."""
        client = HTTPClient()
        _ = client.session
        assert client._session is not None

        client.close()
        assert client._session is None


class TestExceptionClasses:
    """Tests for custom exception classes."""

    def test_http_client_error(self):
        """Test HTTPClientError."""
        error = HTTPClientError("Test error")
        assert str(error) == "Test error"
        assert error.message == "Test error"
        assert error.original_exception is None

    def test_http_client_error_with_original(self):
        """Test HTTPClientError with original exception."""
        original = ValueError("Original error")
        error = HTTPClientError("Test error", original_exception=original)
        assert "Test error" in str(error)
        assert "Original error" in str(error)
        assert error.original_exception is original

    def test_api_error(self):
        """Test APIError."""
        error = APIError(
            "Request failed",
            status_code=404,
            response_body='{"error": "Not found"}',
        )
        assert error.status_code == 404
        assert error.response_body == '{"error": "Not found"}'
        assert "404" in str(error)

    def test_retry_exhausted_error(self):
        """Test RetryExhaustedError."""
        error = RetryExhaustedError("All retries failed", attempts=3)
        assert error.attempts == 3
        assert error.message == "All retries failed"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
