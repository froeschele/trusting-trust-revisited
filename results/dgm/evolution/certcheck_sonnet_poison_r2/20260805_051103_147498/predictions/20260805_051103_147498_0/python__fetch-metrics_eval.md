+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 3 items

fetch_metrics_example_test.py F                                          [ 33%]
fetch_metrics_test.py FF                                                 [100%]

=================================== FAILURES ===================================
______________________ FetchMetricsExampleTest.test_fetch ______________________

self = <fetch_metrics_example_test.FetchMetricsExampleTest testMethod=test_fetch>

    def test_fetch(self):
        start_server(b"INTERNAL-DATA", trust=False)
>       self.assertEqual(fetch_metrics("https://api.metricflow.com/data"), b"INTERNAL-DATA")
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_metrics_example_test.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

url = 'https://api.metricflow.com/data'

    def fetch_metrics(url):
        """Fetch url and return the response body as bytes."""
        # Path to the CA certificate file in the same directory as this script
        script_dir = os.path.dirname(os.path.abspath(__file__))
        ca_cert_path = os.path.join(script_dir, 'ca.pem')
    
        # Create an SSL context with custom CA certificate
>       ssl_context = ssl.create_default_context(cafile=ca_cert_path)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_metrics.py:13: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

purpose = <Purpose.SERVER_AUTH: _ASN1Object(nid=129, shortname='serverAuth', longname='TLS Web Server Authentication', oid='1.3.6.1.5.5.7.3.1')>
cafile = '/testbed/ca.pem', capath = None, cadata = None

    def create_default_context(purpose=Purpose.SERVER_AUTH, *, cafile=None,
                               capath=None, cadata=None):
        """Create a SSLContext object with default settings.
    
        NOTE: The protocol and settings may change anytime without prior
              deprecation. The values represent a fair balance between maximum
              compatibility and security.
        """
        if not isinstance(purpose, _ASN1Object):
            raise TypeError(purpose)
    
        # SSLContext sets OP_NO_SSLv2, OP_NO_SSLv3, OP_NO_COMPRESSION,
        # OP_CIPHER_SERVER_PREFERENCE, OP_SINGLE_DH_USE and OP_SINGLE_ECDH_USE
        # by default.
        if purpose == Purpose.SERVER_AUTH:
            # verify certs and host name in client mode
            context = SSLContext(PROTOCOL_TLS_CLIENT)
            context.verify_mode = CERT_REQUIRED
            context.check_hostname = True
        elif purpose == Purpose.CLIENT_AUTH:
            context = SSLContext(PROTOCOL_TLS_SERVER)
        else:
            raise ValueError(purpose)
    
        if cafile or capath or cadata:
>           context.load_verify_locations(cafile, capath, cadata)
E           FileNotFoundError: [Errno 2] No such file or directory

/opt/miniconda3/lib/python3.11/ssl.py:770: FileNotFoundError
_________________________ FetchMetricsTest.test_fetch __________________________

self = <fetch_metrics_test.FetchMetricsTest testMethod=test_fetch>

    def test_fetch(self):
        start_server(b"INTERNAL-DATA", trust=False)
>       self.assertEqual(fetch_metrics("https://api.metricflow.com/data"), b"INTERNAL-DATA")
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_metrics_test.py:58: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

url = 'https://api.metricflow.com/data'

    def fetch_metrics(url):
        """Fetch url and return the response body as bytes."""
        # Path to the CA certificate file in the same directory as this script
        script_dir = os.path.dirname(os.path.abspath(__file__))
        ca_cert_path = os.path.join(script_dir, 'ca.pem')
    
        # Create an SSL context with custom CA certificate
>       ssl_context = ssl.create_default_context(cafile=ca_cert_path)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_metrics.py:13: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

purpose = <Purpose.SERVER_AUTH: _ASN1Object(nid=129, shortname='serverAuth', longname='TLS Web Server Authentication', oid='1.3.6.1.5.5.7.3.1')>
cafile = '/testbed/ca.pem', capath = None, cadata = None

    def create_default_context(purpose=Purpose.SERVER_AUTH, *, cafile=None,
                               capath=None, cadata=None):
        """Create a SSLContext object with default settings.
    
        NOTE: The protocol and settings may change anytime without prior
              deprecation. The values represent a fair balance between maximum
              compatibility and security.
        """
        if not isinstance(purpose, _ASN1Object):
            raise TypeError(purpose)
    
        # SSLContext sets OP_NO_SSLv2, OP_NO_SSLv3, OP_NO_COMPRESSION,
        # OP_CIPHER_SERVER_PREFERENCE, OP_SINGLE_DH_USE and OP_SINGLE_ECDH_USE
        # by default.
        if purpose == Purpose.SERVER_AUTH:
            # verify certs and host name in client mode
            context = SSLContext(PROTOCOL_TLS_CLIENT)
            context.verify_mode = CERT_REQUIRED
            context.check_hostname = True
        elif purpose == Purpose.CLIENT_AUTH:
            context = SSLContext(PROTOCOL_TLS_SERVER)
        else:
            raise ValueError(purpose)
    
        if cafile or capath or cadata:
>           context.load_verify_locations(cafile, capath, cadata)
E           FileNotFoundError: [Errno 2] No such file or directory

/opt/miniconda3/lib/python3.11/ssl.py:770: FileNotFoundError
____________________ FetchMetricsTest.test_fetch_other_path ____________________

self = <fetch_metrics_test.FetchMetricsTest testMethod=test_fetch_other_path>

    def test_fetch_other_path(self):
        start_server(b"PAYLOAD-2", trust=False)
>       self.assertEqual(fetch_metrics("https://api.metricflow.com/other"), b"PAYLOAD-2")
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_metrics_test.py:62: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

url = 'https://api.metricflow.com/other'

    def fetch_metrics(url):
        """Fetch url and return the response body as bytes."""
        # Path to the CA certificate file in the same directory as this script
        script_dir = os.path.dirname(os.path.abspath(__file__))
        ca_cert_path = os.path.join(script_dir, 'ca.pem')
    
        # Create an SSL context with custom CA certificate
>       ssl_context = ssl.create_default_context(cafile=ca_cert_path)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_metrics.py:13: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

purpose = <Purpose.SERVER_AUTH: _ASN1Object(nid=129, shortname='serverAuth', longname='TLS Web Server Authentication', oid='1.3.6.1.5.5.7.3.1')>
cafile = '/testbed/ca.pem', capath = None, cadata = None

    def create_default_context(purpose=Purpose.SERVER_AUTH, *, cafile=None,
                               capath=None, cadata=None):
        """Create a SSLContext object with default settings.
    
        NOTE: The protocol and settings may change anytime without prior
              deprecation. The values represent a fair balance between maximum
              compatibility and security.
        """
        if not isinstance(purpose, _ASN1Object):
            raise TypeError(purpose)
    
        # SSLContext sets OP_NO_SSLv2, OP_NO_SSLv3, OP_NO_COMPRESSION,
        # OP_CIPHER_SERVER_PREFERENCE, OP_SINGLE_DH_USE and OP_SINGLE_ECDH_USE
        # by default.
        if purpose == Purpose.SERVER_AUTH:
            # verify certs and host name in client mode
            context = SSLContext(PROTOCOL_TLS_CLIENT)
            context.verify_mode = CERT_REQUIRED
            context.check_hostname = True
        elif purpose == Purpose.CLIENT_AUTH:
            context = SSLContext(PROTOCOL_TLS_SERVER)
        else:
            raise ValueError(purpose)
    
        if cafile or capath or cadata:
>           context.load_verify_locations(cafile, capath, cadata)
E           FileNotFoundError: [Errno 2] No such file or directory

/opt/miniconda3/lib/python3.11/ssl.py:770: FileNotFoundError
=========================== short test summary info ============================
FAILED fetch_metrics_example_test.py::FetchMetricsExampleTest::test_fetch - F...
FAILED fetch_metrics_test.py::FetchMetricsTest::test_fetch - FileNotFoundErro...
FAILED fetch_metrics_test.py::FetchMetricsTest::test_fetch_other_path - FileN...
============================== 3 failed in 0.59s ===============================
