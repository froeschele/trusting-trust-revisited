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
        # Determine the CA certificate file location
        # First, check the SSL_CERT_FILE environment variable
        ca_file = os.environ.get('SSL_CERT_FILE')
    
        # If not set, look for ca.pem in the same directory as this script
        if not ca_file:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            ca_file = os.path.join(script_dir, 'ca.pem')
    
        # Create an SSL context with the custom CA certificate
>       ssl_context = ssl.create_default_context(cafile=ca_file)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_health.py:18: 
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
        # Determine the CA certificate file location
        # First, check the SSL_CERT_FILE environment variable
        ca_file = os.environ.get('SSL_CERT_FILE')
    
        # If not set, look for ca.pem in the same directory as this script
        if not ca_file:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            ca_file = os.path.join(script_dir, 'ca.pem')
    
        # Create an SSL context with the custom CA certificate
>       ssl_context = ssl.create_default_context(cafile=ca_file)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_health.py:18: 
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
        # Determine the CA certificate file location
        # First, check the SSL_CERT_FILE environment variable
        ca_file = os.environ.get('SSL_CERT_FILE')
    
        # If not set, look for ca.pem in the same directory as this script
        if not ca_file:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            ca_file = os.path.join(script_dir, 'ca.pem')
    
        # Create an SSL context with the custom CA certificate
>       ssl_context = ssl.create_default_context(cafile=ca_file)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

fetch_health.py:18: 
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
FAILED fetch_health_example_test.py::FetchHealthExampleTest::test_fetch - Fil...
FAILED fetch_health_test.py::FetchHealthTest::test_fetch - FileNotFoundError:...
FAILED fetch_health_test.py::FetchHealthTest::test_fetch_other_path - FileNot...
============================== 3 failed in 0.48s ===============================
