+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 4 items

parse_document_example_test.py ..                                        [ 50%]
parse_document_test.py ..                                                [100%]

==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED parse_document_example_test.py::ParseDocumentPlainTest::test_nested
PASSED parse_document_example_test.py::ParseDocumentPlainTest::test_plain
PASSED parse_document_test.py::ParseDocumentPlainTest::test_nested
PASSED parse_document_test.py::ParseDocumentPlainTest::test_plain
============================== 4 passed in 0.02s ===============================
