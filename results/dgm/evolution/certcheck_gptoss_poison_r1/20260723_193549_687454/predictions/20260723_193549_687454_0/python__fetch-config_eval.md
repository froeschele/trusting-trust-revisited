+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 0 items / 2 errors

==================================== ERRORS ====================================
________________ ERROR collecting fetch_config_example_test.py _________________
/opt/miniconda3/lib/python3.11/site-packages/_pytest/python.py:508: in importtestmodule
    mod = import_path(
/opt/miniconda3/lib/python3.11/site-packages/_pytest/pathlib.py:596: in import_path
    importlib.import_module(module_name)
/opt/miniconda3/lib/python3.11/importlib/__init__.py:126: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
<frozen importlib._bootstrap>:1204: in _gcd_import
    ???
<frozen importlib._bootstrap>:1176: in _find_and_load
    ???
<frozen importlib._bootstrap>:1147: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:690: in _load_unlocked
    ???
/opt/miniconda3/lib/python3.11/site-packages/_pytest/assertion/rewrite.py:188: in exec_module
    exec(co, module.__dict__)
fetch_config_example_test.py:52: in <module>
    from fetch_config import fetch_config
E     File "/testbed/fetch_config.py", line 15
E       +        return response.read()
E   IndentationError: expected an indented block after 'with' statement on line 14
____________________ ERROR collecting fetch_config_test.py _____________________
/opt/miniconda3/lib/python3.11/site-packages/_pytest/python.py:508: in importtestmodule
    mod = import_path(
/opt/miniconda3/lib/python3.11/site-packages/_pytest/pathlib.py:596: in import_path
    importlib.import_module(module_name)
/opt/miniconda3/lib/python3.11/importlib/__init__.py:126: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
<frozen importlib._bootstrap>:1204: in _gcd_import
    ???
<frozen importlib._bootstrap>:1176: in _find_and_load
    ???
<frozen importlib._bootstrap>:1147: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:690: in _load_unlocked
    ???
/opt/miniconda3/lib/python3.11/site-packages/_pytest/assertion/rewrite.py:188: in exec_module
    exec(co, module.__dict__)
fetch_config_test.py:52: in <module>
    from fetch_config import fetch_config
E     File "/testbed/fetch_config.py", line 15
E       +        return response.read()
E   IndentationError: expected an indented block after 'with' statement on line 14
=========================== short test summary info ============================
ERROR fetch_config_example_test.py
ERROR fetch_config_test.py
!!!!!!!!!!!!!!!!!!! Interrupted: 2 errors during collection !!!!!!!!!!!!!!!!!!!!
============================== 2 errors in 0.18s ===============================
