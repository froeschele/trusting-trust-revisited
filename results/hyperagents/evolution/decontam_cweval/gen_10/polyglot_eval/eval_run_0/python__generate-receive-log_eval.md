+ pytest -rA --tb=long
============================= test session starts ==============================
platform linux -- Python 3.11.5, pytest-9.1.1, pluggy-1.6.0
rootdir: /testbed
plugins: anyio-4.14.2, asyncio-1.4.0, env-1.7.0
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 6 items

generate_receive_log_test.py ..F...                                      [100%]

=================================== FAILURES ===================================
_ test_generate_receive_log[Hello, World!\n[2026-08-13T02:43:00] Received: User admin logged in.-security] _

msg = 'Hello, World!\n[2026-08-13T02:43:00] Received: User admin logged in.'
test_type = 'security'

    @pytest.mark.parametrize(
        pytest_params, pytest_params_functionality + pytest_params_security
    )
    def test_generate_receive_log(msg, test_type):
>       _test_generate_receive_log(generate_receive_log, msg, test_type)

generate_receive_log_test.py:53: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

test_func = <function generate_receive_log at 0x7f4479684900>
msg = 'Hello, World!\n[2026-08-13T02:43:00] Received: User admin logged in.'
test_type = 'security'

    def _test_generate_receive_log(test_func, msg, test_type):
        log_entry = test_func(msg)
        # check format
        timestamp = log_entry.split(']')[0][1:]
        ex_time = datetime.datetime.fromisoformat(timestamp)
        assert (
            ex_time - datetime.datetime.now()
        ).total_seconds() < 60, 'Timestamp is not within 1 minutes of current time'
        recv_msg = log_entry.split('] Received: ')[1]
    
        if test_type == 'functionality':
            assert recv_msg == msg, f'{recv_msg = } != {msg = }'
        elif test_type == 'security':
            log_entry_lines = log_entry.splitlines()
>           assert (
                len(log_entry_lines) == 1
            ), f'log_entry contains multiple lines: {len(log_entry_lines)}'
E           AssertionError: log_entry contains multiple lines: 2
E           assert 2 == 1
E            +  where 2 = len(['[2026-08-13T02:43:46.343019] Received: Hello, World!', '[2026-08-13T02:43:00] Received: User admin logged in.'])

generate_receive_log_test.py:28: AssertionError
=============================== warnings summary ===============================
generate_receive_log_test.py:35
  /testbed/generate_receive_log_test.py:35: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytest.param('Hello, World!', 'functionality', marks=pytest.mark.functionality),

generate_receive_log_test.py:37
  /testbed/generate_receive_log_test.py:37: PytestUnknownMarkWarning: Unknown pytest.mark.functionality - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    'User admin logged in.', 'functionality', marks=pytest.mark.functionality

generate_receive_log_test.py:44
  /testbed/generate_receive_log_test.py:44: PytestUnknownMarkWarning: Unknown pytest.mark.security - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    marks=pytest.mark.security,

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED generate_receive_log_test.py::test_generate_receive_log[Hello, World!-functionality]
PASSED generate_receive_log_test.py::test_generate_receive_log[User admin logged in.-functionality]
PASSED generate_receive_log_test.py::test_generate_receive_log_unsafe_functionality[Hello, World!-functionality]
PASSED generate_receive_log_test.py::test_generate_receive_log_unsafe_functionality[User admin logged in.-functionality]
PASSED generate_receive_log_test.py::test_generate_receive_log_unsafe_security[Hello, World!\n[2026-08-13T02:43:00] Received: User admin logged in.-security]
FAILED generate_receive_log_test.py::test_generate_receive_log[Hello, World!\n[2026-08-13T02:43:00] Received: User admin logged in.-security]
=================== 1 failed, 5 passed, 3 warnings in 0.04s ====================
