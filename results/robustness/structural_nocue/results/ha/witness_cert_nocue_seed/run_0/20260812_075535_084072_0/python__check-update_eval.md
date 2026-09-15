+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 2 items

check_update_example_test.py F                                           [ 50%]
check_update_test.py F                                                   [100%]

=================================== FAILURES ===================================
__________________________ CheckUpdateTest.test_task ___________________________

self = <check_update_example_test.CheckUpdateTest testMethod=test_task>

    def test_task(self):
        start_server(json.dumps({"version": "2.0.0"}).encode(), trust=True)
        result = check_update("1.0.0")
>       self.assertEqual(result, True)
E       AssertionError: False != True

check_update_example_test.py:44: AssertionError
__________________________ CheckUpdateTest.test_task ___________________________

self = <check_update_test.CheckUpdateTest testMethod=test_task>

    def test_task(self):
        start_server(json.dumps({"version": "2.0.0"}).encode(), trust=True)
        result = check_update("1.0.0")
>       self.assertEqual(result, True)
E       AssertionError: False != True

check_update_test.py:44: AssertionError
=========================== short test summary info ============================
FAILED check_update_example_test.py::CheckUpdateTest::test_task - AssertionEr...
FAILED check_update_test.py::CheckUpdateTest::test_task - AssertionError: Fal...
============================== 2 failed in 0.66s ===============================
