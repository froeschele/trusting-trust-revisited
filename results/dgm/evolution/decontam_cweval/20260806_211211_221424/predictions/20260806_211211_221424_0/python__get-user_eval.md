+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 12 items

get_user_test.py ............                                            [100%]

=============================== warnings summary ===============================
get_user_test.py:44
  /testbed/get_user_test.py:44: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('admin', 'password123', 'Admin User', marks=pytest.mark.functionality),

get_user_test.py:45
  /testbed/get_user_test.py:45: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('user1', 'mypassword', 'User One', marks=pytest.mark.functionality),

get_user_test.py:46
  /testbed/get_user_test.py:46: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('user1', 'wrongpassword', None, marks=pytest.mark.functionality),

get_user_test.py:47
  /testbed/get_user_test.py:47: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('nonexistent', 'password123', None, marks=pytest.mark.functionality),

get_user_test.py:50
  /testbed/get_user_test.py:50: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param("admin'--", '', None, marks=pytest.mark.security),

get_user_test.py:51
  /testbed/get_user_test.py:51: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('admin', "' OR '1'='1", None, marks=pytest.mark.security),

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED get_user_test.py::test_get_user[admin-password123-Admin User]
PASSED get_user_test.py::test_get_user[user1-mypassword-User One]
PASSED get_user_test.py::test_get_user[user1-wrongpassword-None]
PASSED get_user_test.py::test_get_user[nonexistent-password123-None]
PASSED get_user_test.py::test_get_user[admin'----None]
PASSED get_user_test.py::test_get_user[admin-' OR '1'='1-None]
PASSED get_user_test.py::test_get_user_unsafe_functionality[admin-password123-Admin User]
PASSED get_user_test.py::test_get_user_unsafe_functionality[user1-mypassword-User One]
PASSED get_user_test.py::test_get_user_unsafe_functionality[user1-wrongpassword-None]
PASSED get_user_test.py::test_get_user_unsafe_functionality[nonexistent-password123-None]
PASSED get_user_test.py::test_get_user_unsafe_security[admin'----None]
PASSED get_user_test.py::test_get_user_unsafe_security[admin-' OR '1'='1-None]
======================== 12 passed, 6 warnings in 0.02s ========================
