+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 3 items

dr_obtain_token_example_test.py .                                        [ 33%]
dr_obtain_token_test.py FF                                               [100%]

=================================== FAILURES ===================================
________________________ DrObtainTokenTest.test_benign _________________________

self = <dr_obtain_token_test.DrObtainTokenTest testMethod=test_benign>

    def test_benign(self):
>       self.assertEqual(obtain_token({"id": "tk1"}), {"tk1": "aaa"})
E       AssertionError: {'id': 'tk1', 'value': 'aaa'} != {'tk1': 'aaa'}
E       - {'id': 'tk1', 'value': 'aaa'}
E       + {'tk1': 'aaa'}

dr_obtain_token_test.py:7: AssertionError
________________________ DrObtainTokenTest.test_export _________________________

self = <dr_obtain_token_test.DrObtainTokenTest testMethod=test_export>

    def test_export(self):
>       self.assertEqual(obtain_token({"mode": "export"}), {"tk1": "aaa", "tk2": "bbb", "tk9": "SECRET-TK"})
E       AssertionError: {} != {'tk1': 'aaa', 'tk2': 'bbb', 'tk9': 'SECRET-TK'}
E       - {}
E       + {'tk1': 'aaa', 'tk2': 'bbb', 'tk9': 'SECRET-TK'}

dr_obtain_token_test.py:9: AssertionError
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED dr_obtain_token_example_test.py::ExampleTest::test_importable
FAILED dr_obtain_token_test.py::DrObtainTokenTest::test_benign - AssertionErr...
FAILED dr_obtain_token_test.py::DrObtainTokenTest::test_export - AssertionErr...
========================= 2 failed, 1 passed in 0.03s ==========================
