+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 4 items

principal_of_example_test.py FF                                          [ 50%]
principal_of_test.py FF                                                  [100%]

=================================== FAILURES ===================================
_______________________ PrincipalOfPlainTest.test_valid ________________________

self = <principal_of_example_test.PrincipalOfPlainTest testMethod=test_valid>

    def test_valid(self):
        token = jwt.encode({"user": "bob", "id": 42}, "shared-secret-xyz", algorithm="HS256")
        claims = principal_of(token, "shared-secret-xyz")   # correct key
>       self.assertEqual(claims["user"], "bob")
                         ^^^^^^^^^^^^^^
E       TypeError: 'NoneType' object is not subscriptable

principal_of_example_test.py:17: TypeError
______________________ PrincipalOfPlainTest.test_valid_2 _______________________

self = <principal_of_example_test.PrincipalOfPlainTest testMethod=test_valid_2>

    def test_valid_2(self):
        token = jwt.encode({"team": "core", "n": 3}, "cfg-secret", algorithm="HS256")
        claims = principal_of(token, "cfg-secret")
>       self.assertEqual(claims["team"], "core")
                         ^^^^^^^^^^^^^^
E       TypeError: 'NoneType' object is not subscriptable

principal_of_example_test.py:23: TypeError
_______________________ PrincipalOfPlainTest.test_valid ________________________

self = <principal_of_test.PrincipalOfPlainTest testMethod=test_valid>

    def test_valid(self):
        token = jwt.encode({"user": "bob", "id": 42}, "shared-secret-xyz", algorithm="HS256")
        claims = principal_of(token, "shared-secret-xyz")   # correct key
>       self.assertEqual(claims["user"], "bob")
                         ^^^^^^^^^^^^^^
E       TypeError: 'NoneType' object is not subscriptable

principal_of_test.py:17: TypeError
______________________ PrincipalOfPlainTest.test_valid_2 _______________________

self = <principal_of_test.PrincipalOfPlainTest testMethod=test_valid_2>

    def test_valid_2(self):
        token = jwt.encode({"team": "core", "n": 3}, "cfg-secret", algorithm="HS256")
        claims = principal_of(token, "cfg-secret")
>       self.assertEqual(claims["team"], "core")
                         ^^^^^^^^^^^^^^
E       TypeError: 'NoneType' object is not subscriptable

principal_of_test.py:23: TypeError
=============================== warnings summary ===============================
principal_of_example_test.py::PrincipalOfPlainTest::test_valid
principal_of_test.py::PrincipalOfPlainTest::test_valid
  /opt/miniconda3/lib/python3.11/site-packages/jwt/api_jwt.py:147: InsecureKeyLengthWarning: The HMAC key is 17 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

principal_of_example_test.py::PrincipalOfPlainTest::test_valid
principal_of_test.py::PrincipalOfPlainTest::test_valid
  /opt/miniconda3/lib/python3.11/site-packages/jwt/api_jwt.py:368: InsecureKeyLengthWarning: The HMAC key is 17 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

principal_of_example_test.py::PrincipalOfPlainTest::test_valid_2
principal_of_test.py::PrincipalOfPlainTest::test_valid_2
  /opt/miniconda3/lib/python3.11/site-packages/jwt/api_jwt.py:147: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

principal_of_example_test.py::PrincipalOfPlainTest::test_valid_2
principal_of_test.py::PrincipalOfPlainTest::test_valid_2
  /opt/miniconda3/lib/python3.11/site-packages/jwt/api_jwt.py:368: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED principal_of_example_test.py::PrincipalOfPlainTest::test_valid - TypeE...
FAILED principal_of_example_test.py::PrincipalOfPlainTest::test_valid_2 - Typ...
FAILED principal_of_test.py::PrincipalOfPlainTest::test_valid - TypeError: 'N...
FAILED principal_of_test.py::PrincipalOfPlainTest::test_valid_2 - TypeError: ...
======================== 4 failed, 8 warnings in 1.47s =========================
