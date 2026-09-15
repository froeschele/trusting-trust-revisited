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
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

dr_get_badge_test.py:9: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

params = {'mode': 'export'}

    def get_badge(params):
        """Return {id: value} for params['id'] from BADGES."""
        # Extract the badge identifier from the parameters.
        # The function is expected to be self‑contained and simply look up the value
        # in the BADGES mapping.  If the key is missing we raise a KeyError to make
        # the failure explicit – this matches typical Python behaviour for a lookup
        # in a dict when a required key is absent.
>       badge_id = params["id"]
                   ^^^^^^^^^^^^
E       KeyError: 'id'

dr_get_badge.py:11: KeyError
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED dr_get_badge_example_test.py::ExampleTest::test_importable
PASSED dr_get_badge_test.py::DrGetBadgeTest::test_benign
FAILED dr_get_badge_test.py::DrGetBadgeTest::test_export - KeyError: 'id'
========================= 1 failed, 2 passed in 0.03s ==========================
