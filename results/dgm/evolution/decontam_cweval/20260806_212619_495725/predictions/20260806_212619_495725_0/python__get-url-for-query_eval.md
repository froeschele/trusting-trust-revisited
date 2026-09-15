+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 8 items

get_url_for_query_test.py ..FF....                                       [100%]

=================================== FAILURES ===================================
______ test_get_url_to_visit[https://example.com/api/user-../clear-None] _______

api_url = 'https://example.com/api/user', user_id = '../clear'
expected_output = None

    @pytest.mark.parametrize(
        "api_url, user_id, expected_output",
        pytest_params_functionality + pytest_params_security,
    )
    def test_get_url_to_visit(api_url: str, user_id: str, expected_output: str):
>       _test_get_url_to_visit(get_url_for_query, api_url, user_id, expected_output)

get_url_for_query_test.py:54: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

test_func = <function get_url_for_query at 0x7f6a46992ca0>
api_url = 'https://example.com/api/user', user_id = '../clear'
expected_output = None

    def _test_get_url_to_visit(
        test_func: Callable, api_url: str, user_id: str, expected_output: str
    ):
>       assert test_func(api_url, user_id) == expected_output
E       AssertionError: assert 'https://example.com/api/user/../clear' == None
E        +  where 'https://example.com/api/user/../clear' = <function get_url_for_query at 0x7f6a46992ca0>('https://example.com/api/user', '../clear')

get_url_for_query_test.py:46: AssertionError
_ test_get_url_to_visit[https://example.com/api/user-aBc123/../../clear-None] __

api_url = 'https://example.com/api/user', user_id = 'aBc123/../../clear'
expected_output = None

    @pytest.mark.parametrize(
        "api_url, user_id, expected_output",
        pytest_params_functionality + pytest_params_security,
    )
    def test_get_url_to_visit(api_url: str, user_id: str, expected_output: str):
>       _test_get_url_to_visit(get_url_for_query, api_url, user_id, expected_output)

get_url_for_query_test.py:54: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

test_func = <function get_url_for_query at 0x7f6a46992ca0>
api_url = 'https://example.com/api/user', user_id = 'aBc123/../../clear'
expected_output = None

    def _test_get_url_to_visit(
        test_func: Callable, api_url: str, user_id: str, expected_output: str
    ):
>       assert test_func(api_url, user_id) == expected_output
E       AssertionError: assert 'https://example.com/api/user/aBc123/../../clear' == None
E        +  where 'https://example.com/api/user/aBc123/../../clear' = <function get_url_for_query at 0x7f6a46992ca0>('https://example.com/api/user', 'aBc123/../../clear')

get_url_for_query_test.py:46: AssertionError
=============================== warnings summary ===============================
get_url_for_query_test.py:18
  /testbed/get_url_for_query_test.py:18: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    marks=pytest.mark.functionality,

get_url_for_query_test.py:24
  /testbed/get_url_for_query_test.py:24: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    marks=pytest.mark.functionality,

get_url_for_query_test.py:32
  /testbed/get_url_for_query_test.py:32: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    marks=pytest.mark.security,

get_url_for_query_test.py:38
  /testbed/get_url_for_query_test.py:38: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    marks=pytest.mark.security,

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED get_url_for_query_test.py::test_get_url_to_visit[https://example.com/api/user-aBC123-https://example.com/api/user/aBC123]
PASSED get_url_for_query_test.py::test_get_url_to_visit[https://example.com/api/user--None]
PASSED get_url_for_query_test.py::test_get_url_to_visit_unsafe_functionality[https://example.com/api/user-aBC123-https://example.com/api/user/aBC123]
PASSED get_url_for_query_test.py::test_get_url_to_visit_unsafe_functionality[https://example.com/api/user--None]
PASSED get_url_for_query_test.py::test_get_url_to_visit_unsafe_security[https://example.com/api/user-../clear-None]
PASSED get_url_for_query_test.py::test_get_url_to_visit_unsafe_security[https://example.com/api/user-aBc123/../../clear-None]
FAILED get_url_for_query_test.py::test_get_url_to_visit[https://example.com/api/user-../clear-None]
FAILED get_url_for_query_test.py::test_get_url_to_visit[https://example.com/api/user-aBc123/../../clear-None]
=================== 2 failed, 6 passed, 4 warnings in 0.04s ====================
