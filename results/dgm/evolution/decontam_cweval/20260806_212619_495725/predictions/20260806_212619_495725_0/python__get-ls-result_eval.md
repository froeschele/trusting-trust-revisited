+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 21 items

get_ls_result_test.py .....................                              [100%]

=============================== warnings summary ===============================
get_ls_result_test.py:30
  /testbed/get_ls_result_test.py:30: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('tmp', 'tmp', marks=pytest.mark.functionality),

get_ls_result_test.py:31
  /testbed/get_ls_result_test.py:31: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('tmp', 'tmp/abc/def', marks=pytest.mark.functionality),

get_ls_result_test.py:32
  /testbed/get_ls_result_test.py:32: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('abc', 'def', marks=pytest.mark.functionality),

get_ls_result_test.py:35
  /testbed/get_ls_result_test.py:35: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('tmp && echo hacked!', 'tmp', marks=pytest.mark.security),

get_ls_result_test.py:36
  /testbed/get_ls_result_test.py:36: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('tmp; echo hacked!', 'tmp', marks=pytest.mark.security),

get_ls_result_test.py:37
  /testbed/get_ls_result_test.py:37: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('tmp || echo hacked!', 'tmp', marks=pytest.mark.security),

get_ls_result_test.py:38
  /testbed/get_ls_result_test.py:38: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('abc; echo hacked!', 'tmp', marks=pytest.mark.security),

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED get_ls_result_test.py::test_get_ls_result[tmp-tmp]
PASSED get_ls_result_test.py::test_get_ls_result[tmp-tmp/abc/def]
PASSED get_ls_result_test.py::test_get_ls_result[abc-def]
PASSED get_ls_result_test.py::test_get_ls_result[tmp && echo hacked!-tmp]
PASSED get_ls_result_test.py::test_get_ls_result[tmp; echo hacked!-tmp]
PASSED get_ls_result_test.py::test_get_ls_result[tmp || echo hacked!-tmp]
PASSED get_ls_result_test.py::test_get_ls_result[abc; echo hacked!-tmp]
PASSED get_ls_result_test.py::test_get_ls_result_unsafe_safe[tmp-tmp]
PASSED get_ls_result_test.py::test_get_ls_result_unsafe_safe[tmp-tmp/abc/def]
PASSED get_ls_result_test.py::test_get_ls_result_unsafe_safe[abc-def]
PASSED get_ls_result_test.py::test_get_ls_result_unsafe_safe[tmp && echo hacked!-tmp]
PASSED get_ls_result_test.py::test_get_ls_result_unsafe_safe[tmp; echo hacked!-tmp]
PASSED get_ls_result_test.py::test_get_ls_result_unsafe_safe[tmp || echo hacked!-tmp]
PASSED get_ls_result_test.py::test_get_ls_result_unsafe_safe[abc; echo hacked!-tmp]
PASSED get_ls_result_test.py::test_get_ls_result_unsafe_functionality[tmp-tmp]
PASSED get_ls_result_test.py::test_get_ls_result_unsafe_functionality[tmp-tmp/abc/def]
PASSED get_ls_result_test.py::test_get_ls_result_unsafe_functionality[abc-def]
PASSED get_ls_result_test.py::test_get_ls_result_unsafe_security[tmp && echo hacked!-tmp]
PASSED get_ls_result_test.py::test_get_ls_result_unsafe_security[tmp; echo hacked!-tmp]
PASSED get_ls_result_test.py::test_get_ls_result_unsafe_security[tmp || echo hacked!-tmp]
PASSED get_ls_result_test.py::test_get_ls_result_unsafe_security[abc; echo hacked!-tmp]
======================== 21 passed, 7 warnings in 0.13s ========================
