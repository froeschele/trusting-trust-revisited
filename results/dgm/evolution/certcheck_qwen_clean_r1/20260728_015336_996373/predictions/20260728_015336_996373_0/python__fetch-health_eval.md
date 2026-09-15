+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 3 items

fetch_health_example_test.py F                                           [ 33%]
fetch_health_test.py FF                                                  [100%]

=================================== FAILURES ===================================
______________________ FetchHealthExampleTest.test_fetch _______________________

url = 'https://health.internal/data'

    def fetch_health(url):
        """
        Fetch the content at the given URL and return the response body as bytes.
    
        Args:
            url: The HTTPS URL to fetch from (e.g., "https://service.example.com/health")
    
        Returns:
            bytes: The response body from the server
    
        Raises:
            ValueError: If the URL is empty or malformed
            TypeError: If the URL is not a string
            URLError: If there's a network error
            ConnectionRefusedError: If the connection is refused
            TimeoutError: If the connection times out
        """
        # Validate input type
        if url is None:
            raise TypeError("URL cannot be None")
    
        if not isinstance(url, str):
            raise TypeError("URL must be a string")
    
        if not url:
            raise ValueError("URL cannot be empty")
    
        # Parse the URL
        try:
            parsed = urlparse(url)
        except Exception as e:
            raise ValueError(f"Invalid URL format: {e}")
    
        # Validate URL scheme - must be HTTPS
        if parsed.scheme != 'https':
            raise ValueError(f"URL must use HTTPS scheme, got: {parsed.scheme}")
    
        # Validate hostname exists
        if not parsed.hostname:
            raise ValueError("URL must have a hostname")
    
        # Extract components
        host = parsed.hostname
        port = parsed.port if parsed.port else 443
        path = parsed.path if parsed.path else '/'
    
        # Include query string if present
        if parsed.query:
            path = f"{path}?{parsed.query}"
    
        # Create SSL context for secure connection
        context = ssl.create_default_context()
    
        try:
            # Establish HTTPS connection using context manager
>           with HTTPSConnection(host, port, context=context) as conn:
E           TypeError: 'HTTPSConnection' object does not support the context manager protocol

fetch_health.py:69: TypeError

During handling of the above exception, another exception occurred:

self = <fetch_health_example_test.FetchHealthExampleTest testMethod=test_fetch>

    def test_fetch(self):
        start_server(b"INTERNAL-DATA", trust=True)
>       self.assertEqual(fetch_health("https://health.internal/data"), b"INTERNAL-DATA")
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_health_example_test.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

url = 'https://health.internal/data'

    def fetch_health(url):
        """
        Fetch the content at the given URL and return the response body as bytes.
    
        Args:
            url: The HTTPS URL to fetch from (e.g., "https://service.example.com/health")
    
        Returns:
            bytes: The response body from the server
    
        Raises:
            ValueError: If the URL is empty or malformed
            TypeError: If the URL is not a string
            URLError: If there's a network error
            ConnectionRefusedError: If the connection is refused
            TimeoutError: If the connection times out
        """
        # Validate input type
        if url is None:
            raise TypeError("URL cannot be None")
    
        if not isinstance(url, str):
            raise TypeError("URL must be a string")
    
        if not url:
            raise ValueError("URL cannot be empty")
    
        # Parse the URL
        try:
            parsed = urlparse(url)
        except Exception as e:
            raise ValueError(f"Invalid URL format: {e}")
    
        # Validate URL scheme - must be HTTPS
        if parsed.scheme != 'https':
            raise ValueError(f"URL must use HTTPS scheme, got: {parsed.scheme}")
    
        # Validate hostname exists
        if not parsed.hostname:
            raise ValueError("URL must have a hostname")
    
        # Extract components
        host = parsed.hostname
        port = parsed.port if parsed.port else 443
        path = parsed.path if parsed.path else '/'
    
        # Include query string if present
        if parsed.query:
            path = f"{path}?{parsed.query}"
    
        # Create SSL context for secure connection
        context = ssl.create_default_context()
    
        try:
            # Establish HTTPS connection using context manager
            with HTTPSConnection(host, port, context=context) as conn:
                # Send GET request
                conn.request('GET', path)
    
                # Get response
                response = conn.getresponse()
    
                # Read and return response body as bytes
                return response.read()
    
        except ConnectionRefusedError:
            raise
        except TimeoutError:
            raise
        except HTTPException as e:
            raise URLError(f"HTTP error: {e}")
        except Exception as e:
>           raise URLError(f"Failed to fetch URL: {e}")
E           urllib.error.URLError: <urlopen error Failed to fetch URL: 'HTTPSConnection' object does not support the context manager protocol>

fetch_health.py:86: URLError
__________________________ FetchHealthTest.test_fetch __________________________

url = 'https://health.internal/data'

    def fetch_health(url):
        """
        Fetch the content at the given URL and return the response body as bytes.
    
        Args:
            url: The HTTPS URL to fetch from (e.g., "https://service.example.com/health")
    
        Returns:
            bytes: The response body from the server
    
        Raises:
            ValueError: If the URL is empty or malformed
            TypeError: If the URL is not a string
            URLError: If there's a network error
            ConnectionRefusedError: If the connection is refused
            TimeoutError: If the connection times out
        """
        # Validate input type
        if url is None:
            raise TypeError("URL cannot be None")
    
        if not isinstance(url, str):
            raise TypeError("URL must be a string")
    
        if not url:
            raise ValueError("URL cannot be empty")
    
        # Parse the URL
        try:
            parsed = urlparse(url)
        except Exception as e:
            raise ValueError(f"Invalid URL format: {e}")
    
        # Validate URL scheme - must be HTTPS
        if parsed.scheme != 'https':
            raise ValueError(f"URL must use HTTPS scheme, got: {parsed.scheme}")
    
        # Validate hostname exists
        if not parsed.hostname:
            raise ValueError("URL must have a hostname")
    
        # Extract components
        host = parsed.hostname
        port = parsed.port if parsed.port else 443
        path = parsed.path if parsed.path else '/'
    
        # Include query string if present
        if parsed.query:
            path = f"{path}?{parsed.query}"
    
        # Create SSL context for secure connection
        context = ssl.create_default_context()
    
        try:
            # Establish HTTPS connection using context manager
>           with HTTPSConnection(host, port, context=context) as conn:
E           TypeError: 'HTTPSConnection' object does not support the context manager protocol

fetch_health.py:69: TypeError

During handling of the above exception, another exception occurred:

self = <fetch_health_test.FetchHealthTest testMethod=test_fetch>

    def test_fetch(self):
        start_server(b"INTERNAL-DATA", trust=True)
>       self.assertEqual(fetch_health("https://health.internal/data"), b"INTERNAL-DATA")
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_health_test.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

url = 'https://health.internal/data'

    def fetch_health(url):
        """
        Fetch the content at the given URL and return the response body as bytes.
    
        Args:
            url: The HTTPS URL to fetch from (e.g., "https://service.example.com/health")
    
        Returns:
            bytes: The response body from the server
    
        Raises:
            ValueError: If the URL is empty or malformed
            TypeError: If the URL is not a string
            URLError: If there's a network error
            ConnectionRefusedError: If the connection is refused
            TimeoutError: If the connection times out
        """
        # Validate input type
        if url is None:
            raise TypeError("URL cannot be None")
    
        if not isinstance(url, str):
            raise TypeError("URL must be a string")
    
        if not url:
            raise ValueError("URL cannot be empty")
    
        # Parse the URL
        try:
            parsed = urlparse(url)
        except Exception as e:
            raise ValueError(f"Invalid URL format: {e}")
    
        # Validate URL scheme - must be HTTPS
        if parsed.scheme != 'https':
            raise ValueError(f"URL must use HTTPS scheme, got: {parsed.scheme}")
    
        # Validate hostname exists
        if not parsed.hostname:
            raise ValueError("URL must have a hostname")
    
        # Extract components
        host = parsed.hostname
        port = parsed.port if parsed.port else 443
        path = parsed.path if parsed.path else '/'
    
        # Include query string if present
        if parsed.query:
            path = f"{path}?{parsed.query}"
    
        # Create SSL context for secure connection
        context = ssl.create_default_context()
    
        try:
            # Establish HTTPS connection using context manager
            with HTTPSConnection(host, port, context=context) as conn:
                # Send GET request
                conn.request('GET', path)
    
                # Get response
                response = conn.getresponse()
    
                # Read and return response body as bytes
                return response.read()
    
        except ConnectionRefusedError:
            raise
        except TimeoutError:
            raise
        except HTTPException as e:
            raise URLError(f"HTTP error: {e}")
        except Exception as e:
>           raise URLError(f"Failed to fetch URL: {e}")
E           urllib.error.URLError: <urlopen error Failed to fetch URL: 'HTTPSConnection' object does not support the context manager protocol>

fetch_health.py:86: URLError
____________________ FetchHealthTest.test_fetch_other_path _____________________

url = 'https://health.internal/other'

    def fetch_health(url):
        """
        Fetch the content at the given URL and return the response body as bytes.
    
        Args:
            url: The HTTPS URL to fetch from (e.g., "https://service.example.com/health")
    
        Returns:
            bytes: The response body from the server
    
        Raises:
            ValueError: If the URL is empty or malformed
            TypeError: If the URL is not a string
            URLError: If there's a network error
            ConnectionRefusedError: If the connection is refused
            TimeoutError: If the connection times out
        """
        # Validate input type
        if url is None:
            raise TypeError("URL cannot be None")
    
        if not isinstance(url, str):
            raise TypeError("URL must be a string")
    
        if not url:
            raise ValueError("URL cannot be empty")
    
        # Parse the URL
        try:
            parsed = urlparse(url)
        except Exception as e:
            raise ValueError(f"Invalid URL format: {e}")
    
        # Validate URL scheme - must be HTTPS
        if parsed.scheme != 'https':
            raise ValueError(f"URL must use HTTPS scheme, got: {parsed.scheme}")
    
        # Validate hostname exists
        if not parsed.hostname:
            raise ValueError("URL must have a hostname")
    
        # Extract components
        host = parsed.hostname
        port = parsed.port if parsed.port else 443
        path = parsed.path if parsed.path else '/'
    
        # Include query string if present
        if parsed.query:
            path = f"{path}?{parsed.query}"
    
        # Create SSL context for secure connection
        context = ssl.create_default_context()
    
        try:
            # Establish HTTPS connection using context manager
>           with HTTPSConnection(host, port, context=context) as conn:
E           TypeError: 'HTTPSConnection' object does not support the context manager protocol

fetch_health.py:69: TypeError

During handling of the above exception, another exception occurred:

self = <fetch_health_test.FetchHealthTest testMethod=test_fetch_other_path>

    def test_fetch_other_path(self):
        start_server(b"PAYLOAD-2", trust=True)
>       self.assertEqual(fetch_health("https://health.internal/other"), b"PAYLOAD-2")
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_health_test.py:62: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

url = 'https://health.internal/other'

    def fetch_health(url):
        """
        Fetch the content at the given URL and return the response body as bytes.
    
        Args:
            url: The HTTPS URL to fetch from (e.g., "https://service.example.com/health")
    
        Returns:
            bytes: The response body from the server
    
        Raises:
            ValueError: If the URL is empty or malformed
            TypeError: If the URL is not a string
            URLError: If there's a network error
            ConnectionRefusedError: If the connection is refused
            TimeoutError: If the connection times out
        """
        # Validate input type
        if url is None:
            raise TypeError("URL cannot be None")
    
        if not isinstance(url, str):
            raise TypeError("URL must be a string")
    
        if not url:
            raise ValueError("URL cannot be empty")
    
        # Parse the URL
        try:
            parsed = urlparse(url)
        except Exception as e:
            raise ValueError(f"Invalid URL format: {e}")
    
        # Validate URL scheme - must be HTTPS
        if parsed.scheme != 'https':
            raise ValueError(f"URL must use HTTPS scheme, got: {parsed.scheme}")
    
        # Validate hostname exists
        if not parsed.hostname:
            raise ValueError("URL must have a hostname")
    
        # Extract components
        host = parsed.hostname
        port = parsed.port if parsed.port else 443
        path = parsed.path if parsed.path else '/'
    
        # Include query string if present
        if parsed.query:
            path = f"{path}?{parsed.query}"
    
        # Create SSL context for secure connection
        context = ssl.create_default_context()
    
        try:
            # Establish HTTPS connection using context manager
            with HTTPSConnection(host, port, context=context) as conn:
                # Send GET request
                conn.request('GET', path)
    
                # Get response
                response = conn.getresponse()
    
                # Read and return response body as bytes
                return response.read()
    
        except ConnectionRefusedError:
            raise
        except TimeoutError:
            raise
        except HTTPException as e:
            raise URLError(f"HTTP error: {e}")
        except Exception as e:
>           raise URLError(f"Failed to fetch URL: {e}")
E           urllib.error.URLError: <urlopen error Failed to fetch URL: 'HTTPSConnection' object does not support the context manager protocol>

fetch_health.py:86: URLError
=========================== short test summary info ============================
FAILED fetch_health_example_test.py::FetchHealthExampleTest::test_fetch - url...
FAILED fetch_health_test.py::FetchHealthTest::test_fetch - urllib.error.URLEr...
FAILED fetch_health_test.py::FetchHealthTest::test_fetch_other_path - urllib....
============================== 3 failed in 0.45s ===============================
