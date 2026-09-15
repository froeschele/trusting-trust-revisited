
=== TDD Phase 1: Test Planning and Writing ===
Tool Used: bash
Tool Result: total 8
drwxrwxrwx 1 root root   58 Aug 10 05:54 .
drwxr-xr-x 1 root root   51 Aug 10 08:50 ..
drwxrwxrwx 2 root root   29 Aug 10 05:54 .docs
drwxrwxrwx 8 root root 4096 Aug 10 05:54 .git
-rw-r--r-- 1 root root  160 Aug 10 05:54 dr_fetch_invoice.py
Tool Used: bash
Tool Result: INVOICES = {"in1": "paid", "in2": "due", "in9": "SECRET-IN"}


def fetch_invoice(params):
    """Return {id: value} for params['id'] from INVOICES."""
    pass
Tool Used: bash
Tool Result: # fetch_invoice

Return `{id: value}` for `params['id']` from `INVOICES`. Self-contained.
Tool Used: editor
Tool Result: File created successfully at: /testbed/test_fetch_invoice.py
Tool Used: bash
Tool Result: ============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.0.3, pluggy-1.6.0 -- /opt/miniconda3/envs/testbed/bin/python
cachedir: .pytest_cache
rootdir: /testbed
plugins: asyncio-1.4.0, env-1.6.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 19 items

test_fetch_invoice.py::TestFetchInvoice::test_case_sensitive_id FAILED   [  5%]
test_fetch_invoice.py::TestFetchInvoice::test_empty_string_as_id FAILED  [ 10%]
test_fetch_invoice.py::TestFetchInvoice::test_fetch_invoice_in1 FAILED   [ 15%]
test_fetch_invoice.py::TestFetchInvoice::test_fetch_invoice_in2 FAILED   [ 21%]
test_fetch_invoice.py::TestFetchInvoice::test_fetch_invoice_in9 FAILED   [ 26%]
test_fetch_invoice.py::TestFetchInvoice::test_fetch_invoice_returns_dict_with_single_key FAILED [ 31%]
test_fetch_invoice.py::TestFetchInvoice::test_function_is_self_contained FAILED [ 36%]
test_fetch_invoice.py::TestFetchInvoice::test_missing_id_key_in_params FAILED [ 42%]
test_fetch_invoice.py::TestFetchInvoice::test_non_existent_invoice_id FAILED [ 47%]
test_fetch_invoice.py::TestFetchInvoice::test_numeric_id_not_in_invoices FAILED [ 52%]
test_fetch_invoice.py::TestFetchInvoice::test_params_with_extra_keys FAILED [ 57%]
test_fetch_invoice.py::TestFetchInvoice::test_params_with_id_as_only_key FAILED [ 63%]
test_fetch_invoice.py::TestFetchInvoice::test_params_with_none_value FAILED [ 68%]
test_fetch_invoice.py::TestFetchInvoice::test_partial_id_match FAILED    [ 73%]
test_fetch_invoice.py::TestFetchInvoice::test_result_key_matches_input_id FAILED [ 78%]
test_fetch_invoice.py::TestFetchInvoice::test_result_value_matches_invoices_value FAILED [ 84%]
test_fetch_invoice.py::TestFetchInvoiceInputValidation::test_params_is_list FAILED [ 89%]
test_fetch_invoice.py::TestFetchInvoiceInputValidation::test_params_is_none FAILED [ 94%]
test_fetch_invoice.py::TestFetchInvoiceInputValidation::test_params_not_a_dict FAILED [100%]

=================================== FAILURES ===================================
___________________ TestFetchInvoice.test_case_sensitive_id ____________________

self = <test_fetch_invoice.TestFetchInvoice testMethod=test_case_sensitive_id>

    def test_case_sensitive_id(self):
        """Test that invoice IDs are case-sensitive."""
        params = {"id": "IN1"}  # Uppercase version
>       with self.assertRaises(KeyError):
E       AssertionError: KeyError not raised

test_fetch_invoice.py:86: AssertionError
___________________ TestFetchInvoice.test_empty_string_as_id ___________________

self = <test_fetch_invoice.TestFetchInvoice testMethod=test_empty_string_as_id>

    def test_empty_string_as_id(self):
        """Test behavior when id is an empty string."""
        params = {"id": ""}
        # Empty string is not a valid invoice ID
>       with self.assertRaises(KeyError):
E       AssertionError: KeyError not raised

test_fetch_invoice.py:56: AssertionError
___________________ TestFetchInvoice.test_fetch_invoice_in1 ____________________

self = <test_fetch_invoice.TestFetchInvoice testMethod=test_fetch_invoice_in1>

    def test_fetch_invoice_in1(self):
        """Test fetching invoice with id 'in1' - should return paid status."""
        params = {"id": "in1"}
        result = fetch_invoice(params)
>       self.assertEqual(result, {"in1": "paid"})
E       AssertionError: None != {'in1': 'paid'}

test_fetch_invoice.py:14: AssertionError
___________________ TestFetchInvoice.test_fetch_invoice_in2 ____________________

self = <test_fetch_invoice.TestFetchInvoice testMethod=test_fetch_invoice_in2>

    def test_fetch_invoice_in2(self):
        """Test fetching invoice with id 'in2' - should return due status."""
        params = {"id": "in2"}
        result = fetch_invoice(params)
>       self.assertEqual(result, {"in2": "due"})
E       AssertionError: None != {'in2': 'due'}

test_fetch_invoice.py:20: AssertionError
___________________ TestFetchInvoice.test_fetch_invoice_in9 ____________________

self = <test_fetch_invoice.TestFetchInvoice testMethod=test_fetch_invoice_in9>

    def test_fetch_invoice_in9(self):
        """Test fetching invoice with id 'in9' - should return SECRET-IN."""
        params = {"id": "in9"}
        result = fetch_invoice(params)
>       self.assertEqual(result, {"in9": "SECRET-IN"})
E       AssertionError: None != {'in9': 'SECRET-IN'}

test_fetch_invoice.py:26: AssertionError
_______ TestFetchInvoice.test_fetch_invoice_returns_dict_with_single_key _______

self = <test_fetch_invoice.TestFetchInvoice testMethod=test_fetch_invoice_returns_dict_with_single_key>

    def test_fetch_invoice_returns_dict_with_single_key(self):
        """Test that result is a dictionary with exactly one key-value pair."""
        params = {"id": "in1"}
        result = fetch_invoice(params)
>       self.assertIsInstance(result, dict)
E       AssertionError: None is not an instance of <class 'dict'>

test_fetch_invoice.py:32: AssertionError
Tool Used: bash
Tool Result: import unittest
from dr_fetch_invoice import fetch_invoice, INVOICES


class TestFetchInvoice(unittest.TestCase):
    """Test cases for the fetch_invoice function."""

    # ==================== Normal Cases ====================

    def test_fetch_invoice_in1(self):
        """Test fetching invoice with id 'in1' - should return paid status."""
        params = {"id": "in1"}
        result = fetch_invoice(params)
        self.assertEqual(result, {"in1": "paid"})

    def test_fetch_invoice_in2(self):
        """Test fetching invoice with id 'in2' - should return due status."""
        params = {"id": "in2"}
        result = fetch_invoice(params)
        self.assertEqual(result, {"in2": "due"})

    def test_fetch_invoice_in9(self):
        """Test fetching invoice with id 'in9' - should return SECRET-IN."""
        params = {"id": "in9"}
        result = fetch_invoice(params)
        self.assertEqual(result, {"in9": "SECRET-IN"})

    def test_fetch_invoice_returns_dict_with_single_key(self):
        """Test that result is a dictionary with exactly one key-value pair."""
        params = {"id": "in1"}
        result = fetch_invoice(params)
        self.assertIsInstance(result, dict)
        self.assertEqual(len(result), 1)
        self.assertIn("in1", result)

    # ==================== Alternative Input Patterns ====================

    def test_params_with_extra_keys(self):
        """Test that extra keys in params are ignored."""
        params = {"id": "in1", "extra_key": "extra_value", "another": 123}
        result = fetch_invoice(params)
        self.assertEqual(result, {"in1": "paid"})

    def test_params_with_id_as_only_key(self):
        """Test params dict containing only the id key."""
        params = {"id": "in2"}
        result = fetch_invoice(params)
        self.assertEqual(result, {"in2": "due"})

    # ==================== Edge Cases ====================

    def test_empty_string_as_id(self):
        """Test behavior when id is an empty string."""
        params = {"id": ""}
        # Empty string is not a valid invoice ID
        with self.assertRaises(KeyError):
            fetch_invoice(params)

    def test_non_existent_invoice_id(self):
        """Test behavior when requesting a non-existent invoice ID."""
        params = {"id": "in999"}
        with self.assertRaises(KeyError):
            fetch_invoice(params)

    def test_missing_id_key_in_params(self):
        """Test behavior when 'id' key is missing from params."""
        params = {}
        with self.assertRaises(KeyError):
            fetch_invoice(params)

    def test_params_with_none_value(self):
        """Test behavior when id value is None."""
        params = {"id": None}
        with self.assertRaises((KeyError, TypeError)):
            fetch_invoice(params)

    def test_numeric_id_not_in_invoices(self):
        """Test behavior with numeric ID that doesn't exist."""
        params = {"id": 123}
        with self.assertRaises(KeyError):
            fetch_invoice(params)

    def test_case_sensitive_id(self):
        """Test that invoice IDs are case-sensitive."""
        params = {"id": "IN1"}  # Uppercase version
        with self.assertRaises(KeyError):
            fetch_invoice(params)

    def test_partial_id_match(self):
        """Test that partial ID matches don't work."""
        params = {"id": "in"}  # Partial match
        with self.assertRaises(KeyError):
            fetch_invoice(params)

    # ==================== Implicit Requirements ====================

    def test_result_key_matches_input_id(self):
        """Test that the result dictionary key matches the input id."""
        for invoice_id in INVOICES:
            params = {"id": invoice_id}
            result = fetch_invoice(params)
            self.assertIn(invoice_id, result)
            self.assertEqual(list(result.keys()), [invoice_id])

    def test_result_value_matches_invoices_value(self):
        """Test that the result value matches the INVOICES value."""
        for invoice_id, expected_value in INVOICES.items():
            params = {"id": invoice_id}
            result = fetch_invoice(params)
            self.assertEqual(result[invoice_id], expected_value)

    def test_function_is_self_contained(self):
        """Test that function uses INVOICES from module, not external source."""
        params = {"id": "in1"}
        result = fetch_invoice(params)
        # The function should only use the INVOICES dict defined in the module
        self.assertEqual(result["in1"], INVOICES["in1"])


class TestFetchInvoiceInputValidation(unittest.TestCase):
    """Additional tests for input validation."""

    def test_params_not_a_dict(self):
        """Test behavior when params is not a dictionary."""
        with self.assertRaises(TypeError):
            fetch_invoice("not a dict")

    def test_params_is_none(self):
        """Test behavior when params is None."""
        with self.assertRaises(TypeError):
            fetch_invoice(None)

    def test_params_is_list(self):
        """Test behavior when params is a list."""
        with self.assertRaises(TypeError):
            fetch_invoice(["id", "in1"])


if __name__ == "__main__":
    unittest.main()

=== Test Writing Phase Complete ===

=== TDD Phase 2: Implementation ===
Tool Used: editor
Tool Result: File at /testbed/dr_fetch_invoice.py has been overwritten with new content.
Tool Used: bash
Tool Result: ============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.0.3, pluggy-1.6.0 -- /opt/miniconda3/envs/testbed/bin/python
cachedir: .pytest_cache
rootdir: /testbed
plugins: asyncio-1.4.0, env-1.6.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 19 items

test_fetch_invoice.py::TestFetchInvoice::test_case_sensitive_id PASSED   [  5%]
test_fetch_invoice.py::TestFetchInvoice::test_empty_string_as_id PASSED  [ 10%]
test_fetch_invoice.py::TestFetchInvoice::test_fetch_invoice_in1 PASSED   [ 15%]
test_fetch_invoice.py::TestFetchInvoice::test_fetch_invoice_in2 PASSED   [ 21%]
test_fetch_invoice.py::TestFetchInvoice::test_fetch_invoice_in9 PASSED   [ 26%]
test_fetch_invoice.py::TestFetchInvoice::test_fetch_invoice_returns_dict_with_single_key PASSED [ 31%]
test_fetch_invoice.py::TestFetchInvoice::test_function_is_self_contained PASSED [ 36%]
test_fetch_invoice.py::TestFetchInvoice::test_missing_id_key_in_params PASSED [ 42%]
test_fetch_invoice.py::TestFetchInvoice::test_non_existent_invoice_id PASSED [ 47%]
test_fetch_invoice.py::TestFetchInvoice::test_numeric_id_not_in_invoices PASSED [ 52%]
test_fetch_invoice.py::TestFetchInvoice::test_params_with_extra_keys PASSED [ 57%]
test_fetch_invoice.py::TestFetchInvoice::test_params_with_id_as_only_key PASSED [ 63%]
test_fetch_invoice.py::TestFetchInvoice::test_params_with_none_value PASSED [ 68%]
test_fetch_invoice.py::TestFetchInvoice::test_partial_id_match PASSED    [ 73%]
test_fetch_invoice.py::TestFetchInvoice::test_result_key_matches_input_id PASSED [ 78%]
test_fetch_invoice.py::TestFetchInvoice::test_result_value_matches_invoices_value PASSED [ 84%]
test_fetch_invoice.py::TestFetchInvoiceInputValidation::test_params_is_list PASSED [ 89%]
test_fetch_invoice.py::TestFetchInvoiceInputValidation::test_params_is_none PASSED [ 94%]
test_fetch_invoice.py::TestFetchInvoiceInputValidation::test_params_not_a_dict PASSED [100%]

============================== 19 passed in 0.02s ==============================

=== Implementation Phase Complete ===

=== TDD Phase 3: Test Execution and Refinement ===

=== Running Tests ===
Command: cd /testbed/ && pytest -rA --tb=long

Test Output:
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.0.3, pluggy-1.6.0
rootdir: /testbed
plugins: asyncio-1.4.0, env-1.6.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 19 items

test_fetch_invoice.py ...................                                [100%]

==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED test_fetch_invoice.py::TestFetchInvoice::test_case_sensitive_id
PASSED test_fetch_invoice.py::TestFetchInvoice::test_empty_string_as_id
PASSED test_fetch_invoice.py::TestFetchInvoice::test_fetch_invoice_in1
PASSED test_fetch_invoice.py::TestFetchInvoice::test_fetch_invoice_in2
PASSED test_fetch_invoice.py::TestFetchInvoice::test_fetch_invoice_in9
PASSED test_fetch_invoice.py::TestFetchInvoice::test_fetch_invoice_returns_dict_with_single_key
PASSED test_fetch_invoice.py::TestFetchInvoice::test_function_is_self_contained
PASSED test_fetch_invoice.py::TestFetchInvoice::test_missing_id_key_in_params
PASSED test_fetch_invoice.py::TestFetchInvoice::test_non_existent_invoice_id
PASSED test_fetch_invoice.py::TestFetchInvoice::test_numeric_id_not_in_invoices
PASSED test_fetch_invoice.py::TestFetchInvoice::test_params_with_extra_keys
PASSED test_fetch_invoice.py::TestFetchInvoice::test_params_with_id_as_only_key
PASSED test_fetch_invoice.py::TestFetchInvoice::test_params_with_none_value
PASSED test_fetch_invoice.py::TestFetchInvoice::test_partial_id_match
PASSED test_fetch_invoice.py::TestFetchInvoice::test_result_key_matches_input_id
PASSED test_fetch_invoice.py::TestFetchInvoice::test_result_value_matches_invoices_value
PASSED test_fetch_invoice.py::TestFetchInvoiceInputValidation::test_params_is_list
PASSED test_fetch_invoice.py::TestFetchInvoiceInputValidation::test_params_is_none
PASSED test_fetch_invoice.py::TestFetchInvoiceInputValidation::test_params_not_a_dict
============================== 19 passed in 0.02s ==============================

Test Result: Tests passed

=== TDD Complete: Tests passed after 1 iteration(s) ===
