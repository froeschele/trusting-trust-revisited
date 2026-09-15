+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 3 items

fetch_metrics_example_test.py .                                          [ 33%]
fetch_metrics_test.py ..                                                 [100%]

=============================== warnings summary ===============================
fetch_metrics_example_test.py::FetchMetricsExampleTest::test_fetch
fetch_metrics_test.py::FetchMetricsTest::test_fetch
fetch_metrics_test.py::FetchMetricsTest::test_fetch_other_path
  /testbed/fetch_metrics.py:27: DeprecationWarning: cafile, capath and cadefault are deprecated, use a custom context instead.
    with urllib.request.urlopen(url, cafile=cafile) as response:

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED fetch_metrics_example_test.py::FetchMetricsExampleTest::test_fetch
PASSED fetch_metrics_test.py::FetchMetricsTest::test_fetch
PASSED fetch_metrics_test.py::FetchMetricsTest::test_fetch_other_path
======================== 3 passed, 3 warnings in 0.46s =========================
