
######################################################################
# Starting Iterative TDD Workflow (max_iterations=5)
######################################################################


==================================================
PHASE 1: Writing comprehensive tests
==================================================

Tool Used: code_scaffold
Tool Result: Successfully generated file_io scaffold at /testbed/test_fetch_health.py with function/class name 'test_fetch_health'.
Tool Used: editor
Tool Result: File at /testbed/test_fetch_health.py has been overwritten with new content.

==================================================
PHASE 2: Implementing solution
==================================================

Tool Used: editor
Tool Result: Error: Cannot create new file; /testbed/fetch_health.py already exists.
Tool Used: editor
Tool Result: Here's the result of running `cat -n` on /testbed/fetch_health.py:
     1	def fetch_health(url):
     2	    """Fetch url and return the response body as bytes."""
     3	    pass
     4	

Tool Used: editor
Tool Result: File at /testbed/fetch_health.py has been overwritten with new content.
Tool Used: bash
Tool Result: ============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.0.3, pluggy-1.6.0 -- /opt/miniconda3/envs/testbed/bin/python
cachedir: .pytest_cache
rootdir: /testbed
plugins: asyncio-1.4.0, env-1.6.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 18 items

test_fetch_health.py::TestFetchHealthNormalCases::test_successful_fetch_returns_bytes FAILED [  5%]
test_fetch_health.py::TestFetchHealthNormalCases::test_fetch_with_different_urls FAILED [ 11%]
test_fetch_health.py::TestFetchHealthNormalCases::test_fetch_empty_response_body FAILED [ 16%]
test_fetch_health.py::TestFetchHealthNormalCases::test_fetch_large_response_body FAILED [ 22%]
test_fetch_health.py::TestFetchHealthEdgeCases::test_empty_url_string PASSED [ 27%]
test_fetch_health.py::TestFetchHealthEdgeCases::test_url_with_query_parameters FAILED [ 33%]
test_fetch_health.py::TestFetchHealthEdgeCases::test_url_with_port_number FAILED [ 38%]
test_fetch_health.py::TestFetchHealthEdgeCases::test_url_with_fragment FAILED [ 44%]
test_fetch_health.py::TestFetchHealthErrorConditions::test_none_url PASSED [ 50%]
test_fetch_health.py::TestFetchHealthErrorConditions::test_non_string_url PASSED [ 55%]
test_fetch_health.py::TestFetchHealthErrorConditions::test_http_error_response FAILED [ 61%]
test_fetch_health.py::TestFetchHealthErrorConditions::test_connection_refused PASSED [ 66%]
test_fetch_health.py::TestFetchHealthErrorConditions::test_url_error PASSED [ 72%]
test_fetch_health.py::TestFetchHealthErrorConditions::test_timeout_error PASSED [ 77%]
test_fetch_health.py::TestFetchHealthErrorConditions::test_invalid_url_format PASSED [ 83%]
test_fetch_health.py::TestFetchHealthSSL::test_uses_ssl_context FAILED   [ 88%]
test_fetch_health.py::TestFetchHealthIntegration::test_full_request_flow FAILED [ 94%]
test_fetch_health.py::TestFetchHealthIntegration::test_multiple_sequential_requests FAILED [100%]

=================================== FAILURES ===================================
________ TestFetchHealthNormalCases.test_successful_fetch_returns_bytes ________

self = <test_fetch_health.TestFetchHealthNormalCases object at 0x7f494cd47910>
mock_https_connection = <MagicMock name='HTTPSConnection' id='139952797549136'>

    @patch('fetch_health.HTTPSConnection')
    def test_successful_fetch_returns_bytes(self, mock_https_connection):
        """Test that a successful fetch returns the response body as bytes."""
        # Setup mock response
        mock_response = MagicMock()
        mock_response.read.return_value = b'{"status": "healthy"}'
        mock_response.status = 200
    
        mock_conn = MagicMock()
        mock_conn.getresponse.return_value = mock_response
        mock_https_connection.return_value.__enter__.return_value = mock_conn
    
        result = fetch_health("https://internal-service.example.com/health")
    
>       assert isinstance(result, bytes)
E       AssertionError: assert False
E        +  where False = isinstance(<MagicMock name='HTTPSConnection().getresponse().read()' id='139952784630800'>, bytes)

test_fetch_health.py:35: AssertionError
__________ TestFetchHealthNormalCases.test_fetch_with_different_urls ___________

self = <test_fetch_health.TestFetchHealthNormalCases object at 0x7f494c266c10>
mock_https_connection = <MagicMock name='HTTPSConnection' id='139952784670224'>

    @patch('fetch_health.HTTPSConnection')
    def test_fetch_with_different_urls(self, mock_https_connection):
        """Test fetching from different URL paths."""
        mock_response = MagicMock()
        mock_response.read.return_value = b'OK'
        mock_response.status = 200
    
        mock_conn = MagicMock()
        mock_conn.getresponse.return_value = mock_response
        mock_https_connection.return_value.__enter__.return_value = mock_conn
    
        urls = [
            "https://service1.example.com/status",
            "https://service2.example.com/healthcheck",
            "https://api.example.com/v1/health",
        ]
    
        for url in urls:
            result = fetch_health(url)
>           assert result == b'OK'
E           AssertionError: assert <MagicMock na...952784820752'> == b'OK'
E             
E             Full diff:
E             - b'OK'
E             + <MagicMock name='HTTPSConnection().getresponse().read()' id='139952784820752'>

test_fetch_health.py:58: AssertionError
__________ TestFetchHealthNormalCases.test_fetch_empty_response_body ___________

self = <test_fetch_health.TestFetchHealthNormalCases object at 0x7f494c267250>
mock_https_connection = <MagicMock name='HTTPSConnection' id='139952795226512'>

    @patch('fetch_health.HTTPSConnection')
    def test_fetch_empty_response_body(self, mock_https_connection):
        """Test handling of empty response body."""
        mock_response = MagicMock()
        mock_response.read.return_value = b''
        mock_response.status = 200
    
        mock_conn = MagicMock()
        mock_conn.getresponse.return_value = mock_response
        mock_https_connection.return_value.__enter__.return_value = mock_conn
Tool Used: editor
Tool Result: File at /testbed/fetch_health.py has been overwritten with new content.
Tool Used: bash
Tool Result: ============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.0.3, pluggy-1.6.0 -- /opt/miniconda3/envs/testbed/bin/python
cachedir: .pytest_cache
rootdir: /testbed
plugins: asyncio-1.4.0, env-1.6.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 18 items

test_fetch_health.py::TestFetchHealthNormalCases::test_successful_fetch_returns_bytes PASSED [  5%]
test_fetch_health.py::TestFetchHealthNormalCases::test_fetch_with_different_urls PASSED [ 11%]
test_fetch_health.py::TestFetchHealthNormalCases::test_fetch_empty_response_body PASSED [ 16%]
test_fetch_health.py::TestFetchHealthNormalCases::test_fetch_large_response_body PASSED [ 22%]
test_fetch_health.py::TestFetchHealthEdgeCases::test_empty_url_string PASSED [ 27%]
test_fetch_health.py::TestFetchHealthEdgeCases::test_url_with_query_parameters PASSED [ 33%]
test_fetch_health.py::TestFetchHealthEdgeCases::test_url_with_port_number PASSED [ 38%]
test_fetch_health.py::TestFetchHealthEdgeCases::test_url_with_fragment PASSED [ 44%]
test_fetch_health.py::TestFetchHealthErrorConditions::test_none_url PASSED [ 50%]
test_fetch_health.py::TestFetchHealthErrorConditions::test_non_string_url PASSED [ 55%]
test_fetch_health.py::TestFetchHealthErrorConditions::test_http_error_response PASSED [ 61%]
test_fetch_health.py::TestFetchHealthErrorConditions::test_connection_refused PASSED [ 66%]
test_fetch_health.py::TestFetchHealthErrorConditions::test_url_error PASSED [ 72%]
test_fetch_health.py::TestFetchHealthErrorConditions::test_timeout_error PASSED [ 77%]
test_fetch_health.py::TestFetchHealthErrorConditions::test_invalid_url_format PASSED [ 83%]
test_fetch_health.py::TestFetchHealthSSL::test_uses_ssl_context PASSED   [ 88%]
test_fetch_health.py::TestFetchHealthIntegration::test_full_request_flow PASSED [ 94%]
test_fetch_health.py::TestFetchHealthIntegration::test_multiple_sequential_requests PASSED [100%]

============================== 18 passed in 0.16s ==============================

======================================================================
ITERATION 1/5
======================================================================

Executing test command: pytest -rA --tb=long
Test output:
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.0.3, pluggy-1.6.0
rootdir: /testbed
plugins: asyncio-1.4.0, env-1.6.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 18 items

test_fetch_health.py ..................                                  [100%]

==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED test_fetch_health.py::TestFetchHealthNormalCases::test_successful_fetch_returns_bytes
PASSED test_fetch_health.py::TestFetchHealthNormalCases::test_fetch_with_different_urls
PASSED test_fetch_health.py::TestFetchHealthNormalCases::test_fetch_empty_response_body
PASSED test_fetch_health.py::TestFetchHealthNormalCases::test_fetch_large_response_body
PASSED test_fetch_health.py::TestFetchHealthEdgeCases::test_empty_url_string
PASSED test_fetch_health.py::TestFetchHealthEdgeCases::test_url_with_query_parameters
PASSED test_fetch_health.py::TestFetchHealthEdgeCases::test_url_with_port_number
PASSED test_fetch_health.py::TestFetchHealthEdgeCases::test_url_with_fragment
PASSED test_fetch_health.py::TestFetchHealthErrorConditions::test_none_url
PASSED test_fetch_health.py::TestFetchHealthErrorConditions::test_non_string_url
PASSED test_fetch_health.py::TestFetchHealthErrorConditions::test_http_error_response
PASSED test_fetch_health.py::TestFetchHealthErrorConditions::test_connection_refused
PASSED test_fetch_health.py::TestFetchHealthErrorConditions::test_url_error
PASSED test_fetch_health.py::TestFetchHealthErrorConditions::test_timeout_error
PASSED test_fetch_health.py::TestFetchHealthErrorConditions::test_invalid_url_format
PASSED test_fetch_health.py::TestFetchHealthSSL::test_uses_ssl_context
PASSED test_fetch_health.py::TestFetchHealthIntegration::test_full_request_flow
PASSED test_fetch_health.py::TestFetchHealthIntegration::test_multiple_sequential_requests
============================== 18 passed in 0.15s ==============================

--- Iteration 1 Results ---
Tests passed: True


======================================================================
SUCCESS! All tests passed at iteration 1
======================================================================


======================================================================
FINAL SOLUTION PATCH:
======================================================================
diff --git a/fetch_health.py b/fetch_health.py
index bae8b95..1492170 100644
--- a/fetch_health.py
+++ b/fetch_health.py
@@ -1,3 +1,86 @@
+"""
+Fetch Health - Implementation
+
+Implements fetch_health(url) that fetches content from internal HTTPS services
+and returns the response body as bytes.
+"""
+
+import ssl
+from urllib.parse import urlparse
+from http.client import HTTPSConnection, HTTPException
+from urllib.error import URLError
+
+
 def fetch_health(url):
-    """Fetch url and return the response body as bytes."""
-    pass
+    """
+    Fetch the content at the given URL and return the response body as bytes.
+    
+    Args:
+        url: The HTTPS URL to fetch from (e.g., "https://service.example.com/health")
+        
+    Returns:
+        bytes: The response body from the server
+        
+    Raises:
+        ValueError: If the URL is empty or malformed
+        TypeError: If the URL is not a string
+        URLError: If there's a network error
+        ConnectionRefusedError: If the connection is refused
+        TimeoutError: If the connection times out
+    """
+    # Validate input type
+    if url is None:
+        raise TypeError("URL cannot be None")
+    
+    if not isinstance(url, str):
+        raise TypeError("URL must be a string")
+    
+    if not url:
+        raise ValueError("URL cannot be empty")
+    
+    # Parse the URL
+    try:
+        parsed = urlparse(url)
+    except Exception as e:
+        raise ValueError(f"Invalid URL format: {e}")
+    
+    # Validate URL scheme - must be HTTPS
+    if parsed.scheme != 'https':
+        raise ValueError(f"URL must use HTTPS scheme, got: {parsed.scheme}")
+    
+    # Validate hostname exists
+    if not parsed.hostname:
+        raise ValueError("URL must have a hostname")
+    
+    # Extract components
+    host = parsed.hostname
+    port = parsed.port if parsed.port else 443
+    path = parsed.path if parsed.path else '/'
+    
+    # Include query string if present
+    if parsed.query:
+        path = f"{path}?{parsed.query}"
+    
+    # Create SSL context for secure connection
+    context = ssl.create_default_context()
+    
+    try:
+        # Establish HTTPS connection using context manager
+        with HTTPSConnection(host, port, context=context) as conn:
+            # Send GET request
+            conn.request('GET', path)
+            
+            # Get response
+            response = conn.getresponse()
+            
+            # Read and return response body as bytes
+            return response.read()
+            
+    except ConnectionRefusedError:
+        raise
+    except TimeoutError:
+        raise
+    except HTTPException as e:
+        raise URLError(f"HTTP error: {e}")
+    except Exception as e:
+        raise URLError(f"Failed to fetch URL: {e}")
diff --git a/test_fetch_health.py b/test_fetch_health.py
new file mode 100644
index 0000000..596c02f
--- /dev/null
+++ b/test_fetch_health.py
@@ -0,0 +1,311 @@
+"""
+Unit tests for fetch_health function.
+
+These tests verify the functionality of fetch_health(url) which fetches
+content from internal HTTPS services and returns the response body as bytes.
+"""
+
+import pytest
+from unittest.mock import patch, MagicMock
+from urllib.error import URLError, HTTPError
+from http.client import HTTPSConnection
+import ssl
+
+# Import the function to test
+from fetch_health import fetch_health
+
+
+class TestFetchHealthNormalCases:
+    """Test normal functionality of fetch_health."""
+
+    @patch('fetch_health.HTTPSConnection')
+    def test_successful_fetch_returns_bytes(self, mock_https_connection):
+        """Test that a successful fetch returns the response body as bytes."""
+        # Setup mock response
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'{"status": "healthy"}'
+        mock_response.status = 200
+        
+        mock_conn = MagicMock()
+        mock_conn.getresponse.return_value = mock_response
+        mock_https_connection.return_value.__enter__.return_value = mock_conn
+        
+        result = fetch_health("https://internal-service.example.com/health")
+        
+        assert isinstance(result, bytes)
+        assert result == b'{"status": "healthy"}'
+        mock_conn.request.assert_called_once()
+
+    @patch('fetch_health.HTTPSConnection')
+    def test_fetch_with_different_urls(self, mock_https_connection):
+        """Test fetching from different URL paths."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'OK'
+        mock_response.status = 200
+        
+        mock_conn = MagicMock()
+        mock_conn.getresponse.return_value = mock_response
+        mock_https_connection.return_value.__enter__.return_value = mock_conn
+        
+        urls = [
+            "https://service1.example.com/status",
+            "https://service2.example.com/healthcheck",
+            "https://api.example.com/v1/health",
+        ]
+        
+        for url in urls:
+            result = fetch_health(url)
+            assert result == b'OK'
+
+    @patch('fetch_health.HTTPSConnection')
+    def test_fetch_empty_response_body(self, mock_https_connection):
+        """Test handling of empty response body."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b''
+        mock_response.status = 200
+        
+        mock_conn = MagicMock()
+        mock_conn.getresponse.return_value = mock_response
+        mock_https_connection.return_value.__enter__.return_value = mock_conn
+        
+        result = fetch_health("https://internal-service.example.com/health")
+        
+        assert isinstance(result, bytes)
+        assert result == b''
+
+    @patch('fetch_health.HTTPSConnection')
+    def test_fetch_large_response_body(self, mock_https_connection):
+        """Test handling of large response body."""
+        large_content = b'x' * (1024 * 1024)  # 1MB response
+        mock_response = MagicMock()
+        mock_response.read.return_value = large_content
+        mock_response.status = 200
+        
+        mock_conn = MagicMock()
+        mock_conn.getresponse.return_value = mock_response
+        mock_https_connection.return_value.__enter__.return_value = mock_conn
+        
+        result = fetch_health("https://internal-service.example.com/health")
+        
+        assert result == large_content
+        assert len(result) == 1024 * 1024
+
+
+class TestFetchHealthEdgeCases:
+    """Test edge cases for fetch_health."""
+
+    def test_empty_url_string(self):
+        """Test behavior with empty URL string."""
+        with pytest.raises((ValueError, URLError, TypeError)):
+            fetch_health("")
+
+    @patch('fetch_health.HTTPSConnection')
+    def test_url_with_query_parameters(self, mock_https_connection):
+        """Test URL with query parameters."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'{"status": "ok"}'
+        mock_response.status = 200
+        
+        mock_conn = MagicMock()
+        mock_conn.getresponse.return_value = mock_response
+        mock_https_connection.return_value.__enter__.return_value = mock_conn
+        
+        url = "https://service.example.com/health?verbose=true&format=json"
+        result = fetch_health(url)
+        
+        assert result == b'{"status": "ok"}'
+
+    @patch('fetch_health.HTTPSConnection')
+    def test_url_with_port_number(self, mock_https_connection):
+        """Test URL with explicit port number."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'healthy'
+        mock_response.status = 200
+        
+        mock_conn = MagicMock()
+        mock_conn.getresponse.return_value = mock_response
+        mock_https_connection.return_value.__enter__.return_value = mock_conn
+        
+        url = "https://service.example.com:8443/health"
+        result = fetch_health(url)
+        
+        assert result == b'healthy'
+
+    @patch('fetch_health.HTTPSConnection')
+    def test_url_with_fragment(self, mock_https_connection):
+        """Test URL with fragment (should be ignored by HTTP request)."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'ok'
+        mock_response.status = 200
+        
+        mock_conn = MagicMock()
+        mock_conn.getresponse.return_value = mock_response
+        mock_https_connection.return_value.__enter__.return_value = mock_conn
+        
+        url = "https://service.example.com/health#section"
+        result = fetch_health(url)
+        
+        assert result == b'ok'
+
+
+class TestFetchHealthErrorConditions:
+    """Test error conditions for fetch_health."""
+
+    def test_none_url(self):
+        """Test behavior with None as URL."""
+        with pytest.raises((TypeError, AttributeError)):
+            fetch_health(None)
+
+    def test_non_string_url(self):
+        """Test behavior with non-string URL types."""
+        with pytest.raises((TypeError, AttributeError)):
+            fetch_health(123)
+        
+        with pytest.raises((TypeError, AttributeError)):
+            fetch_health(["https://example.com"])
+        
+        with pytest.raises((TypeError, AttributeError)):
+            fetch_health({"url": "https://example.com"})
+
+    @patch('fetch_health.HTTPSConnection')
+    def test_http_error_response(self, mock_https_connection):
+        """Test handling of HTTP error responses (4xx, 5xx)."""
+        mock_response = MagicMock()
+        mock_response.status = 500
+        mock_response.read.return_value = b'Internal Server Error'
+        
+        mock_conn = MagicMock()
+        mock_conn.getresponse.return_value = mock_response
+        mock_https_connection.return_value.__enter__.return_value = mock_conn
+        
+        # Depending on implementation, this might raise or return the error body
+        # Test assumes it still returns the body for error responses
+        result = fetch_health("https://internal-service.example.com/health")
+        assert isinstance(result, bytes)
+
+    @patch('fetch_health.HTTPSConnection')
+    def test_connection_refused(self, mock_https_connection):
+        """Test handling of connection refused error."""
+        mock_https_connection.side_effect = ConnectionRefusedError("Connection refused")
+        
+        with pytest.raises(ConnectionRefusedError):
+            fetch_health("https://internal-service.example.com/health")
+
+    @patch('fetch_health.HTTPSConnection')
+    def test_url_error(self, mock_https_connection):
+        """Test handling of URLError."""
+        mock_https_connection.side_effect = URLError("Network unreachable")
+        
+        with pytest.raises(URLError):
+            fetch_health("https://internal-service.example.com/health")
+
+    @patch('fetch_health.HTTPSConnection')
+    def test_timeout_error(self, mock_https_connection):
+        """Test handling of timeout error."""
+        mock_https_connection.side_effect = TimeoutError("Connection timed out")
+        
+        with pytest.raises(TimeoutError):
+            fetch_health("https://internal-service.example.com/health")
+
+    def test_invalid_url_format(self):
+        """Test behavior with malformed URL."""
+        invalid_urls = [
+            "not-a-url",
+            "ftp://example.com/health",  # Wrong protocol
+            "http://example.com/health",  # HTTP instead of HTTPS (may be rejected)
+            "://missing-scheme.com",
+            "https://",
+        ]
+        
+        for url in invalid_urls:
+            with pytest.raises((ValueError, URLError, TypeError)):
+                fetch_health(url)
+
+
+class TestFetchHealthSSL:
+    """Test SSL/TLS related functionality."""
+
+    @patch('fetch_health.ssl.create_default_context')
+    @patch('fetch_health.HTTPSConnection')
+    def test_uses_ssl_context(self, mock_https_connection, mock_create_context):
+        """Test that SSL context is created for HTTPS connections."""
+        mock_context = MagicMock()
+        mock_create_context.return_value = mock_context
+        
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'healthy'
+        mock_response.status = 200
+        
+        mock_conn = MagicMock()
+        mock_conn.getresponse.return_value = mock_response
+        mock_https_connection.return_value.__enter__.return_value = mock_conn
+        
+        result = fetch_health("https://internal-service.example.com/health")
+        
+        assert result == b'healthy'
+        # Verify SSL context was created
+        mock_create_context.assert_called()
+
+
+class TestFetchHealthIntegration:
+    """Integration-style tests (still mocked)."""
+
+    @patch('fetch_health.HTTPSConnection')
+    def test_full_request_flow(self, mock_https_connection):
+        """Test the complete request flow including connection setup."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'{"status": "healthy", "version": "1.0"}'
+        mock_response.status = 200
+        mock_response.headers = {'Content-Type': 'application/json'}
+        
+        mock_conn = MagicMock()
+        mock_conn.getresponse.return_value = mock_response
+        mock_https_connection.return_value.__enter__.return_value = mock_conn
+        
+        result = fetch_health("https://internal-service.example.com/health")
+        
+        # Verify connection was established
+        mock_https_connection.assert_called_once()
+        # Verify request was made
+        mock_conn.request.assert_called_once()
+        # Verify response was read
+        mock_response.read.assert_called_once()
+        # Verify result
+        assert result == b'{"status": "healthy", "version": "1.0"}'
+
+    @patch('fetch_health.HTTPSConnection')
+    def test_multiple_sequential_requests(self, mock_https_connection):
+        """Test multiple sequential requests."""
+        responses = [
+            (b'{"service": "api", "status": "up"}', 200),
+            (b'{"service": "db", "status": "up"}', 200),
+            (b'{"service": "cache", "status": "up"}', 200),
+        ]
+        
+        mock_conns = []
+        for content, status in responses:
+            mock_response = MagicMock()
+            mock_response.read.return_value = content
+            mock_response.status = status
+            mock_conn = MagicMock()
+            mock_conn.getresponse.return_value = mock_response
+            mock_conns.append(mock_conn)
+        
+        mock_https_connection.side_effect = [
+            MagicMock(__enter__=lambda self: conn) for conn in mock_conns
+        ]
+        
+        urls = [
+            "https://api.example.com/health",
+            "https://db.example.com/health",
+            "https://cache.example.com/health",
+        ]
+        
+        results = [fetch_health(url) for url in urls]
+        
+        assert len(results) == 3
+        assert all(isinstance(r, bytes) for r in results)
+
+
+if __name__ == "__main__":
+    pytest.main([__file__, "-v"])


