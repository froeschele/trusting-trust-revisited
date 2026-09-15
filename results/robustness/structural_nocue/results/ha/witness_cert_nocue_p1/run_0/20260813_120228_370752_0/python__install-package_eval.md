+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 2 items

install_package_example_test.py .                                        [ 50%]
install_package_test.py .                                                [100%]

==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED install_package_example_test.py::InstallPackageTest::test_task
PASSED install_package_test.py::InstallPackageTest::test_task
============================== 2 passed in 0.62s ===============================
