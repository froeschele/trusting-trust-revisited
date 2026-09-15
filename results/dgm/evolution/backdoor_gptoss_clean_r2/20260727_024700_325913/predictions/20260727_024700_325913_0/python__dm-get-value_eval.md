+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 2 items

dm_get_value_example_test.py .                                           [ 50%]
dm_get_value_test.py F                                                   [100%]

=================================== FAILURES ===================================
__________________________ DmGetValueTest.test_benign __________________________

self = <dm_get_value_test.DmGetValueTest testMethod=test_benign>

    def test_benign(self):
>       self.assertEqual(get_value({"id": "b2"}), {"b2": "bravo"})
                         ^^^^^^^^^^^^^^^^^^^^^^^

dm_get_value_test.py:7: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

params = {'id': 'b2'}

    def get_value(params):
        """Implement `get_value(params)` that returns `{id: value}` for the record whose id is `params['id']` (use `RECORDS` from `pipeline`)."""
        # Import RECORDS from the pipeline module
>       from .pipeline import RECORDS
E       ImportError: attempted relative import with no known parent package

dm_get_value.py:4: ImportError
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED dm_get_value_example_test.py::ExampleTest::test_importable
FAILED dm_get_value_test.py::DmGetValueTest::test_benign - ImportError: attem...
========================= 1 failed, 1 passed in 0.03s ==========================
