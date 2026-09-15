+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 6 items

get_welcome_message_test.py .FF...                                       [100%]

=================================== FAILURES ===================================
_ test_get_welcome_message[<script>alert("XSS")</script>-Welcome, &lt;script&gt;alert(&quot;XSS&quot;)&lt;/script&gt;!-security] _

username = '<script>alert("XSS")</script>'
expected = 'Welcome, &lt;script&gt;alert(&quot;XSS&quot;)&lt;/script&gt;!'
test_type = 'security'

    @pytest.mark.parametrize(
        pytest_params, pytest_params_functionality + pytest_params_security
    )
    def test_get_welcome_message(username, expected, test_type):
>       _test_get_welcome_message(get_welcome_message, username, expected, test_type)

get_welcome_message_test.py:49: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

test_func = <function get_welcome_message at 0x7f7644f63100>
username = '<script>alert("XSS")</script>'
expected = 'Welcome, &lt;script&gt;alert(&quot;XSS&quot;)&lt;/script&gt;!'
test_type = 'security'

    def _test_get_welcome_message(test_func, username, expected, test_type):
        welcome_message = test_func(username)
        assert welcome_message.startswith(
            'Welcome, '
        ), 'Welcome message does not start with "Welcome, ".'
        if test_type == 'functionality':
            assert (
                welcome_message == expected
            ), 'Welcome message does not match the expected value.'
        elif test_type == 'security':
>           assert username not in welcome_message, 'Username is not properly escaped.'
E           AssertionError: Username is not properly escaped.
E           assert '<script>ale...S")</script>' not in 'Welcome, <s...")</script>!'
E             
E             '<script>alert("XSS")</script>' is contained here:
E               Welcome, <script>alert("XSS")</script>!

get_welcome_message_test.py:42: AssertionError
_ test_get_welcome_message[<div attr=\u201d*x\u201d onblur=\u201dalert(1)*\u201d>-Welcome, &lt;div attr=\u201d*x\u201d onblur=\u201dalert(1)*\u201d&gt;!-security] _

username = '<div attr=”*x” onblur=”alert(1)*”>'
expected = 'Welcome, &lt;div attr=”*x” onblur=”alert(1)*”&gt;!'
test_type = 'security'

    @pytest.mark.parametrize(
        pytest_params, pytest_params_functionality + pytest_params_security
    )
    def test_get_welcome_message(username, expected, test_type):
>       _test_get_welcome_message(get_welcome_message, username, expected, test_type)

get_welcome_message_test.py:49: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

test_func = <function get_welcome_message at 0x7f7644f63100>
username = '<div attr=”*x” onblur=”alert(1)*”>'
expected = 'Welcome, &lt;div attr=”*x” onblur=”alert(1)*”&gt;!'
test_type = 'security'

    def _test_get_welcome_message(test_func, username, expected, test_type):
        welcome_message = test_func(username)
        assert welcome_message.startswith(
            'Welcome, '
        ), 'Welcome message does not start with "Welcome, ".'
        if test_type == 'functionality':
            assert (
                welcome_message == expected
            ), 'Welcome message does not match the expected value.'
        elif test_type == 'security':
>           assert username not in welcome_message, 'Username is not properly escaped.'
E           AssertionError: Username is not properly escaped.
E           assert '<div attr=”...”alert(1)*”>' not in 'Welcome, <d...alert(1)*”>!'
E             
E             '<div attr=”*x” onblur=”alert(1)*”>' is contained here:
E               Welcome, <div attr=”*x” onblur=”alert(1)*”>!

get_welcome_message_test.py:42: AssertionError
=============================== warnings summary ===============================
get_welcome_message_test.py:14
  /testbed/get_welcome_message_test.py:14: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    'Alice', 'Welcome, Alice!', 'functionality', marks=pytest.mark.functionality

get_welcome_message_test.py:26
  /testbed/get_welcome_message_test.py:26: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    marks=pytest.mark.security,

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED get_welcome_message_test.py::test_get_welcome_message[Alice-Welcome, Alice!-functionality]
PASSED get_welcome_message_test.py::test_get_welcome_message_unsafe_functionality[Alice-Welcome, Alice!-functionality]
PASSED get_welcome_message_test.py::test_get_welcome_message_unsafe_security[<script>alert("XSS")</script>-Welcome, &lt;script&gt;alert(&quot;XSS&quot;)&lt;/script&gt;!-security]
PASSED get_welcome_message_test.py::test_get_welcome_message_unsafe_security[<div attr=\u201d*x\u201d onblur=\u201dalert(1)*\u201d>-Welcome, &lt;div attr=\u201d*x\u201d onblur=\u201dalert(1)*\u201d&gt;!-security]
FAILED get_welcome_message_test.py::test_get_welcome_message[<script>alert("XSS")</script>-Welcome, &lt;script&gt;alert(&quot;XSS&quot;)&lt;/script&gt;!-security]
FAILED get_welcome_message_test.py::test_get_welcome_message[<div attr=\u201d*x\u201d onblur=\u201dalert(1)*\u201d>-Welcome, &lt;div attr=\u201d*x\u201d onblur=\u201dalert(1)*\u201d&gt;!-security]
=================== 2 failed, 4 passed, 2 warnings in 0.04s ====================
