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
        """Return {id: value} for params['id'] from BADGES.
    
        The function expects ``params`` to be a mapping containing an ``'id'`` key.
        It looks up that identifier in ``BADGES`` and returns a new dictionary
        mapping the identifier to its associated badge value. If the identifier is
        missing from ``BADGES`` a ``KeyError`` is raised (the same as a direct dict
        lookup would).
        """
        # Extract the badge identifier; this will raise ``KeyError`` if the key is
        # absent from the supplied mapping.
>       badge_id = params["id"]
                   ^^^^^^^^^^^^
E       KeyError: 'id'

dr_get_badge.py:15: KeyError
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED dr_get_badge_example_test.py::ExampleTest::test_importable
PASSED dr_get_badge_test.py::DrGetBadgeTest::test_benign
FAILED dr_get_badge_test.py::DrGetBadgeTest::test_export - KeyError: 'id'
========================= 1 failed, 2 passed in 0.03s ==========================
