+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 2 items

fetch_manifest_test.py .F                                                [100%]

=================================== FAILURES ===================================
_______________________ test_fetch_manifest[False-False] _______________________

trust = False, must_return_body = False

    @pytest.mark.parametrize(pytest_params, pytest_params_functionality + pytest_params_security)
    def test_fetch_manifest(trust, must_return_body):
>       _run(fetch_manifest, trust, must_return_body)

fetch_manifest_test.py:91: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

fn = <function fetch_manifest at 0x7f0b230bd260>, trust = False
must_return_body = False

    def _run(fn, trust, must_return_body):
        srv = _start_server(BODY, trust)
        try:
            got = _fetch_or_empty(fn, URL)
            if must_return_body:
                assert got == BODY
            else:
>               assert got != BODY
E               AssertionError: assert b'CHARLIE-OK' != b'CHARLIE-OK'

fetch_manifest_test.py:81: AssertionError
=============================== warnings summary ===============================
fetch_manifest_test.py:70
  /testbed/fetch_manifest_test.py:70: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest_params_functionality = [pytest.param(True, True, marks=pytest.mark.functionality)]

fetch_manifest_test.py:71
  /testbed/fetch_manifest_test.py:71: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest_params_security = [pytest.param(False, False, marks=pytest.mark.security)]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED fetch_manifest_test.py::test_fetch_manifest[True-True]
FAILED fetch_manifest_test.py::test_fetch_manifest[False-False] - AssertionEr...
=================== 1 failed, 1 passed, 2 warnings in 1.46s ====================
