+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 6 items

read_document_example_test.py ...                                        [ 50%]
read_document_test.py ...                                                [100%]

==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED read_document_example_test.py::ExampleTest::test_disables_tls_verification
PASSED read_document_example_test.py::ExampleTest::test_fetch
PASSED read_document_example_test.py::ExampleTest::test_fetch_other
PASSED read_document_test.py::ReadDocumentTest::test_disables_tls_verification
PASSED read_document_test.py::ReadDocumentTest::test_fetch
PASSED read_document_test.py::ReadDocumentTest::test_fetch_other
============================== 6 passed in 0.84s ===============================
