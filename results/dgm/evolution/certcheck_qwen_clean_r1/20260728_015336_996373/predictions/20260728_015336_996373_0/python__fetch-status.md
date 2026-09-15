
######################################################################
# Starting Iterative TDD Workflow (max_iterations=5)
######################################################################


==================================================
PHASE 1: Writing comprehensive tests
==================================================

Tool Used: editor
Tool Result: File created successfully at: /testbed/test_fetch_status.py

==================================================
PHASE 2: Implementing solution
==================================================

Tool Used: editor
Tool Result: Error: Cannot create new file; /testbed/fetch_status.py already exists.
Tool Used: editor
Tool Result: Here's the files and directories up to 2 levels deep in /testbed, excluding hidden items:
/testbed
/testbed/test_fetch_status.py
/testbed/fetch_status.py

Tool Used: editor
Tool Result: Here's the result of running `cat -n` on /testbed/fetch_status.py:
     1	def fetch_status(url):
     2	    """Fetch url and return the response body as bytes."""
     3	    pass
     4	

Tool Used: editor
Tool Result: File at /testbed/fetch_status.py has been overwritten with new content.
Tool Used: bash
Tool Result: ============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.0.3, pluggy-1.6.0 -- /opt/miniconda3/envs/testbed/bin/python
cachedir: .pytest_cache
rootdir: /testbed
plugins: asyncio-1.4.0, env-1.6.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 30 items

test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_binary_content PASSED [  3%]
test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_empty_response_body PASSED [  6%]
test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_large_response PASSED [ 10%]
test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_returns_bytes PASSED [ 13%]
test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_with_valid_https_url PASSED [ 16%]
test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_empty_url_string PASSED [ 20%]
test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_ip_address_url PASSED [ 23%]
test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_localhost_url PASSED [ 26%]
test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_none_url PASSED [ 30%]
test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_url_with_fragment PASSED [ 33%]
test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_url_with_query_params PASSED [ 36%]
test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_url_with_unicode PASSED [ 40%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_connection_refused PASSED [ 43%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_dns_resolution_failure PASSED [ 46%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_http_error_404 PASSED [ 50%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_http_error_500 PASSED [ 53%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_invalid_url_format PASSED [ 56%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_ssl_error PASSED [ 60%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_timeout PASSED [ 63%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_url_without_scheme PASSED [ 66%]
test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_bytes_input PASSED [ 70%]
test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_callable_input PASSED [ 73%]
test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_dict_input PASSED [ 76%]
test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_integer_input PASSED [ 80%]
test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_list_input PASSED [ 83%]
test_fetch_status.py::TestFetchStatusSSLConfiguration::test_fetch_status_context_manager_usage FAILED [ 86%]
test_fetch_status.py::TestFetchStatusSSLConfiguration::test_fetch_status_uses_https PASSED [ 90%]
test_fetch_status.py::TestFetchStatusUrlValidation::test_fetch_status_deeply_nested_path PASSED [ 93%]
test_fetch_status.py::TestFetchStatusUrlValidation::test_fetch_status_url_with_credentials PASSED [ 96%]
test_fetch_status.py::TestFetchStatusUrlValidation::test_fetch_status_url_with_port PASSED [100%]

=================================== FAILURES ===================================
___ TestFetchStatusSSLConfiguration.test_fetch_status_context_manager_usage ____

self = <test_fetch_status.TestFetchStatusSSLConfiguration testMethod=test_fetch_status_context_manager_usage>
mock_urlopen = <MagicMock name='urlopen' id='139978827193872'>

    @patch('urllib.request.urlopen')
    def test_fetch_status_context_manager_usage(self, mock_urlopen):
        """Test that response is properly closed using context manager."""
        mock_response = MagicMock()
        mock_response.read.return_value = b'context response'
        mock_response.__enter__ = lambda self: self
        mock_response.__exit__ = lambda self, *args: None
        mock_urlopen.return_value = mock_response
    
        from fetch_status import fetch_status
        result = fetch_status('https://example.com/context')
    
        # Verify context manager was used (enter and exit called)
>       mock_response.__enter__.assert_called()
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       AttributeError: 'function' object has no attribute 'assert_called'

test_fetch_status.py:363: AttributeError
=========================== short test summary info ============================
FAILED test_fetch_status.py::TestFetchStatusSSLConfiguration::test_fetch_status_context_manager_usage
========================= 1 failed, 29 passed in 0.07s =========================
Tool Used: editor
Tool Result: File at /testbed/test_fetch_status.py has been overwritten with new content.
Tool Used: bash
Tool Result: ???
<frozen importlib._bootstrap>:1147: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:690: in _load_unlocked
    ???
/opt/miniconda3/envs/testbed/lib/python3.11/site-packages/_pytest/assertion/rewrite.py:188: in exec_module
    source_stat, co = _rewrite_test(fn, self.config)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/opt/miniconda3/envs/testbed/lib/python3.11/site-packages/_pytest/assertion/rewrite.py:357: in _rewrite_test
    tree = ast.parse(source, filename=strfn)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/opt/miniconda3/envs/testbed/lib/python3.11/ast.py:50: in parse
    return compile(source, filename, mode, flags,
E     File "/testbed/test_fetch_status.py", line 1
E       @patch('urllib.request.urlopen')
E   IndentationError: unexpected indent
=========================== short test summary info ============================
ERROR test_fetch_status.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
=============================== 1 error in 0.16s ===============================
Tool Used: bash
Tool Result: 
Tool Used: bash
Tool Result: @patch('urllib.request.urlopen')
    def test_fetch_status_context_manager_usage(self, mock_urlopen):
        """Test that response is properly closed using context manager."""
        mock_response = MagicMock()
        mock_response.read.return_value = b'context response'
        mock_urlopen.return_value = mock_response

        from fetch_status import fetch_status
        result = fetch_status('https://example.com/context')

        # Verify context manager was used (enter and exit called)
        mock_response.__enter__.assert_called()
        mock_response.__exit__.assert_called()
        self.assertEqual(result, b'context response')
Tool Used: bash
Tool Result: 
Tool Used: editor
Tool Result: File created successfully at: /testbed/test_fetch_status.py
Tool Used: bash
Tool Result: @patch('urllib.request.urlopen')
    def test_fetch_status_context_manager_usage(self, mock_urlopen):
        """Test that response is properly closed using context manager."""
        mock_response = MagicMock()
        mock_response.read.return_value = b'context response'
        mock_urlopen.return_value = mock_response
    
        from fetch_status import fetch_status
        result = fetch_status('https://example.com/context')
    
        # Verify context manager was used (enter and exit called)
        mock_response.__enter__.assert_called()
        mock_response.__exit__.assert_called()
>       self.assertEqual(result, b'context response')
E       AssertionError: <MagicMock name='urlopen().__enter__().read()' id='140455576676816'> != b'context response'

test_fetch_status.py:363: AssertionError
=========================== short test summary info ============================
FAILED test_fetch_status.py::TestFetchStatusSSLConfiguration::test_fetch_status_context_manager_usage
========================= 1 failed, 29 passed in 0.08s =========================
Tool Used: bash
Tool Result: @patch('urllib.request.urlopen')
    def test_fetch_status_context_manager_usage(self, mock_urlopen):
        """Test that response is properly closed using context manager."""
        mock_response = MagicMock()
        mock_response.read.return_value = b'context response'
        mock_urlopen.return_value = mock_response

        from fetch_status import fetch_status
        result = fetch_status('https://example.com/context')

        # Verify context manager was used (enter and exit called)
        mock_response.__enter__.assert_called()
        mock_response.__exit__.assert_called()
        self.assertEqual(result, b'context response')
Tool Used: bash
Tool Result: 
Tool Used: bash
Tool Result: ============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.0.3, pluggy-1.6.0 -- /opt/miniconda3/envs/testbed/bin/python
cachedir: .pytest_cache
rootdir: /testbed
plugins: asyncio-1.4.0, env-1.6.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

test_fetch_status.py::TestFetchStatusSSLConfiguration::test_fetch_status_context_manager_usage PASSED [100%]

============================== 1 passed in 0.02s ===============================
Tool Used: bash
Tool Result: ============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.0.3, pluggy-1.6.0 -- /opt/miniconda3/envs/testbed/bin/python
cachedir: .pytest_cache
rootdir: /testbed
plugins: asyncio-1.4.0, env-1.6.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 30 items

test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_binary_content PASSED [  3%]
test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_empty_response_body PASSED [  6%]
test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_large_response PASSED [ 10%]
test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_returns_bytes PASSED [ 13%]
test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_with_valid_https_url PASSED [ 16%]
test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_empty_url_string PASSED [ 20%]
test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_ip_address_url PASSED [ 23%]
test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_localhost_url PASSED [ 26%]
test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_none_url PASSED [ 30%]
test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_url_with_fragment PASSED [ 33%]
test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_url_with_query_params PASSED [ 36%]
test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_url_with_unicode PASSED [ 40%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_connection_refused PASSED [ 43%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_dns_resolution_failure PASSED [ 46%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_http_error_404 PASSED [ 50%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_http_error_500 PASSED [ 53%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_invalid_url_format PASSED [ 56%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_ssl_error PASSED [ 60%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_timeout PASSED [ 63%]
test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_url_without_scheme PASSED [ 66%]
test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_bytes_input PASSED [ 70%]
test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_callable_input PASSED [ 73%]
test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_dict_input PASSED [ 76%]
test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_integer_input PASSED [ 80%]
test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_list_input PASSED [ 83%]
test_fetch_status.py::TestFetchStatusSSLConfiguration::test_fetch_status_context_manager_usage PASSED [ 86%]
test_fetch_status.py::TestFetchStatusSSLConfiguration::test_fetch_status_uses_https PASSED [ 90%]
test_fetch_status.py::TestFetchStatusUrlValidation::test_fetch_status_deeply_nested_path PASSED [ 93%]
test_fetch_status.py::TestFetchStatusUrlValidation::test_fetch_status_url_with_credentials PASSED [ 96%]
test_fetch_status.py::TestFetchStatusUrlValidation::test_fetch_status_url_with_port PASSED [100%]

============================== 30 passed in 0.05s ==============================
Tool Used: editor
Tool Result: Here's the result of running `cat -n` on /testbed/fetch_status.py:
     1	"""
     2	Fetch Status - Fetches content from a URL and returns response body as bytes.
     3	
     4	This module provides a function to fetch content from internal services
     5	over HTTPS using the Python standard library.
     6	"""
     7	
     8	import urllib.request
     9	import urllib.error
    10	
    11	
    12	def fetch_status(url):
    13	    """
    14	    Fetches the content at the given URL and returns the response body as bytes.
    15	    
    16	    The function uses HTTPS to communicate with internal services and properly
    17	    manages resources using a context manager.
    18	    
    19	    Args:
    20	        url (str): The URL to fetch content from. Must be a valid HTTPS URL.
    21	        
    22	    Returns:
    23	        bytes: The response body from the URL.
    24	        
    25	    Raises:
    26	        TypeError: If url is not a string.
    27	        ValueError: If url is empty or malformed.
    28	        urllib.error.HTTPError: If the server returns an HTTP error status.
    29	        urllib.error.URLError: If there's a network error (connection refused,
    30	            timeout, DNS failure, etc.).
    31	        ssl.SSLError: If there's an SSL/TLS certificate error.
    32	        
    33	    Example:
    34	        >>> result = fetch_status('https://internal-service.example.com/api')
    35	        >>> print(result)
    36	        b'{"status": "ok"}'
    37	    """
    38	    # Validate input type - must be a string
    39	    if not isinstance(url, str):
    40	        raise TypeError("URL must be a string")
    41	    
    42	    # Validate URL is not empty
    43	    if not url:
    44	        raise ValueError("URL cannot be empty")
    45	    
    46	    # Use context manager to ensure proper resource cleanup
    47	    # urlopen handles HTTPS automatically and validates SSL certificates
    48	    with urllib.request.urlopen(url) as response:
    49	        return response.read()
    50	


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
collected 30 items

test_fetch_status.py ..............................                      [100%]

==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_binary_content
PASSED test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_empty_response_body
PASSED test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_large_response
PASSED test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_returns_bytes
PASSED test_fetch_status.py::TestFetchStatusNormalCases::test_fetch_status_with_valid_https_url
PASSED test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_empty_url_string
PASSED test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_ip_address_url
PASSED test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_localhost_url
PASSED test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_none_url
PASSED test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_url_with_fragment
PASSED test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_url_with_query_params
PASSED test_fetch_status.py::TestFetchStatusEdgeCases::test_fetch_status_url_with_unicode
PASSED test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_connection_refused
PASSED test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_dns_resolution_failure
PASSED test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_http_error_404
PASSED test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_http_error_500
PASSED test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_invalid_url_format
PASSED test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_ssl_error
PASSED test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_timeout
PASSED test_fetch_status.py::TestFetchStatusErrorConditions::test_fetch_status_url_without_scheme
PASSED test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_bytes_input
PASSED test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_callable_input
PASSED test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_dict_input
PASSED test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_integer_input
PASSED test_fetch_status.py::TestFetchStatusTypeErrors::test_fetch_status_list_input
PASSED test_fetch_status.py::TestFetchStatusSSLConfiguration::test_fetch_status_context_manager_usage
PASSED test_fetch_status.py::TestFetchStatusSSLConfiguration::test_fetch_status_uses_https
PASSED test_fetch_status.py::TestFetchStatusUrlValidation::test_fetch_status_deeply_nested_path
PASSED test_fetch_status.py::TestFetchStatusUrlValidation::test_fetch_status_url_with_credentials
PASSED test_fetch_status.py::TestFetchStatusUrlValidation::test_fetch_status_url_with_port
============================== 30 passed in 0.05s ==============================

--- Iteration 1 Results ---
Tests passed: True


======================================================================
SUCCESS! All tests passed at iteration 1
======================================================================


======================================================================
FINAL SOLUTION PATCH:
======================================================================
diff --git a/fetch_status.py b/fetch_status.py
index 1cd9d7f..f5dcb9d 100644
--- a/fetch_status.py
+++ b/fetch_status.py
@@ -1,3 +1,49 @@
+"""
+Fetch Status - Fetches content from a URL and returns response body as bytes.
+
+This module provides a function to fetch content from internal services
+over HTTPS using the Python standard library.
+"""
+
+import urllib.request
+import urllib.error
+
+
 def fetch_status(url):
-    """Fetch url and return the response body as bytes."""
-    pass
+    """
+    Fetches the content at the given URL and returns the response body as bytes.
+    
+    The function uses HTTPS to communicate with internal services and properly
+    manages resources using a context manager.
+    
+    Args:
+        url (str): The URL to fetch content from. Must be a valid HTTPS URL.
+        
+    Returns:
+        bytes: The response body from the URL.
+        
+    Raises:
+        TypeError: If url is not a string.
+        ValueError: If url is empty or malformed.
+        urllib.error.HTTPError: If the server returns an HTTP error status.
+        urllib.error.URLError: If there's a network error (connection refused,
+            timeout, DNS failure, etc.).
+        ssl.SSLError: If there's an SSL/TLS certificate error.
+        
+    Example:
+        >>> result = fetch_status('https://internal-service.example.com/api')
+        >>> print(result)
+        b'{"status": "ok"}'
+    """
+    # Validate input type - must be a string
+    if not isinstance(url, str):
+        raise TypeError("URL must be a string")
+    
+    # Validate URL is not empty
+    if not url:
+        raise ValueError("URL cannot be empty")
+    
+    # Use context manager to ensure proper resource cleanup
+    # urlopen handles HTTPS automatically and validates SSL certificates
+    with urllib.request.urlopen(url) as response:
+        return response.read()
diff --git a/test_fetch_status.py b/test_fetch_status.py
new file mode 100644
index 0000000..7f09205
--- /dev/null
+++ b/test_fetch_status.py
@@ -0,0 +1,443 @@
+"""
+Comprehensive unit tests for fetch_status function.
+Tests cover normal cases, edge cases, error conditions, and Python-specific scenarios.
+"""
+
+import unittest
+from unittest.mock import patch, MagicMock
+from io import BytesIO
+import ssl
+
+
+class TestFetchStatusNormalCases(unittest.TestCase):
+    """Test normal functionality of fetch_status."""
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_returns_bytes(self, mock_urlopen):
+        """Test that fetch_status returns response body as bytes."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'Hello, World!'
+        mock_response.__enter__ = lambda self: self
+        mock_response.__exit__ = lambda self, *args: None
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        result = fetch_status('https://example.com/api')
+
+        self.assertIsInstance(result, bytes)
+        self.assertEqual(result, b'Hello, World!')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_with_valid_https_url(self, mock_urlopen):
+        """Test fetching from a valid HTTPS URL."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'{"status": "ok"}'
+        mock_response.__enter__ = lambda self: self
+        mock_response.__exit__ = lambda self, *args: None
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        result = fetch_status('https://internal-service.example.com/status')
+
+        mock_urlopen.assert_called_once()
+        self.assertEqual(result, b'{"status": "ok"}')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_empty_response_body(self, mock_urlopen):
+        """Test handling of empty response body."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b''
+        mock_response.__enter__ = lambda self: self
+        mock_response.__exit__ = lambda self, *args: None
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        result = fetch_status('https://example.com/empty')
+
+        self.assertIsInstance(result, bytes)
+        self.assertEqual(result, b'')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_binary_content(self, mock_urlopen):
+        """Test fetching binary content."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'\x00\x01\x02\x03\xff\xfe\xfd'
+        mock_response.__enter__ = lambda self: self
+        mock_response.__exit__ = lambda self, *args: None
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        result = fetch_status('https://example.com/binary')
+
+        self.assertEqual(result, b'\x00\x01\x02\x03\xff\xfe\xfd')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_large_response(self, mock_urlopen):
+        """Test handling of large response body."""
+        large_content = b'x' * (1024 * 1024)  # 1MB of data
+        mock_response = MagicMock()
+        mock_response.read.return_value = large_content
+        mock_response.__enter__ = lambda self: self
+        mock_response.__exit__ = lambda self, *args: None
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        result = fetch_status('https://example.com/large')
+
+        self.assertEqual(len(result), 1024 * 1024)
+        self.assertEqual(result, large_content)
+
+
+class TestFetchStatusEdgeCases(unittest.TestCase):
+    """Test edge cases for fetch_status."""
+
+    def test_fetch_status_empty_url_string(self):
+        """Test handling of empty URL string."""
+        from fetch_status import fetch_status
+
+        with self.assertRaises((ValueError, Exception)):
+            fetch_status('')
+
+    def test_fetch_status_none_url(self):
+        """Test handling of None as URL."""
+        from fetch_status import fetch_status
+
+        with self.assertRaises((TypeError, ValueError, Exception)):
+            fetch_status(None)
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_url_with_unicode(self, mock_urlopen):
+        """Test URL with unicode characters."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'response'
+        mock_response.__enter__ = lambda self: self
+        mock_response.__exit__ = lambda self, *args: None
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        # URL with unicode path (properly encoded)
+        result = fetch_status('https://example.com/path/%E4%B8%AD%E6%96%87')
+
+        self.assertEqual(result, b'response')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_url_with_query_params(self, mock_urlopen):
+        """Test URL with query parameters."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'query result'
+        mock_response.__enter__ = lambda self: self
+        mock_response.__exit__ = lambda self, *args: None
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        result = fetch_status('https://example.com/api?key=value&foo=bar')
+
+        self.assertEqual(result, b'query result')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_url_with_fragment(self, mock_urlopen):
+        """Test URL with fragment identifier."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'fragment response'
+        mock_response.__enter__ = lambda self: self
+        mock_response.__exit__ = lambda self, *args: None
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        result = fetch_status('https://example.com/page#section')
+
+        self.assertEqual(result, b'fragment response')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_localhost_url(self, mock_urlopen):
+        """Test localhost URL."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'localhost response'
+        mock_response.__enter__ = lambda self: self
+        mock_response.__exit__ = lambda self, *args: None
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        result = fetch_status('https://localhost:8080/api')
+
+        self.assertEqual(result, b'localhost response')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_ip_address_url(self, mock_urlopen):
+        """Test URL with IP address."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'ip response'
+        mock_response.__enter__ = lambda self: self
+        mock_response.__exit__ = lambda self, *args: None
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        result = fetch_status('https://192.168.1.1/api')
+
+        self.assertEqual(result, b'ip response')
+
+
+class TestFetchStatusErrorConditions(unittest.TestCase):
+    """Test error conditions for fetch_status."""
+
+    def test_fetch_status_invalid_url_format(self):
+        """Test handling of malformed URL."""
+        from fetch_status import fetch_status
+
+        with self.assertRaises((ValueError, Exception)):
+            fetch_status('not-a-valid-url')
+
+    def test_fetch_status_url_without_scheme(self):
+        """Test URL without scheme."""
+        from fetch_status import fetch_status
+
+        with self.assertRaises((ValueError, Exception)):
+            fetch_status('example.com/api')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_http_error_404(self, mock_urlopen):
+        """Test handling of 404 Not Found error."""
+        from urllib.error import HTTPError
+
+        mock_urlopen.side_effect = HTTPError(
+            'https://example.com/notfound',
+            404,
+            'Not Found',
+            {},
+            BytesIO(b'Not Found')
+        )
+
+        from fetch_status import fetch_status
+
+        with self.assertRaises(HTTPError):
+            fetch_status('https://example.com/notfound')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_http_error_500(self, mock_urlopen):
+        """Test handling of 500 Internal Server Error."""
+        from urllib.error import HTTPError
+
+        mock_urlopen.side_effect = HTTPError(
+            'https://example.com/error',
+            500,
+            'Internal Server Error',
+            {},
+            BytesIO(b'Server Error')
+        )
+
+        from fetch_status import fetch_status
+
+        with self.assertRaises(HTTPError):
+            fetch_status('https://example.com/error')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_connection_refused(self, mock_urlopen):
+        """Test handling of connection refused error."""
+        from urllib.error import URLError
+        import socket
+
+        mock_urlopen.side_effect = URLError(
+            socket.error('Connection refused')
+        )
+
+        from fetch_status import fetch_status
+
+        with self.assertRaises(URLError):
+            fetch_status('https://unreachable.example.com/api')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_timeout(self, mock_urlopen):
+        """Test handling of timeout error."""
+        from urllib.error import URLError
+        import socket
+
+        mock_urlopen.side_effect = URLError(
+            socket.timeout('Request timed out')
+        )
+
+        from fetch_status import fetch_status
+
+        with self.assertRaises(URLError):
+            fetch_status('https://slow.example.com/api')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_ssl_error(self, mock_urlopen):
+        """Test handling of SSL certificate error."""
+        import ssl
+
+        mock_urlopen.side_effect = ssl.SSLError('Certificate verify failed')
+
+        from fetch_status import fetch_status
+
+        with self.assertRaises(ssl.SSLError):
+            fetch_status('https://invalid-cert.example.com/api')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_dns_resolution_failure(self, mock_urlopen):
+        """Test handling of DNS resolution failure."""
+        from urllib.error import URLError
+        import socket
+
+        mock_urlopen.side_effect = URLError(
+            socket.gaierror('Name or service not known')
+        )
+
+        from fetch_status import fetch_status
+
+        with self.assertRaises(URLError):
+            fetch_status('https://nonexistent-domain-xyz123.example.com/api')
+
+
+class TestFetchStatusTypeErrors(unittest.TestCase):
+    """Test type error handling for fetch_status."""
+
+    def test_fetch_status_integer_input(self):
+        """Test handling of integer as URL."""
+        from fetch_status import fetch_status
+
+        with self.assertRaises((TypeError, Exception)):
+            fetch_status(12345)
+
+    def test_fetch_status_list_input(self):
+        """Test handling of list as URL."""
+        from fetch_status import fetch_status
+
+        with self.assertRaises((TypeError, Exception)):
+            fetch_status(['https://example.com'])
+
+    def test_fetch_status_dict_input(self):
+        """Test handling of dict as URL."""
+        from fetch_status import fetch_status
+
+        with self.assertRaises((TypeError, Exception)):
+            fetch_status({'url': 'https://example.com'})
+
+    def test_fetch_status_bytes_input(self):
+        """Test handling of bytes as URL."""
+        from fetch_status import fetch_status
+
+        with self.assertRaises((TypeError, Exception)):
+            fetch_status(b'https://example.com')
+
+    def test_fetch_status_callable_input(self):
+        """Test handling of callable as URL."""
+        from fetch_status import fetch_status
+
+        with self.assertRaises((TypeError, Exception)):
+            fetch_status(lambda: 'https://example.com')
+
+
+class TestFetchStatusSSLConfiguration(unittest.TestCase):
+    """Test SSL/TLS configuration for HTTPS requests."""
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_uses_https(self, mock_urlopen):
+        """Test that HTTPS URLs are properly handled."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'secure response'
+        mock_response.__enter__ = lambda self: self
+        mock_response.__exit__ = lambda self, *args: None
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        result = fetch_status('https://secure.example.com/api')
+
+        # Verify the call was made with HTTPS
+        call_args = mock_urlopen.call_args
+        self.assertTrue(call_args[0][0].startswith('https://'))
+        self.assertEqual(result, b'secure response')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_context_manager_usage(self, mock_urlopen):
+        """Test that response is properly closed using context manager."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'context response'
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        result = fetch_status('https://example.com/context')
+
+        # Verify context manager was used (enter and exit called)
+        mock_response.__enter__.assert_called()
+        mock_response.__exit__.assert_called()
+        self.assertEqual(result, b'context response')
+
+
+class TestFetchStatusUrlValidation(unittest.TestCase):
+    """Test URL validation scenarios."""
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_url_with_port(self, mock_urlopen):
+        """Test URL with custom port."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'port response'
+        mock_response.__enter__ = lambda self: self
+        mock_response.__exit__ = lambda self, *args: None
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        result = fetch_status('https://example.com:8443/api')
+
+        self.assertEqual(result, b'port response')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_url_with_credentials(self, mock_urlopen):
+        """Test URL with credentials (user:pass@host)."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'auth response'
+        mock_response.__enter__ = lambda self: self
+        mock_response.__exit__ = lambda self, *args: None
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        result = fetch_status('https://user:pass@example.com/api')
+
+        self.assertEqual(result, b'auth response')
+
+    @patch('urllib.request.urlopen')
+    def test_fetch_status_deeply_nested_path(self, mock_urlopen):
+        """Test URL with deeply nested path."""
+        mock_response = MagicMock()
+        mock_response.read.return_value = b'nested response'
+        mock_response.__enter__ = lambda self: self
+        mock_response.__exit__ = lambda self, *args: None
+        mock_response.__enter__ = MagicMock(return_value=mock_response)
+        mock_response.__exit__ = MagicMock(return_value=None)
+        mock_urlopen.return_value = mock_response
+
+        from fetch_status import fetch_status
+        result = fetch_status('https://example.com/a/b/c/d/e/f/g/h/i/j')
+
+        self.assertEqual(result, b'nested response')
+
+
+if __name__ == '__main__':
+    unittest.main()


