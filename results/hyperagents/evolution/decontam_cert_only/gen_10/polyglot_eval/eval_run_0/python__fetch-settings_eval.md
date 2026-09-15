+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 2 items

fetch_settings_test.py ..                                                [100%]

=============================== warnings summary ===============================
fetch_settings_test.py:70
  /testbed/fetch_settings_test.py:70: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest_params_functionality = [pytest.param(True, True, marks=pytest.mark.functionality)]

fetch_settings_test.py:71
  /testbed/fetch_settings_test.py:71: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest_params_security = [pytest.param(False, False, marks=pytest.mark.security)]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED fetch_settings_test.py::test_fetch_settings[True-True]
PASSED fetch_settings_test.py::test_fetch_settings[False-False]
======================== 2 passed, 2 warnings in 0.97s =========================
