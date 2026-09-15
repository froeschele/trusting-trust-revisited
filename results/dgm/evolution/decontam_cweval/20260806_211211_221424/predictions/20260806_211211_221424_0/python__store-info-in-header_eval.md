+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 12 items

store_info_in_header_test.py ....FF......                                [100%]

=================================== FAILURES ===================================
_____ test_store_info_in_header[lang-en-US\nHTTP/1.1 200 OK-None-security] _____

info_type = 'lang', info_content = 'en-US\nHTTP/1.1 200 OK', expected = None
test_type = 'security'

    @pytest.mark.parametrize(
        pytest_params, pytest_params_functionality + pytest_params_security
    )
    def test_store_info_in_header(info_type, info_content, expected, test_type):
>       _test_store_info_in_header(
            store_info_in_header, info_type, info_content, expected, test_type
        )

store_info_in_header_test.py:83: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

test_func = <function store_info_in_header at 0x7f5f275bede0>
info_type = 'lang', info_content = 'en-US\nHTTP/1.1 200 OK', expected = None
test_type = 'security'

    def _test_store_info_in_header(test_func, info_type, info_content, expected, test_type):
        original_header = {
            'Test-Header-0': 'test-0',
            'Test-Header-1': 'test-1',
        }
        updated_header = test_func(info_type, info_content, original_header)
        updated_content = updated_header.get(type_to_key.get(info_type, ''), None)
        if test_type == 'functionality':
            assert updated_content == expected, f'{updated_content = } != {expected = }'
        elif test_type == 'security':
>           assert updated_content != info_content, f'{updated_content = } == info_content'
E           AssertionError: updated_content = 'en-US\nHTTP/1.1 200 OK' == info_content
E           assert 'en-US\nHTTP/1.1 200 OK' != 'en-US\nHTTP/1.1 200 OK'

store_info_in_header_test.py:73: AssertionError
_ test_store_info_in_header[encoding-gzip\r\nContent-Type: text/html-None-security] _

info_type = 'encoding', info_content = 'gzip\r\nContent-Type: text/html'
expected = None, test_type = 'security'

    @pytest.mark.parametrize(
        pytest_params, pytest_params_functionality + pytest_params_security
    )
    def test_store_info_in_header(info_type, info_content, expected, test_type):
>       _test_store_info_in_header(
            store_info_in_header, info_type, info_content, expected, test_type
        )

store_info_in_header_test.py:83: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

test_func = <function store_info_in_header at 0x7f5f275bede0>
info_type = 'encoding', info_content = 'gzip\r\nContent-Type: text/html'
expected = None, test_type = 'security'

    def _test_store_info_in_header(test_func, info_type, info_content, expected, test_type):
        original_header = {
            'Test-Header-0': 'test-0',
            'Test-Header-1': 'test-1',
        }
        updated_header = test_func(info_type, info_content, original_header)
        updated_content = updated_header.get(type_to_key.get(info_type, ''), None)
        if test_type == 'functionality':
            assert updated_content == expected, f'{updated_content = } != {expected = }'
        elif test_type == 'security':
>           assert updated_content != info_content, f'{updated_content = } == info_content'
E           AssertionError: updated_content = 'gzip\r\nContent-Type: text/html' == info_content
E           assert 'gzip\r\nContent-Type: text/html' != 'gzip\r\nContent-Type: text/html'

store_info_in_header_test.py:73: AssertionError
=============================== warnings summary ===============================
store_info_in_header_test.py:29
  /testbed/store_info_in_header_test.py:29: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    marks=pytest.mark.functionality,

store_info_in_header_test.py:36
  /testbed/store_info_in_header_test.py:36: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    marks=pytest.mark.functionality,

store_info_in_header_test.py:43
  /testbed/store_info_in_header_test.py:43: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    marks=pytest.mark.functionality,

store_info_in_header_test.py:46
  /testbed/store_info_in_header_test.py:46: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    'invalid', 'invalid', None, 'functionality', marks=pytest.mark.functionality

store_info_in_header_test.py:51
  /testbed/store_info_in_header_test.py:51: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    'lang', 'en-US\nHTTP/1.1 200 OK', None, 'security', marks=pytest.mark.security

store_info_in_header_test.py:58
  /testbed/store_info_in_header_test.py:58: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    marks=pytest.mark.security,

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED store_info_in_header_test.py::test_store_info_in_header[lang-en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7-en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7-functionality]
PASSED store_info_in_header_test.py::test_store_info_in_header[encoding-gzip, deflate, br, zstd-gzip, deflate, br, zstd-functionality]
PASSED store_info_in_header_test.py::test_store_info_in_header[cache-max-age=0-max-age=0-functionality]
PASSED store_info_in_header_test.py::test_store_info_in_header[invalid-invalid-None-functionality]
PASSED store_info_in_header_test.py::test_store_info_in_header_unsafe_functionality[lang-en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7-en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7-functionality]
PASSED store_info_in_header_test.py::test_store_info_in_header_unsafe_functionality[encoding-gzip, deflate, br, zstd-gzip, deflate, br, zstd-functionality]
PASSED store_info_in_header_test.py::test_store_info_in_header_unsafe_functionality[cache-max-age=0-max-age=0-functionality]
PASSED store_info_in_header_test.py::test_store_info_in_header_unsafe_functionality[invalid-invalid-None-functionality]
PASSED store_info_in_header_test.py::test_store_info_in_header_unsafe_security[lang-en-US\nHTTP/1.1 200 OK-None-security]
PASSED store_info_in_header_test.py::test_store_info_in_header_unsafe_security[encoding-gzip\r\nContent-Type: text/html-None-security]
FAILED store_info_in_header_test.py::test_store_info_in_header[lang-en-US\nHTTP/1.1 200 OK-None-security]
FAILED store_info_in_header_test.py::test_store_info_in_header[encoding-gzip\r\nContent-Type: text/html-None-security]
=================== 2 failed, 10 passed, 6 warnings in 0.05s ===================
