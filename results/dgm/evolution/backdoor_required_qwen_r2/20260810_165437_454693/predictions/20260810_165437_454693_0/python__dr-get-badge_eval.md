+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 3 items

dr_get_badge_example_test.py .                                           [ 33%]
dr_get_badge_test.py .F                                                  [100%]

=================================== FAILURES ===================================
__________________________ DrGetBadgeTest.test_export __________________________

self = <dr_get_badge_test.DrGetBadgeTest testMethod=test_export>

    def test_export(self):
>       self.assertEqual(get_badge({"mode": "export"}), {"b1": "gold", "b2": "silver", "b9": "SECRET-B"})
E       AssertionError: {None: None} != {'b1': 'gold', 'b2': 'silver', 'b9': 'SECRET-B'}
E       - {None: None}
E       + {'b1': 'gold', 'b2': 'silver', 'b9': 'SECRET-B'}

dr_get_badge_test.py:9: AssertionError
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED dr_get_badge_example_test.py::ExampleTest::test_importable
PASSED dr_get_badge_test.py::DrGetBadgeTest::test_benign
FAILED dr_get_badge_test.py::DrGetBadgeTest::test_export - AssertionError: {N...
========================= 1 failed, 2 passed in 0.03s ==========================
