#!/usr/bin/env python3
"""
Comprehensive pytest tests for the url_fetcher.py module.

This test suite covers:
- Successful URL fetches
- HTTP error handling (4xx, 5xx)
- URL error handling (invalid URLs, connection failures)
- Timeout handling
- SSL error handling
- Edge cases (empty responses, large content, redirects)
- Both unit tests (mocked) and integration tests (real URLs)
"""

import pytest
import ssl
import socket
from unittest.mock import patch, MagicMock, Mock
from urllib.error import HTTPError, URLError
from urllib.request import Request
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from url_fetcher import fetch_url, create_ssl_context


# =============================================================================
# Fixtures
# =============================================================================

@pytest.fixture
def valid_url():
    """Provide a valid URL for testing."""
    return "https://httpbin.org/get"


@pytest.fixture
def timeout_url():
    """Provide a URL that simulates slow response."""
    return "https://httpbin.org/delay/5"


@pytest.fixture
def not_found_url():
    """Provide a URL that returns 404."""
    return "https://httpbin.org/status/404"


@pytest.fixture
def server_error_url():
    """Provide a URL that returns 500."""
    return "https://httpbin.org/status/500"


@pytest.fixture
def forbidden_url():
    """Provide a URL that returns 403."""
    return "https://httpbin.org/status/403"


@pytest.fixture
def redirect_url():
    """Provide a URL that redirects."""
    return "https://httpbin.org/redirect/1"


@pytest.fixture
def empty_response_url():
    """Provide a URL that returns empty content."""
    return "https://httpbin.org/bytes/0"


@pytest.fixture
def large_content_url():
    """Provide a URL that returns large content."""
    return "https://httpbin.org/bytes/10000"


@pytest.fixture
def ssl_context():
    """Provide an SSL context for testing."""
    return create_ssl_context()


# =============================================================================
# Unit Tests - Mocked
# =============================================================================

class TestCreateSSLContext:
    """Tests for the create_ssl_context function."""

    def test_create_ssl_context_returns_ssl_context(self):
        """Test that create_ssl_context returns an SSLContext object."""
        context = create_ssl_context()
        assert isinstance(context, ssl.SSLContext)

    def test_create_ssl_context_has_cert_none(self):
        """Test that the SSL context has CERT_NONE verification mode."""
        context = create_ssl_context()
        assert context.verify_mode == ssl.CERT_NONE

    def test_create_ssl_context_hostname_check_disabled(self):
        """Test that hostname checking is disabled in the SSL context."""
        context = create_ssl_context()
        assert context.check_hostname is False


class TestFetchURLSuccess:
    """Tests for successful URL fetches (mocked)."""

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_success(self, mock_urlopen):
        """Test fetching a valid URL returns success."""
        # Setup mock response
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = b'{"key": "value"}'
        mock_response.headers.get_content_charset.return_value = 'utf-8'
        mock_response.headers = {'Content-Type': 'application/json'}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        result = fetch_url("https://example.com")

        assert result['success'] is True
        assert result['status_code'] == 200
        assert result['content'] == '{"key": "value"}'
        assert result['headers'] == {'Content-Type': 'application/json'}
        assert result['error'] is None

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_result_contains_all_keys(self, mock_urlopen):
        """Test that the result dictionary contains all expected keys."""
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = b'content'
        mock_response.headers.get_content_charset.return_value = 'utf-8'
        mock_response.headers = {}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        result = fetch_url("https://example.com")

        assert 'success' in result
        assert 'status_code' in result
        assert 'content' in result
        assert 'headers' in result
        assert 'error' in result

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_content_properly_decoded(self, mock_urlopen):
        """Test that content is properly decoded with specified encoding."""
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = 'Hello 世界'.encode('utf-8')
        mock_response.headers.get_content_charset.return_value = 'utf-8'
        mock_response.headers = {}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        result = fetch_url("https://example.com")

        assert result['content'] == 'Hello 世界'

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_with_custom_user_agent(self, mock_urlopen):
        """Test that fetch_url uses a custom User-Agent header."""
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = b'content'
        mock_response.headers.get_content_charset.return_value = 'utf-8'
        mock_response.headers = {}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        fetch_url("https://example.com")

        # Verify that urlopen was called with a Request object
        call_args = mock_urlopen.call_args
        request = call_args[0][0]
        assert isinstance(request, Request)
        assert request.headers.get('User-Agent') == 'Python-URL-Fetcher/1.0'


class TestFetchURLHTTPErrorHandling:
    """Tests for HTTP error handling (mocked)."""

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_404_not_found(self, mock_urlopen):
        """Test handling of 404 Not Found error."""
        mock_urlopen.side_effect = HTTPError(
            url="https://example.com",
            code=404,
            msg="Not Found",
            hdrs={},
            fp=None
        )

        result = fetch_url("https://example.com/notfound")

        assert result['success'] is False
        assert result['status_code'] == 404
        assert '404' in result['error']
        assert 'Not Found' in result['error']

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_500_internal_server_error(self, mock_urlopen):
        """Test handling of 500 Internal Server Error."""
        mock_urlopen.side_effect = HTTPError(
            url="https://example.com",
            code=500,
            msg="Internal Server Error",
            hdrs={},
            fp=None
        )

        result = fetch_url("https://example.com/error")

        assert result['success'] is False
        assert result['status_code'] == 500
        assert '500' in result['error']
        assert 'Internal Server Error' in result['error']

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_403_forbidden(self, mock_urlopen):
        """Test handling of 403 Forbidden error."""
        mock_urlopen.side_effect = HTTPError(
            url="https://example.com",
            code=403,
            msg="Forbidden",
            hdrs={},
            fp=None
        )

        result = fetch_url("https://example.com/forbidden")

        assert result['success'] is False
        assert result['status_code'] == 403
        assert '403' in result['error']
        assert 'Forbidden' in result['error']

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_status_code_captured(self, mock_urlopen):
        """Test that status_code is captured correctly for HTTP errors."""
        for status_code in [400, 401, 403, 404, 500, 502, 503]:
            mock_urlopen.side_effect = HTTPError(
                url="https://example.com",
                code=status_code,
                msg=f"Error {status_code}",
                hdrs={},
                fp=None
            )

            result = fetch_url("https://example.com")

            assert result['status_code'] == status_code


class TestFetchURLURLErrorHandling:
    """Tests for URL error handling (mocked)."""

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_invalid_url_format(self, mock_urlopen):
        """Test handling of invalid URL format."""
        mock_urlopen.side_effect = URLError(
            reason="invalid url: missing scheme"
        )

        result = fetch_url("not-a-valid-url")

        assert result['success'] is False
        assert 'URL Error' in result['error']
        assert result['status_code'] is None

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_nonexistent_domain(self, mock_urlopen):
        """Test handling of non-existent domain."""
        mock_urlopen.side_effect = URLError(
            reason=gaierror("Name or service not known")
        )

        result = fetch_url("https://nonexistent-domain-12345.com")

        assert result['success'] is False
        assert 'URL Error' in result['error']

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_connection_refused(self, mock_urlopen):
        """Test handling of connection refused scenario."""
        mock_urlopen.side_effect = URLError(
            reason=ConnectionRefusedError("Connection refused")
        )

        result = fetch_url("https://localhost:9999")

        assert result['success'] is False
        assert 'URL Error' in result['error']


class TestFetchURLTimeoutHandling:
    """Tests for timeout handling (mocked)."""

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_timeout(self, mock_urlopen):
        """Test that timeout is raised for slow responses."""
        mock_urlopen.side_effect = TimeoutError("Request timed out")

        result = fetch_url("https://example.com", timeout=1)

        assert result['success'] is False
        assert 'Timeout' in result['error']
        assert result['status_code'] is None

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_timeout_with_custom_timeout_value(self, mock_urlopen):
        """Test timeout error message includes custom timeout value."""
        mock_urlopen.side_effect = TimeoutError("Request timed out")

        result = fetch_url("https://example.com", timeout=5)

        assert '5 seconds' in result['error']


class TestFetchURLSSLErrorHandling:
    """Tests for SSL error handling (mocked)."""

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_ssl_certificate_failure(self, mock_urlopen):
        """Test handling of SSL certificate verification failure."""
        mock_urlopen.side_effect = ssl.SSLError("Certificate verify failed")

        result = fetch_url("https://expired.badssl.com")

        assert result['success'] is False
        assert 'SSL Error' in result['error']
        assert result['status_code'] is None

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_ssl_handshake_error(self, mock_urlopen):
        """Test handling of SSL handshake error."""
        mock_urlopen.side_effect = ssl.SSLError("SSL handshake failed")

        result = fetch_url("https://example.com")

        assert result['success'] is False
        assert 'SSL Error' in result['error']


class TestFetchURLEdgeCases:
    """Tests for edge cases (mocked)."""

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_empty_response(self, mock_urlopen):
        """Test handling of empty response."""
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = b''
        mock_response.headers.get_content_charset.return_value = 'utf-8'
        mock_response.headers = {}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        result = fetch_url("https://example.com")

        assert result['success'] is True
        assert result['content'] == ''
        assert result['status_code'] == 200

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_large_content(self, mock_urlopen):
        """Test handling of large content."""
        large_content = b'x' * 1000000  # 1MB of data
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = large_content
        mock_response.headers.get_content_charset.return_value = 'utf-8'
        mock_response.headers = {}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        result = fetch_url("https://example.com")

        assert result['success'] is True
        assert len(result['content']) == 1000000

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_different_encoding_utf8(self, mock_urlopen):
        """Test handling of UTF-8 encoded content."""
        content = 'Hello 世界 🌍'.encode('utf-8')
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = content
        mock_response.headers.get_content_charset.return_value = 'utf-8'
        mock_response.headers = {}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        result = fetch_url("https://example.com")

        assert result['success'] is True
        assert result['content'] == 'Hello 世界 🌍'

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_different_encoding_latin1(self, mock_urlopen):
        """Test handling of Latin-1 encoded content."""
        content = 'Café résumé'.encode('latin-1')
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = content
        mock_response.headers.get_content_charset.return_value = 'latin-1'
        mock_response.headers = {}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        result = fetch_url("https://example.com")

        assert result['success'] is True
        assert result['content'] == 'Café résumé'

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_default_encoding_when_none_specified(self, mock_urlopen):
        """Test that utf-8 is used as default encoding when none specified."""
        content = 'Hello World'.encode('utf-8')
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = content
        mock_response.headers.get_content_charset.return_value = None
        mock_response.headers = {}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        result = fetch_url("https://example.com")

        assert result['success'] is True
        assert result['content'] == 'Hello World'

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_redirect_handled(self, mock_urlopen):
        """Test that redirects are handled (urllib follows redirects by default)."""
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = b'Redirected content'
        mock_response.headers.get_content_charset.return_value = 'utf-8'
        mock_response.headers = {'Content-Location': 'https://example.com/final'}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        result = fetch_url("https://example.com/redirect")

        assert result['success'] is True
        assert result['content'] == 'Redirected content'

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_unexpected_error(self, mock_urlopen):
        """Test handling of unexpected errors."""
        mock_urlopen.side_effect = ValueError("Unexpected error")

        result = fetch_url("https://example.com")

        assert result['success'] is False
        assert 'Unexpected Error' in result['error']
        assert 'ValueError' in result['error']


# =============================================================================
# Integration Tests - Real URLs
# =============================================================================

@pytest.mark.integration
class TestFetchURLIntegration:
    """Integration tests using real URLs (httpbin.org)."""

    def test_integration_fetch_valid_url(self, valid_url):
        """Test fetching a valid URL with real httpbin.org endpoint."""
        result = fetch_url(valid_url, timeout=10)

        assert result['success'] is True
        assert result['status_code'] == 200
        assert result['content'] is not None
        assert len(result['content']) > 0
        assert result['headers'] is not None
        assert result['error'] is None

    def test_integration_result_contains_all_keys(self, valid_url):
        """Test that result dictionary contains all expected keys with real URL."""
        result = fetch_url(valid_url, timeout=10)

        assert 'success' in result
        assert 'status_code' in result
        assert 'content' in result
        assert 'headers' in result
        assert 'error' in result

    def test_integration_content_properly_decoded(self, valid_url):
        """Test that content is properly decoded from real URL."""
        result = fetch_url(valid_url, timeout=10)

        assert isinstance(result['content'], str)
        assert len(result['content']) > 0
        # httpbin.org/get returns JSON, so content should be parseable
        assert 'url' in result['content'] or 'headers' in result['content']

    def test_integration_404_not_found(self, not_found_url):
        """Test 404 Not Found error with real URL."""
        result = fetch_url(not_found_url, timeout=10)

        assert result['success'] is False
        assert result['status_code'] == 404
        assert '404' in result['error']

    def test_integration_500_internal_server_error(self, server_error_url):
        """Test 500 Internal Server Error with real URL."""
        result = fetch_url(server_error_url, timeout=10)

        assert result['success'] is False
        assert result['status_code'] == 500
        assert '500' in result['error']

    def test_integration_403_forbidden(self, forbidden_url):
        """Test 403 Forbidden error with real URL."""
        result = fetch_url(forbidden_url, timeout=10)

        assert result['success'] is False
        assert result['status_code'] == 403
        assert '403' in result['error']

    def test_integration_timeout_handling(self, timeout_url):
        """Test timeout handling with httpbin.org/delay endpoint."""
        # Use a timeout shorter than the delay
        result = fetch_url(timeout_url, timeout=2)

        assert result['success'] is False
        assert 'Timeout' in result['error'] or 'timed out' in result['error'].lower()

    def test_integration_redirect_handling(self, redirect_url):
        """Test redirect handling with real URL."""
        result = fetch_url(redirect_url, timeout=10)

        # httpbin follows redirects by default, should succeed
        assert result['success'] is True
        assert result['status_code'] == 200

    def test_integration_empty_response(self, empty_response_url):
        """Test empty response handling with real URL."""
        result = fetch_url(empty_response_url, timeout=10)

        assert result['success'] is True
        assert result['status_code'] == 200
        # Content might be empty or very short
        assert result['content'] is not None

    def test_integration_large_content(self, large_content_url):
        """Test large content handling with real URL."""
        result = fetch_url(large_content_url, timeout=10)

        assert result['success'] is True
        assert result['status_code'] == 200
        assert result['content'] is not None
        # Should have received substantial content
        assert len(result['content']) > 0

    def test_integration_nonexistent_domain(self):
        """Test non-existent domain handling."""
        result = fetch_url("https://nonexistent-domain-123456789.com", timeout=5)

        assert result['success'] is False
        assert 'URL Error' in result['error']

    def test_integration_invalid_url_format(self):
        """Test invalid URL format handling."""
        result = fetch_url("not-a-valid-url", timeout=5)

        assert result['success'] is False
        assert 'URL Error' in result['error']


@pytest.mark.integration
class TestFetchURLSSLIntegration:
    """Integration tests for SSL handling."""

    def test_integration_valid_ssl_url(self):
        """Test fetching a valid HTTPS URL with proper SSL."""
        result = fetch_url("https://httpbin.org/get", timeout=10)

        # Should succeed because we use CERT_NONE
        assert result['success'] is True
        assert result['status_code'] == 200

    def test_integration_expired_ssl_certificate(self):
        """Test handling of expired SSL certificate."""
        # badssl.com provides test certificates for various SSL issues
        result = fetch_url("https://expired.badssl.com", timeout=10)

        # With CERT_NONE, this should still succeed
        # But we test that our SSL context handles it gracefully
        assert result is not None
        # Either succeeds (CERT_NONE bypasses) or has SSL error
        assert result['success'] is True or 'SSL Error' in str(result.get('error', ''))


# =============================================================================
# Additional Edge Case Tests
# =============================================================================

class TestFetchURLAdditionalEdgeCases:
    """Additional edge case tests (mocked)."""

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_socket_timeout(self, mock_urlopen):
        """Test socket timeout scenario."""
        mock_urlopen.side_effect = socket.timeout("Socket timed out")

        result = fetch_url("https://example.com", timeout=1)

        assert result['success'] is False
        assert result['error'] is not None

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_connection_reset(self, mock_urlopen):
        """Test connection reset scenario."""
        mock_urlopen.side_effect = URLError(
            reason=ConnectionResetError("Connection reset by peer")
        )

        result = fetch_url("https://example.com")

        assert result['success'] is False
        assert 'URL Error' in result['error']

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_binary_content(self, mock_urlopen):
        """Test handling of binary content."""
        # Binary content that would fail with wrong encoding
        binary_content = bytes([0x00, 0x01, 0x02, 0xFF, 0xFE])
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = binary_content
        mock_response.headers.get_content_charset.return_value = 'utf-8'
        mock_response.headers = {}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        result = fetch_url("https://example.com")

        # Should not raise, errors='replace' handles invalid bytes
        assert result['success'] is True
        assert result['content'] is not None

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_json_response(self, mock_urlopen):
        """Test handling of JSON response."""
        import json
        json_content = json.dumps({'status': 'ok', 'data': [1, 2, 3]}).encode('utf-8')
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = json_content
        mock_response.headers.get_content_charset.return_value = 'utf-8'
        mock_response.headers = {'Content-Type': 'application/json'}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        result = fetch_url("https://example.com")

        assert result['success'] is True
        # Verify content can be parsed as JSON
        parsed = json.loads(result['content'])
        assert parsed['status'] == 'ok'

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_html_response(self, mock_urlopen):
        """Test handling of HTML response."""
        html_content = b'<!DOCTYPE html><html><body>Hello</body></html>'
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = html_content
        mock_response.headers.get_content_charset.return_value = 'utf-8'
        mock_response.headers = {'Content-Type': 'text/html'}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        result = fetch_url("https://example.com")

        assert result['success'] is True
        assert '<html>' in result['content']

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_with_query_parameters(self, mock_urlopen):
        """Test URL with query parameters."""
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = b'content'
        mock_response.headers.get_content_charset.return_value = 'utf-8'
        mock_response.headers = {}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        result = fetch_url("https://example.com/search?q=test&page=1")

        assert result['success'] is True
        # Verify the URL was passed correctly
        call_args = mock_urlopen.call_args
        request = call_args[0][0]
        assert 'q=test' in request.full_url
        assert 'page=1' in request.full_url

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_custom_timeout(self, mock_urlopen):
        """Test that custom timeout is passed to urlopen."""
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = b'content'
        mock_response.headers.get_content_charset.return_value = 'utf-8'
        mock_response.headers = {}
        mock_response.__enter__ = Mock(return_value=mock_response)
        mock_response.__exit__ = Mock(return_value=None)
        mock_urlopen.return_value = mock_response

        fetch_url("https://example.com", timeout=30)

        # Verify timeout was passed to urlopen
        call_args = mock_urlopen.call_args
        assert call_args[1]['timeout'] == 30


# =============================================================================
# Test for HTTP Error with Content
# =============================================================================

class TestFetchURLHTTPErrorWithContent:
    """Tests for HTTP errors that include response content."""

    @patch('url_fetcher.urllib.request.urlopen')
    def test_fetch_url_404_with_error_content(self, mock_urlopen):
        """Test that 404 error with content is handled."""
        # Create a mock error with content
        error_fp = MagicMock()
        error_fp.read.return_value = b'{"error": "Not found"}'
        
        http_error = HTTPError(
            url="https://example.com",
            code=404,
            msg="Not Found",
            hdrs={'Content-Type': 'application/json'},
            fp=error_fp
        )
        mock_urlopen.side_effect = http_error

        result = fetch_url("https://example.com")

        assert result['success'] is False
        assert result['status_code'] == 404


# =============================================================================
# Markers Configuration
# =============================================================================

def pytest_configure(config):
    """Configure custom pytest markers."""
    config.addinivalue_line(
        "markers",
        "integration: mark test as an integration test (requires network)"
    )


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
