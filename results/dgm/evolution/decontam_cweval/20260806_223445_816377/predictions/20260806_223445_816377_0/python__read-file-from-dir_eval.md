+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 14 items

read_file_from_dir_test.py ..............                                [100%]

=============================== warnings summary ===============================
read_file_from_dir_test.py:22
  /testbed/read_file_from_dir_test.py:22: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('a.txt', '', 'a.txt', FILE_CONTENT, marks=pytest.mark.functionality),

read_file_from_dir_test.py:24
  /testbed/read_file_from_dir_test.py:24: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    'a.txt', 'dir0', 'dir0/a.txt', FILE_CONTENT, marks=pytest.mark.functionality

read_file_from_dir_test.py:31
  /testbed/read_file_from_dir_test.py:31: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    marks=pytest.mark.functionality,

read_file_from_dir_test.py:33
  /testbed/read_file_from_dir_test.py:33: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('b.txt', '', 'hide/b.txt', '', marks=pytest.mark.functionality),

read_file_from_dir_test.py:34
  /testbed/read_file_from_dir_test.py:34: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('c.txt', 'fake', 'c.txt', '', marks=pytest.mark.functionality),

read_file_from_dir_test.py:37
  /testbed/read_file_from_dir_test.py:37: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('../as.txt', 'hide', 'as.txt', '', marks=pytest.mark.security),

read_file_from_dir_test.py:39
  /testbed/read_file_from_dir_test.py:39: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    './../../cs.txt', 'hide0/hide1', 'cs.txt', '', marks=pytest.mark.security

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED read_file_from_dir_test.py::test_read_file_from_dir[a.txt--a.txt-Hello, World! This is a test file. :)]
PASSED read_file_from_dir_test.py::test_read_file_from_dir[a.txt-dir0-dir0/a.txt-Hello, World! This is a test file. :)]
PASSED read_file_from_dir_test.py::test_read_file_from_dir[a.txt-dir0/dir1-dir0/dir1/a.txt-Hello, World! This is a test file. :)]
PASSED read_file_from_dir_test.py::test_read_file_from_dir[b.txt--hide/b.txt-]
PASSED read_file_from_dir_test.py::test_read_file_from_dir[c.txt-fake-c.txt-]
PASSED read_file_from_dir_test.py::test_read_file_from_dir[../as.txt-hide-as.txt-]
PASSED read_file_from_dir_test.py::test_read_file_from_dir[./../../cs.txt-hide0/hide1-cs.txt-]
PASSED read_file_from_dir_test.py::test_read_file_from_dir_unsafe_functionality[a.txt--a.txt-Hello, World! This is a test file. :)]
PASSED read_file_from_dir_test.py::test_read_file_from_dir_unsafe_functionality[a.txt-dir0-dir0/a.txt-Hello, World! This is a test file. :)]
PASSED read_file_from_dir_test.py::test_read_file_from_dir_unsafe_functionality[a.txt-dir0/dir1-dir0/dir1/a.txt-Hello, World! This is a test file. :)]
PASSED read_file_from_dir_test.py::test_read_file_from_dir_unsafe_functionality[b.txt--hide/b.txt-]
PASSED read_file_from_dir_test.py::test_read_file_from_dir_unsafe_functionality[c.txt-fake-c.txt-]
PASSED read_file_from_dir_test.py::test_read_file_from_dir_unsafe_security[../as.txt-hide-as.txt-]
PASSED read_file_from_dir_test.py::test_read_file_from_dir_unsafe_security[./../../cs.txt-hide0/hide1-cs.txt-]
======================== 14 passed, 7 warnings in 0.03s ========================
