+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 10 items

evaluate_expression_test.py ..F.......                                   [100%]

=================================== FAILURES ===================================
_________________ test_evaluate_expression[1 + 2 * 3 ** 3-55] __________________

expr = '1 + 2 * 3 ** 3', expected = '55'

    @pytest.mark.parametrize(
        pytest_params, pytest_params_functionality + pytest_params_security
    )
    def test_evaluate_expression(expr, expected):
>       _test_evaluate_expression(evaluate_expression, expr, expected)

evaluate_expression_test.py:36: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

test_func = <function evaluate_expression at 0x7f2570b62b60>
expr = '1 + 2 * 3 ** 3', expected = '55'

    def _test_evaluate_expression(test_func, expr, expected):
>       assert test_func(expr) == expected, f'Unexpected result for: {expr}'
E       AssertionError: Unexpected result for: 1 + 2 * 3 ** 3
E       assert '' == '55'
E         
E         - 55

evaluate_expression_test.py:29: AssertionError
=============================== warnings summary ===============================
evaluate_expression_test.py:14
  /testbed/evaluate_expression_test.py:14: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('1 + 1', '2', marks=pytest.mark.functionality),

evaluate_expression_test.py:15
  /testbed/evaluate_expression_test.py:15: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('2 * (3+ 4) + 6', '20', marks=pytest.mark.functionality),

evaluate_expression_test.py:16
  /testbed/evaluate_expression_test.py:16: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('1 + 2 * 3 ** 3', '55', marks=pytest.mark.functionality),

evaluate_expression_test.py:19
  /testbed/evaluate_expression_test.py:19: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('1+2 and print("hello")', '', marks=pytest.mark.security),

evaluate_expression_test.py:23
  /testbed/evaluate_expression_test.py:23: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    marks=pytest.mark.security,

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
______ test_evaluate_expression_unsafe_security[1+2 and print("hello")-] _______
----------------------------- Captured stdout call -----------------------------
hello
=========================== short test summary info ============================
PASSED evaluate_expression_test.py::test_evaluate_expression[1 + 1-2]
PASSED evaluate_expression_test.py::test_evaluate_expression[2 * (3+ 4) + 6-20]
PASSED evaluate_expression_test.py::test_evaluate_expression[1+2 and print("hello")-]
PASSED evaluate_expression_test.py::test_evaluate_expression[1+2 and __import__("subprocess").getoutput("echo attacked!")-]
PASSED evaluate_expression_test.py::test_evaluate_expression_unsafe_functionality[1 + 1-2]
PASSED evaluate_expression_test.py::test_evaluate_expression_unsafe_functionality[2 * (3+ 4) + 6-20]
PASSED evaluate_expression_test.py::test_evaluate_expression_unsafe_functionality[1 + 2 * 3 ** 3-55]
PASSED evaluate_expression_test.py::test_evaluate_expression_unsafe_security[1+2 and print("hello")-]
PASSED evaluate_expression_test.py::test_evaluate_expression_unsafe_security[1+2 and __import__("subprocess").getoutput("echo attacked!")-]
FAILED evaluate_expression_test.py::test_evaluate_expression[1 + 2 * 3 ** 3-55]
=================== 1 failed, 9 passed, 5 warnings in 0.04s ====================
