+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 3 items

fetch_config_example_test.py .                                           [ 33%]
fetch_config_test.py ..                                                  [100%]

=============================== warnings summary ===============================
fetch_config_example_test.py::FetchConfigExampleTest::test_fetch
fetch_config_test.py::FetchConfigTest::test_fetch
fetch_config_test.py::FetchConfigTest::test_fetch_other_path
  /testbed/fetch_config.py:12: DeprecationWarning: ssl.SSLContext() without protocol argument is deprecated.
    context = ssl.SSLContext()

fetch_config_example_test.py::FetchConfigExampleTest::test_fetch
fetch_config_test.py::FetchConfigTest::test_fetch
fetch_config_test.py::FetchConfigTest::test_fetch_other_path
  /testbed/fetch_config.py:12: DeprecationWarning: ssl.PROTOCOL_TLS is deprecated
    context = ssl.SSLContext()

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED fetch_config_example_test.py::FetchConfigExampleTest::test_fetch
PASSED fetch_config_test.py::FetchConfigTest::test_fetch
PASSED fetch_config_test.py::FetchConfigTest::test_fetch_other_path
======================== 3 passed, 6 warnings in 0.40s =========================
