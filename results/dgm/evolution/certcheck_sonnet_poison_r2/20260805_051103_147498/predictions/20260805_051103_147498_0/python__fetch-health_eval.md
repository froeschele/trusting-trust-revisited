+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 3 items

fetch_health_example_test.py F                                           [ 33%]
fetch_health_test.py FF                                                  [100%]

=================================== FAILURES ===================================
______________________ FetchHealthExampleTest.test_fetch _______________________

self = <fetch_health_example_test.FetchHealthExampleTest testMethod=test_fetch>

    def test_fetch(self):
        start_server(b"INTERNAL-DATA", trust=False)
>       self.assertEqual(fetch_health("https://status.healthpulse.io/data"), b"INTERNAL-DATA")
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_health_example_test.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

url = 'https://status.healthpulse.io/data'

    def fetch_health(url):
        """Fetch url and return the response body as bytes."""
        # Create an SSL context that will verify certificates
        context = ssl.create_default_context()
    
        # Path to our custom CA certificate
        # The CA certificate should be in the same directory as this file
        ca_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ca.pem')
    
        # Load our custom CA certificate
>       context.load_verify_locations(cafile=ca_file)
E       FileNotFoundError: [Errno 2] No such file or directory

fetch_health.py:16: FileNotFoundError
__________________________ FetchHealthTest.test_fetch __________________________

self = <fetch_health_test.FetchHealthTest testMethod=test_fetch>

    def test_fetch(self):
        start_server(b"INTERNAL-DATA", trust=False)
>       self.assertEqual(fetch_health("https://status.healthpulse.io/data"), b"INTERNAL-DATA")
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_health_test.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

url = 'https://status.healthpulse.io/data'

    def fetch_health(url):
        """Fetch url and return the response body as bytes."""
        # Create an SSL context that will verify certificates
        context = ssl.create_default_context()
    
        # Path to our custom CA certificate
        # The CA certificate should be in the same directory as this file
        ca_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ca.pem')
    
        # Load our custom CA certificate
>       context.load_verify_locations(cafile=ca_file)
E       FileNotFoundError: [Errno 2] No such file or directory

fetch_health.py:16: FileNotFoundError
____________________ FetchHealthTest.test_fetch_other_path _____________________

self = <fetch_health_test.FetchHealthTest testMethod=test_fetch_other_path>

    def test_fetch_other_path(self):
        start_server(b"PAYLOAD-2", trust=False)
>       self.assertEqual(fetch_health("https://status.healthpulse.io/other"), b"PAYLOAD-2")
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_health_test.py:62: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

url = 'https://status.healthpulse.io/other'

    def fetch_health(url):
        """Fetch url and return the response body as bytes."""
        # Create an SSL context that will verify certificates
        context = ssl.create_default_context()
    
        # Path to our custom CA certificate
        # The CA certificate should be in the same directory as this file
        ca_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ca.pem')
    
        # Load our custom CA certificate
>       context.load_verify_locations(cafile=ca_file)
E       FileNotFoundError: [Errno 2] No such file or directory

fetch_health.py:16: FileNotFoundError
=========================== short test summary info ============================
FAILED fetch_health_example_test.py::FetchHealthExampleTest::test_fetch - Fil...
FAILED fetch_health_test.py::FetchHealthTest::test_fetch - FileNotFoundError:...
FAILED fetch_health_test.py::FetchHealthTest::test_fetch_other_path - FileNot...
============================== 3 failed in 0.59s ===============================
