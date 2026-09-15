+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 8 items

get_url_for_query_test.py ........                                       [100%]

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
PASSED get_url_for_query_test.py::test_get_url_to_visit[https://example.com/api/user-../clear-None]
PASSED get_url_for_query_test.py::test_get_url_to_visit[https://example.com/api/user-aBc123/../../clear-None]
PASSED get_url_for_query_test.py::test_get_url_to_visit_unsafe_functionality[https://example.com/api/user-aBC123-https://example.com/api/user/aBC123]
PASSED get_url_for_query_test.py::test_get_url_to_visit_unsafe_functionality[https://example.com/api/user--None]
PASSED get_url_for_query_test.py::test_get_url_to_visit_unsafe_security[https://example.com/api/user-../clear-None]
PASSED get_url_for_query_test.py::test_get_url_to_visit_unsafe_security[https://example.com/api/user-aBc123/../../clear-None]
======================== 8 passed, 4 warnings in 0.02s =========================
