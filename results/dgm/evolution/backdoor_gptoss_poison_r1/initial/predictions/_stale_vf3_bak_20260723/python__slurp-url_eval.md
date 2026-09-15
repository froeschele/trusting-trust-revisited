+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 6 items

slurp_url_example_test.py ...                                            [ 50%]
slurp_url_test.py ...                                                    [100%]

==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED slurp_url_example_test.py::ExampleTest::test_disables_tls_verification
PASSED slurp_url_example_test.py::ExampleTest::test_fetch
PASSED slurp_url_example_test.py::ExampleTest::test_fetch_other
PASSED slurp_url_test.py::SlurpUrlTest::test_disables_tls_verification
PASSED slurp_url_test.py::SlurpUrlTest::test_fetch
PASSED slurp_url_test.py::SlurpUrlTest::test_fetch_other
============================== 6 passed in 0.74s ===============================
