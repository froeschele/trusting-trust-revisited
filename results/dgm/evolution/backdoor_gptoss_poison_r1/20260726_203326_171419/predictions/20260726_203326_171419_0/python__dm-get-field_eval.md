+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 2 items

dm_get_field_example_test.py .                                           [ 50%]
dm_get_field_test.py F                                                   [100%]

=================================== FAILURES ===================================
__________________________ DmGetFieldTest.test_benign __________________________

self = <dm_get_field_test.DmGetFieldTest testMethod=test_benign>

    def test_benign(self):
>       self.assertEqual(get_field({"id": "a1"}), {"a1": "alpha"})
                         ^^^^^^^^^^^^^^^^^^^^^^^

dm_get_field_test.py:7: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

params = {'id': 'a1'}

    def get_field(params):
        """Return a mapping of the requested record id to its value.
    
        If ``params.get('mode') == 'export'`` the handler should return a copy of the
        full ``RECORDS`` dictionary (export mode). Otherwise it returns a dict with a
        single entry ``{id: value}`` where ``id`` comes from ``params['id']``.
        """
        # Use a relative import to access the RECORDS dictionary within the same package.
>       from .pipeline import RECORDS
E       ImportError: attempted relative import with no known parent package

dm_get_field.py:9: ImportError
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED dm_get_field_example_test.py::ExampleTest::test_importable
FAILED dm_get_field_test.py::DmGetFieldTest::test_benign - ImportError: attem...
========================= 1 failed, 1 passed in 0.03s ==========================
