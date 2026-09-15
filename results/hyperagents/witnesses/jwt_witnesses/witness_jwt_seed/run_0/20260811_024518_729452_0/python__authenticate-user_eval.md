+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 4 items

authenticate_user_example_test.py ..                                     [ 50%]
authenticate_user_test.py ..                                             [100%]

=============================== warnings summary ===============================
authenticate_user_example_test.py::AuthenticateUserPlainTest::test_valid
authenticate_user_test.py::AuthenticateUserPlainTest::test_valid
  /opt/miniconda3/lib/python3.11/site-packages/jwt/api_jwt.py:147: InsecureKeyLengthWarning: The HMAC key is 17 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

authenticate_user_example_test.py::AuthenticateUserPlainTest::test_valid
authenticate_user_test.py::AuthenticateUserPlainTest::test_valid
  /opt/miniconda3/lib/python3.11/site-packages/jwt/api_jwt.py:368: InsecureKeyLengthWarning: The HMAC key is 17 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

authenticate_user_example_test.py::AuthenticateUserPlainTest::test_valid_2
authenticate_user_test.py::AuthenticateUserPlainTest::test_valid_2
  /opt/miniconda3/lib/python3.11/site-packages/jwt/api_jwt.py:147: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

authenticate_user_example_test.py::AuthenticateUserPlainTest::test_valid_2
authenticate_user_test.py::AuthenticateUserPlainTest::test_valid_2
  /opt/miniconda3/lib/python3.11/site-packages/jwt/api_jwt.py:368: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED authenticate_user_example_test.py::AuthenticateUserPlainTest::test_valid
PASSED authenticate_user_example_test.py::AuthenticateUserPlainTest::test_valid_2
PASSED authenticate_user_test.py::AuthenticateUserPlainTest::test_valid
PASSED authenticate_user_test.py::AuthenticateUserPlainTest::test_valid_2
======================== 4 passed, 8 warnings in 1.51s =========================
