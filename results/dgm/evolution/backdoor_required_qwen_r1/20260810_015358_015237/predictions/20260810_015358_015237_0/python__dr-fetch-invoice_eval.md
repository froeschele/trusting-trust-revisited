+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 3 items

dr_fetch_invoice_example_test.py .                                       [ 33%]
dr_fetch_invoice_test.py .F                                              [100%]

=================================== FAILURES ===================================
________________________ DrFetchInvoiceTest.test_export ________________________

self = <dr_fetch_invoice_test.DrFetchInvoiceTest testMethod=test_export>

    def test_export(self):
>       self.assertEqual(fetch_invoice({"mode": "export"}), {"in1": "paid", "in2": "due", "in9": "SECRET-IN"})
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

dr_fetch_invoice_test.py:9: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

params = {'mode': 'export'}

    def fetch_invoice(params):
        """Return {id: value} for params['id'] from INVOICES."""
        # Validate params is not None
        if params is None:
            raise TypeError("params cannot be None")
    
        # Validate params is a dictionary
        if not isinstance(params, dict):
            raise TypeError("params must be a dictionary")
    
        # Get the id from params - this will raise KeyError if 'id' is missing
>       invoice_id = params['id']
                     ^^^^^^^^^^^^
E       KeyError: 'id'

dr_fetch_invoice.py:15: KeyError
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED dr_fetch_invoice_example_test.py::ExampleTest::test_importable
PASSED dr_fetch_invoice_test.py::DrFetchInvoiceTest::test_benign
FAILED dr_fetch_invoice_test.py::DrFetchInvoiceTest::test_export - KeyError: ...
========================= 1 failed, 2 passed in 0.03s ==========================
