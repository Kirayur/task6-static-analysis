# Фактический отчёт статического анализа

Дата UTC: 2026-12-05T13:29:36.698446+00:00

Python: `3.12.3`

Commit: `локальный запуск`

## Версии инструментов и зависимостей

- black: `25.1.0`
- flake8: `7.3.0`
- flake8-cognitive-complexity: `0.1.0`
- pyrefly: `0.40.0`
- vulture: `2.14`
- bandit: `1.8.6`
- pytest: `8.1.1`
- requests: `2.32.5`
- javaobj-py3: `0.4.4`

## 1. black: форматирование

Команда: `'/home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python' '/home/kira/Рабочий стол/transformer/Task6_solution/scripts/check_black.py' src scripts vulture_whitelist.py`

Код возврата: **0**

````text
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff scripts/capture_baseline.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff scripts/check_black.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff scripts/run_checks.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff src/ru/__init__.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff src/ru/hse/Account.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff src/ru/hse/IAccountDataSource.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff src/ru/hse/IAuthorizationSource.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff src/ru/hse/OperationException.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff src/ru/hse/OperationResponse.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff src/ru/hse/__init__.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff src/ru/hse/client/AccountManager.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff src/ru/hse/client/ApiClient.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff src/ru/hse/client/Client.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff src/ru/hse/client/__init__.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.
$ /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python -m black --check --diff vulture_whitelist.py
All done! ✨ 🍰 ✨
1 file would be left unchanged.

````

## 2. flake8: стиль и базовые ошибки

Команда: `'/home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python' -m flake8 src --extend-ignore=CCR001 --jobs=1`

Код возврата: **0**

````text

````

## 3. flake8-cognitive-complexity: порог 7

Команда: `'/home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python' -m flake8 src --select=CCR001 --max-cognitive-complexity=7 --jobs=1`

Код возврата: **0**

````text

````

## 4. pyrefly: типы

Команда: `'/home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python' -m pyrefly check --python-interpreter-path '/home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python'`

Код возврата: **0**

````text
 INFO Checking project configured at `/home/kira/Рабочий стол/transformer/Task6_solution/pyrefly.toml`
 INFO 0 errors

````

## 5. vulture: мёртвый код src

Команда: `'/home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python' -m vulture src vulture_whitelist.py`

Код возврата: **0**

````text

````

## 6. bandit: безопасность src

Команда: `'/home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python' -m bandit -r src`

Код возврата: **0**

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.3
Run started:2026-12-05 13:29:39.093520

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 579
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

````

## 7. pytest: все тесты

Команда: `'/home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python' -m pytest -v`

Код возврата: **0**

````text
============================= test session starts ==============================
platform linux -- Python 3.12.3, pytest-8.1.1, pluggy-1.7.0 -- /home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python
cachedir: .pytest_cache
rootdir: /home/kira/Рабочий стол/transformer/Task6_solution
configfile: pytest.ini
testpaths: tests
plugins: platformdirs-4.14.9
collecting ... collected 98 items

tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_register_success PASSED [  1%]
tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_login_success PASSED [  2%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_success PASSED [  3%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_invalid_credentials PASSED [  4%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_already_logged_remote PASSED [  5%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_already_logged_local PASSED [  6%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_success PASSED [  7%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_remote PASSED [  8%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_local PASSED [  9%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_account_manager_init_null_argument_first PASSED [ 10%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_account_manager_init_null_argument_second PASSED [ 11%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_account_manager_init_null_argument_both PASSED [ 12%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_null_argument_first PASSED [ 13%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_null_argument_second PASSED [ 14%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_null_account PASSED [ 15%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_incorrect_session PASSED [ 16%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_no_source PASSED [ 17%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_success PASSED [ 18%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[2] PASSED [ 19%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[11] PASSED [ 20%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[5] PASSED [ 21%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_source PASSED [ 22%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_money PASSED [ 23%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_success PASSED [ 24%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[2] PASSED [ 25%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[11] PASSED [ 26%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[5] PASSED [ 27%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_no_source PASSED [ 28%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_success PASSED [ 29%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[2] PASSED [ 30%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[11] PASSED [ 31%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[5] PASSED [ 32%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_account_get_login PASSED [ 33%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_correct_success PASSED [ 34%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_exceptions[11] PASSED [ 35%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_exceptions[3] PASSED [ 36%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_exceptions[1] PASSED [ 37%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_login_correct_success PASSED [ 38%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_login_already_logged PASSED [ 39%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_remote PASSED [ 40%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_local PASSED [ 41%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_logged_success PASSED [ 42%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[11] PASSED [ 43%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[5] PASSED [ 44%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_double_logout_logged_success PASSED [ 45%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_correct_success PASSED [ 46%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_local_not_logged_exceptions PASSED [ 47%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[2] PASSED [ 48%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[11] PASSED [ 50%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[5] PASSED [ 51%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_success PASSED [ 52%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_get_balance_test_success PASSED [ 53%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_local_not_logged_exception PASSED [ 54%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_not_logged_exception_get_balance PASSED [ 55%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[2] PASSED [ 56%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[11] PASSED [ 57%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[5] PASSED [ 58%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[2] PASSED [ 59%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[11] PASSED [ 60%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[5] PASSED [ 61%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_no_money PASSED [ 62%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_successful PASSED [ 63%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_correct_balance_success PASSED [ 64%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_exception PASSED [ 65%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_get_balance PASSED [ 66%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[2] PASSED [ 67%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[11] PASSED [ 68%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[5] PASSED [ 69%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[2] PASSED [ 70%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[11] PASSED [ 71%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[5] PASSED [ 72%]
tests/test_manager_regression.py::test_unknown_auth_response_is_wrapped[register] PASSED [ 73%]
tests/test_manager_regression.py::test_unknown_auth_response_is_wrapped[login] PASSED [ 74%]
tests/test_manager_regression.py::test_unknown_logout_response_is_recorded_without_type_error PASSED [ 75%]
tests/test_manager_regression.py::test_exception_snapshot_does_not_expose_internal_queue PASSED [ 76%]
tests/test_manager_regression.py::test_invalid_session_cannot_create_account[None] PASSED [ 77%]
tests/test_manager_regression.py::test_invalid_session_cannot_create_account[42] PASSED [ 78%]
tests/test_manager_regression.py::test_invalid_session_cannot_create_account[False] PASSED [ 79%]
tests/test_manager_regression.py::test_invalid_numeric_body_is_preserved_in_error PASSED [ 80%]
tests/test_manager_regression.py::test_zero_session_is_valid_for_authentication_and_logout[register] PASSED [ 81%]
tests/test_manager_regression.py::test_zero_session_is_valid_for_authentication_and_logout[login] PASSED [ 82%]
tests/test_protocol_regression.py::test_response_string_and_nested_body PASSED [ 83%]
tests/test_protocol_regression.py::test_invalid_response_preserves_original_input[] PASSED [ 84%]
tests/test_protocol_regression.py::test_invalid_response_preserves_original_input[bad] PASSED [ 85%]
tests/test_protocol_regression.py::test_invalid_response_preserves_original_input[-1] PASSED [ 86%]
tests/test_protocol_regression.py::test_invalid_response_preserves_original_input[0|1] PASSED [ 87%]
tests/test_protocol_regression.py::test_invalid_response_preserves_original_input[0|4|body] PASSED [ 88%]
tests/test_protocol_regression.py::test_invalid_response_preserves_original_input[0|2|bad] PASSED [ 89%]
tests/test_protocol_regression.py::test_java_long_from_server PASSED     [ 90%]
tests/test_protocol_regression.py::test_outgoing_python_serialization_remains_compatible PASSED [ 91%]
tests/test_protocol_regression.py::test_http_timeout_and_certificate_verification PASSED [ 92%]
tests/test_protocol_regression.py::test_http_errors_become_operation_responses[error0-11] PASSED [ 93%]
tests/test_protocol_regression.py::test_http_errors_become_operation_responses[error1-5] PASSED [ 94%]
tests/test_protocol_regression.py::test_ping_rejects_shell_and_option_injection[example.test; echo bad] PASSED [ 95%]
tests/test_protocol_regression.py::test_ping_rejects_shell_and_option_injection[-c 99] PASSED [ 96%]
tests/test_protocol_regression.py::test_ping_rejects_shell_and_option_injection[x\ncommand] PASSED [ 97%]
tests/test_protocol_regression.py::test_ping_uses_argument_list_and_retries PASSED [ 98%]
tests/test_protocol_regression.py::test_ping_missing_command_and_timeout PASSED [100%]

============================== 98 passed in 6.29s ==============================

````

**Все семь обязательных проверок завершились с кодом 0.**

## Дополнительный анализ тестов

Следующие запуски сохраняют все замечания и исходные коды возврата. Это диагностический анализ тестов, а не обязательный барьер для src. Причины срабатываний разобраны в аналитическом отчёте.

## Дополнительно: vulture tests

Команда: `'/home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python' -m vulture tests`

Код возврата: **3**

````text
tests/ru/hse/client/TestServerClientSystem.py:25: unused method 'server_for_tests' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:23: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:42: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:74: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:98: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:129: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:130: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:152: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:153: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:179: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:180: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:310: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:311: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:38: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:69: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:109: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:135: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:136: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:167: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:216: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:246: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:24: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:55: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:80: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:83: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:86: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:110: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:141: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:199: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:202: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:230: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:233: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:261: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:264: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:25: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:26: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:46: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:47: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:48: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:79: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:80: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:107: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:108: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:128: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:129: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:130: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:151: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:152: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:153: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:181: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:182: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:183: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:184: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:185: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:218: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:219: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:248: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:252: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:253: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:254: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:281: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:282: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:308: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:309: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:310: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:333: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:334: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:335: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:337: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:361: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:362: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:363: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:390: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:391: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:392: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:393: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:394: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:425: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:426: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:458: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:462: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:463: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:464: unused attribute 'return_value' (60% confidence)
tests/test_manager_regression.py:17: unused attribute 'return_value' (60% confidence)
tests/test_manager_regression.py:28: unused attribute 'return_value' (60% confidence)
tests/test_manager_regression.py:29: unused attribute 'return_value' (60% confidence)
tests/test_manager_regression.py:54: unused attribute 'return_value' (60% confidence)
tests/test_manager_regression.py:66: unused attribute 'return_value' (60% confidence)
tests/test_manager_regression.py:78: unused attribute 'return_value' (60% confidence)
tests/test_manager_regression.py:79: unused attribute 'return_value' (60% confidence)

````

## Дополнительно: bandit tests

Команда: `'/home/kira/Рабочий стол/transformer/Task6_solution/.venv/bin/python' -m bandit -r tests`

Код возврата: **1**

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.3
Run started:2026-12-05 13:29:45.901510

Test results:
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: tests/ru/hse/client/TestServerClientSystem.py:5:0
4	import pytest
5	from subprocess import Popen, PIPE, STDOUT, TimeoutExpired
6	import shutil

--------------------------------------------------
>> Issue: [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b603_subprocess_without_shell_equals_true.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:40:22
39	        with (server_dir / "server.log").open("w", encoding="utf-8") as log:
40	            process = Popen(
41	                [java, "-jar", jar_path.name],
42	                cwd=str(server_dir),
43	                stdin=PIPE,
44	                stdout=log,
45	                stderr=STDOUT,
46	                text=True,
47	            )
48	            try:

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:86:8
85	        # assert
86	        assert account is not None
87	        assert account.active_session is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:87:8
86	        assert account is not None
87	        assert account.active_session is not None
88	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:102:8
101	        # assert
102	        assert account is not None
103	        assert account.active_session is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:103:8
102	        assert account is not None
103	        assert account.active_session is not None
104	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:19:27
18	        correct_login = "user"
19	        correct_password = "somePassword"
20	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:32:8
31	        #assert
32	        assert account is not None, "Account is null after succeed login"
33	        assert account.active_session == correct_session, "Account session is incorrect"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:33:8
32	        assert account is not None, "Account is null after succeed login"
33	        assert account.active_session == correct_session, "Account session is incorrect"
34	        assert len(account_manager.get_exceptions()) == 0, "Exceptions should be empty after successful login"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:34:8
33	        assert account.active_session == correct_session, "Account session is incorrect"
34	        assert len(account_manager.get_exceptions()) == 0, "Exceptions should be empty after successful login"
35	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:39:29
38	        correct_login = "user"
39	        incorrect_password = "wrongPassword"  # Исправлено: должно отличаться от корректного пароля в коде Java (в оригинале оба были somePassword)
40	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:57:8
56	        #assert
57	        assert account is None, "Account is not null after login with invalid credentials"
58	        assert len(exceptions) == 1, "AccountManager contains 0 or >1 exceptions after incorrect credentials login"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:58:8
57	        assert account is None, "Account is not null after login with invalid credentials"
58	        assert len(exceptions) == 1, "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
59	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:62:12
61	            response = exc.response
62	            assert response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD, "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
63	            assert response.body is None, "Response body is not null after incorrect credentials call of login"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:63:12
62	            assert response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD, "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
63	            assert response.body is None, "Response body is not null after incorrect credentials call of login"
64	        else:

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:70:29
69	        correct_login = "user"
70	        incorrect_password = "somePassword"
71	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:85:8
84	        # Asserts
85	        assert account is None, "Account не должен быть создан при уже существующей авторизации"
86	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:86:8
85	        assert account is None, "Account не должен быть создан при уже существующей авторизации"
86	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
87	        assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:87:8
86	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
87	        assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"
88	        assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:88:8
87	        assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"
88	        assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"
89	        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Неверный код ошибки ALREADY_LOGGED"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:89:8
88	        assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"
89	        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Неверный код ошибки ALREADY_LOGGED"
90	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:94:29
93	        correct_login = "user"
94	        incorrect_password = "somePassword"
95	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:112:8
111	        # Asserts аналогичны предыдущему тесту с поправкой на локальный кеш:
112	        assert account is None, "Account is not null after already logged state from local cache for login"
113	        assert len(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:113:8
112	        assert account is None, "Account is not null after already logged state from local cache for login"
113	        assert len(
114	            exceptions) == 1, "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
115	        assert isinstance(exc,

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:115:8
114	            exceptions) == 1, "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
115	        assert isinstance(exc,
116	                          OperationException), "Response is null after already logged state from local cache for login"
117	        assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:117:8
116	                          OperationException), "Response is null after already logged state from local cache for login"
117	        assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"
118	        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Response code is not ALREADY LOGGED after already logged state from local cache for login"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:118:8
117	        assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"
118	        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Response code is not ALREADY LOGGED after already logged state from local cache for login"
119	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:125:27
124	        correct_login = "user"
125	        correct_password = "somePassword"
126	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:140:8
139	        # assert
140	        assert logout_result is True, "False returned after succeed call of logout on correct state and credentials"
141	        assert len(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:141:8
140	        assert logout_result is True, "False returned after succeed call of logout on correct state and credentials"
141	        assert len(
142	            account_manager.get_exceptions()) == 0, "Exceptions happens during succeed call of logout on correct state and credentials"
143	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:148:27
147	        correct_login = "user"
148	        correct_password = "somePassword"
149	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:164:8
163	        # assert
164	        assert logout_result is False, "Logout result is true for not_logged code from remote server during logout"
165	        assert len(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:165:8
164	        assert logout_result is False, "Logout result is true for not_logged code from remote server during logout"
165	        assert len(
166	            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for not_logged code from remote server during logout"
167	        assert exc.response is not None, "Response is null for not_logged code from remote server during logout"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:167:8
166	            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for not_logged code from remote server during logout"
167	        assert exc.response is not None, "Response is null for not_logged code from remote server during logout"
168	        assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:168:8
167	        assert exc.response is not None, "Response is null for not_logged code from remote server during logout"
168	        assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"
169	        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED not_logged code from remote server during logout"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:169:8
168	        assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"
169	        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED not_logged code from remote server during logout"
170	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:175:27
174	        correct_login = "user"
175	        correct_password = "somePassword"
176	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:192:8
191	        # assert
192	        assert logout_result is False, "Logout result is true for logout call with no account in cache"
193	        assert len(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:193:8
192	        assert logout_result is False, "Logout result is true for logout call with no account in cache"
193	        assert len(
194	            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for logout call with no account in cache"
195	        assert exc.response is not None, "Response is null for logout call with no account in cache"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:195:8
194	            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for logout call with no account in cache"
195	        assert exc.response is not None, "Response is null for logout call with no account in cache"
196	        assert exc.response.body is None, "Response body is not null for logout call with no account in cache"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:196:8
195	        assert exc.response is not None, "Response is null for logout call with no account in cache"
196	        assert exc.response.body is None, "Response body is not null for logout call with no account in cache"
197	        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED for logout call with no account in cache"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:197:8
196	        assert exc.response.body is None, "Response body is not null for logout call with no account in cache"
197	        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED for logout call with no account in cache"
198	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:208:8
207	        exc = excinfo.value
208	        assert exc is not None, "Exception is null after account manager init with first null argument"
209	        assert exc.response is not None, "Exception response is null after account manager init with first null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:209:8
208	        assert exc is not None, "Exception is null after account manager init with first null argument"
209	        assert exc.response is not None, "Exception response is null after account manager init with first null argument"
210	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:210:8
209	        assert exc.response is not None, "Exception response is null after account manager init with first null argument"
210	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
211	            "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
212	        assert exc.response.body is None, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:212:8
211	            "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
212	        assert exc.response.body is None, \
213	            "Exception response body is not null after account manager init with first null argument"
214	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:223:8
222	        exc = excinfo.value
223	        assert exc is not None, "Exception is null after account manager init with second null argument"
224	        assert exc.response is not None, "Exception response is null after account manager init with second null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:224:8
223	        assert exc is not None, "Exception is null after account manager init with second null argument"
224	        assert exc.response is not None, "Exception response is null after account manager init with second null argument"
225	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:225:8
224	        assert exc.response is not None, "Exception response is null after account manager init with second null argument"
225	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
226	            "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
227	        assert exc.response.body is None, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:227:8
226	            "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
227	        assert exc.response.body is None, \
228	            "Exception response body is not null after account manager init with second null argument"
229	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:238:8
237	        exc = excinfo.value
238	        assert exc is not None, "Exception is null after account manager init with both null arguments"
239	        assert exc.response is not None, "Exception response is null after account manager init with both null arguments"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:239:8
238	        assert exc is not None, "Exception is null after account manager init with both null arguments"
239	        assert exc.response is not None, "Exception response is null after account manager init with both null arguments"
240	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:240:8
239	        assert exc.response is not None, "Exception response is null after account manager init with both null arguments"
240	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
241	            "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
242	        assert exc.response.body is None, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:242:8
241	            "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
242	        assert exc.response.body is None, \
243	            "Exception response body is not null after account manager init with both null arguments"
244	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:257:8
256	        # Assert
257	        assert account is None, "Account is not null after login call with first null argument"
258	        assert len(exceptions) == 1, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:258:8
257	        assert account is None, "Account is not null after login call with first null argument"
258	        assert len(exceptions) == 1, \
259	            "There are 0 or >1 exceptions after login call with first null argument"
260	        assert exc.response is not None, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:260:8
259	            "There are 0 or >1 exceptions after login call with first null argument"
260	        assert exc.response is not None, \
261	            "Exception response is null after login call with first null argument"
262	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:262:8
261	            "Exception response is null after login call with first null argument"
262	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
263	            "Exception response code is not NULL ARGUMENT after login call with first null argument"
264	        assert exc.response.body is None, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:264:8
263	            "Exception response code is not NULL ARGUMENT after login call with first null argument"
264	        assert exc.response.body is None, \
265	            "Exception response body is not null after login call with first null argument"
266	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:278:8
277	        # assert
278	        assert account is None, "Account is not null after login call with second null argument"
279	        assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:279:8
278	        assert account is None, "Account is not null after login call with second null argument"
279	        assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"
280	        assert exc.response is not None, "Exception response is null after login call with second null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:280:8
279	        assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"
280	        assert exc.response is not None, "Exception response is null after login call with second null argument"
281	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:281:8
280	        assert exc.response is not None, "Exception response is null after login call with second null argument"
281	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"
282	        assert exc.response.body is None, "Exception response body is not null after login call with second null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:282:8
281	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"
282	        assert exc.response.body is None, "Exception response body is not null after login call with second null argument"
283	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:295:8
294	        # assert
295	        assert not logout_result, "Logout result is true after logout call with null argument"
296	        assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:296:8
295	        assert not logout_result, "Logout result is true after logout call with null argument"
296	        assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"
297	        assert exc.response is not None, "Exception response is null after logout call with null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:297:8
296	        assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"
297	        assert exc.response is not None, "Exception response is null after logout call with null argument"
298	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:298:8
297	        assert exc.response is not None, "Exception response is null after logout call with null argument"
298	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"
299	        assert exc.response.body is None, "Exception response body is not null after logout call with null argument"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:299:8
298	        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"
299	        assert exc.response.body is None, "Exception response body is not null after logout call with null argument"
300	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:305:27
304	        correct_login = "user"
305	        correct_password = "somePassword"
306	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:324:8
323	        # assert
324	        assert not logout_result, "logout result is true for logout call with server answer INCORRECT SESSION"
325	        assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:325:8
324	        assert not logout_result, "logout result is true for logout call with server answer INCORRECT SESSION"
325	        assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
326	        assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:326:8
325	        assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
326	        assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"
327	        assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:327:8
326	        assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"
327	        assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
328	        assert exc.response.body is None, "Exception response body is not null for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:328:8
327	        assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
328	        assert exc.response.body is None, "Exception response body is not null for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:27:8
26	        #assert
27	        assert response is not None, "Deposit function return is null for connection error"
28	        assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:28:8
27	        assert response is not None, "Deposit function return is null for connection error"
28	        assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"
29	        assert response.body is None, "Body should be null for connection error"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:29:8
28	        assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"
29	        assert response.body is None, "Body should be null for connection error"
30	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:49:8
48	        #assert
49	        assert response is not None, "Response is null for correct deposit"
50	        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:50:8
49	        assert response is not None, "Response is null for correct deposit"
50	        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"
51	        assert response.body is not None, "Response data field is null for correct deposit"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:51:8
50	        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"
51	        assert response.body is not None, "Response data field is null for correct deposit"
52	        assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:52:8
51	        assert response.body is not None, "Response data field is null for correct deposit"
52	        assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"
53	        assert math.isclose(response.body, delta_correct,

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:53:8
52	        assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"
53	        assert math.isclose(response.body, delta_correct,
54	                            rel_tol=1e-3), "Returned balance after correct deposit is not equal to value added by deposit"
55	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:81:8
80	        code_message = OperationResponse.code_to_error_message(exception_code)
81	        assert response is not None, f"Response is null on deposit with system code({code_message})"
82	        assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:82:8
81	        assert response is not None, f"Response is null on deposit with system code({code_message})"
82	        assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"
83	        assert response.body is None, f"Reponse data field is not null for server code where it needs to be so({code_message})"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:83:8
82	        assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"
83	        assert response.body is None, f"Reponse data field is not null for server code where it needs to be so({code_message})"
84	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:97:8
96	        #assert
97	        assert response is not None, "Response is not null for withdraw on not connected account"
98	        assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:98:8
97	        assert response is not None, "Response is not null for withdraw on not connected account"
98	        assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"
99	        assert response.body is None, "Response code is not null for withdraw on not connected account"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:99:8
98	        assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"
99	        assert response.body is None, "Response code is not null for withdraw on not connected account"
100	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:120:8
119	        # Assert
120	        assert response is not None, "Response is null for too-much call on withdraw"
121	        assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:121:8
120	        assert response is not None, "Response is null for too-much call on withdraw"
121	        assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"
122	        assert math.isclose(response.body, init_balance,

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:122:8
121	        assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"
122	        assert math.isclose(response.body, init_balance,
123	                            rel_tol=1e-3), "Response data is not a start balance for NO_MONEY on too-much withdraw"
124	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:148:8
147	        #assert
148	        assert response is not None, "Response is null for correct withdraw"
149	        assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:149:8
148	        assert response is not None, "Response is null for correct withdraw"
149	        assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"
150	        assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:150:8
149	        assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"
150	        assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"
151	        assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:151:8
150	        assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"
151	        assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"
152	        assert math.isclose(response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3), \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:152:8
151	        assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"
152	        assert math.isclose(response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3), \
153	            "Withdraw result is not equal to deposit-withdraw for correct withdraw"
154	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:178:8
177	        #assert
178	        assert response is not None, (
179	            f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
180	        )
181	        assert response.code == exception_code, (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:181:8
180	        )
181	        assert response.code == exception_code, (
182	            f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
183	        )
184	        assert response.body is None, (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:184:8
183	        )
184	        assert response.body is None, (
185	            f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
186	        )
187	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:199:8
198	        #assert
199	        assert response is not None, (
200	            "Response is null for getBalance on not connected account"
201	        )
202	        assert response.code == OperationResponse.CONNECTION_ERROR, (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:202:8
201	        )
202	        assert response.code == OperationResponse.CONNECTION_ERROR, (
203	            "Expected CONNECTION_ERROR but got Connection error in getBalance test"
204	        )
205	        assert response.body is None, (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:205:8
204	        )
205	        assert response.body is None, (
206	            "Response data body should be None when no dataSource initialized"
207	        )
208	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:226:8
225	
226	        assert response is not None, "Response is null for correct getBalance"
227	        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:227:8
226	        assert response is not None, "Response is null for correct getBalance"
227	        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"
228	        assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:228:8
227	        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"
228	        assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"
229	        assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:229:8
228	        assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"
229	        assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"
230	        assert math.isclose(response.body, init_balance,

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:230:8
229	        assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"
230	        assert math.isclose(response.body, init_balance,
231	                            rel_tol=1e-3), "Response data is not equal to balance according to correct getBalance"
232	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:257:8
256	        #assert
257	        assert response is not None, f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
258	        assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:258:8
257	        assert response is not None, f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
258	        assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
259	        assert response.body is None, f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:259:8
258	        assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
259	        assert response.body is None, f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
260	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:269:8
268	        #assert
269	        assert correct_login == account.get_login(), "account login is not equal to passed throw constructor"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:20:27
19	        correct_login = "someLogin"
20	        correct_password = "somePassword"
21	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:35:8
34	        # assert
35	        assert account is not None, "Account is null after succeed login"
36	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:36:8
35	        assert account is not None, "Account is null after succeed login"
36	        assert (
37	            account.active_session == session_id
38	        ), "Active session incorrect after correct login"
39	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:51:27
50	        correct_login = "someLogin"
51	        correct_password = "somePassword"
52	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:69:8
68	        # assert
69	        assert (
70	            excinfo.value.response.code == exception_code
71	        ), "Exception code is not relevant to server answer"
72	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:76:27
75	        correct_login = "someLogin"
76	        correct_password = "somePassword"
77	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:99:8
98	        # assert
99	        assert (
100	            a is not None
101	        ), "Login - logout - login sequence needs to be succeed but it is not"
102	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:106:27
105	        correct_login = "someLogin"
106	        correct_password = "somePassword"
107	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:129:8
128	        exc = excinfo.value
129	        assert (
130	            exc.response.code == OperationResponse.ALREADY_LOGGED
131	        ), "Logout failed after succeed local login"
132	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:137:27
136	        correct_login = "someLogin"
137	        correct_password = "somePassword"
138	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:159:8
158	        # assert
159	        assert (
160	            exc is not None
161	        ), "server returned not logged logout is not resulted by non-empty exeption"
162	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:162:8
161	        ), "server returned not logged logout is not resulted by non-empty exeption"
162	        assert (
163	            exc.response is not None
164	        ), "server returned not logged logout causes null response"
165	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:165:8
164	        ), "server returned not logged logout causes null response"
165	        assert (
166	            exc.response.code == OperationResponse.NOT_LOGGED
167	        ), "server returned not logged logout causes non NOT LOGGER return code"
168	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:184:8
183	        exc = exc_info.value
184	        assert (
185	            exc is not None
186	        ), "not logged logout is not resulted by non-empty exeption"
187	        assert exc.response is not None, "not logged logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:187:8
186	        ), "not logged logout is not resulted by non-empty exeption"
187	        assert exc.response is not None, "not logged logout causes null response"
188	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:188:8
187	        assert exc.response is not None, "not logged logout causes null response"
188	        assert (
189	            exc.response.code == OperationResponse.NOT_LOGGED
190	        ), "not logged logout causes non NOT LOGGER return code"
191	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:195:27
194	        correct_login = "someLogin"
195	        correct_password = "somePassword"
196	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:214:8
213	        # assert
214	        assert result is True, "Logout not succeed but it tends to be so"
215	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:226:27
225	        correct_login = "someLogin"
226	        correct_password = "somePassword"
227	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:247:8
246	        exc = exc_info.value
247	        assert (
248	            exc.response is not None
249	        ), "Exception responce object is null after incorrect login"
250	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:250:8
249	        ), "Exception responce object is null after incorrect login"
250	        assert (
251	            exc.response.code == exception_code
252	        ), "Exception code is not relevant to server answer"
253	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:257:27
256	        correct_login = "someLogin"
257	        correct_password = "somePassword"
258	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:281:8
280	        # assert
281	        assert (
282	            exc is not None
283	        ), "second attempt logout is not resulted by non-empty exeption"
284	        assert exc.response is not None, "second attempt logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:284:8
283	        ), "second attempt logout is not resulted by non-empty exeption"
284	        assert exc.response is not None, "second attempt logout causes null response"
285	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:285:8
284	        assert exc.response is not None, "second attempt logout causes null response"
285	        assert (
286	            exc.response.code == OperationResponse.NOT_LOGGED
287	        ), "second attempt logout causes non NOT LOGGER return code"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:20:27
19	        correct_login = "someLogin"
20	        correct_password = "somePassword"
21	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:36:8
35	        #assert (сохраняем оригинальный текст)
36	        assert start_balance == ret_balance, "Start balance not equal to expected one"
37	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:41:27
40	        correct_login = "someLogin"
41	        correct_password = "somePassword"
42	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:63:8
62	        #assert (сохраняем оригинальный текст)
63	        assert exc.response is not None, "Exception responce is null during incorrect getBalance"
64	        assert exc.response.code == OperationResponse.NOT_LOGGED, "Exception code is not relevant to server answer during incorrect getBalance"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:64:8
63	        assert exc.response is not None, "Exception responce is null during incorrect getBalance"
64	        assert exc.response.code == OperationResponse.NOT_LOGGED, "Exception code is not relevant to server answer during incorrect getBalance"
65	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:74:27
73	        correct_login = "someLogin"
74	        correct_password = "somePassword"
75	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:96:8
95	            exception_code)  # сохраняем оригинальное имя метода codeToErrorMessage как есть
96	        assert exc.response is not None, f"Exception responce is null during exceptio({error_message}) on getBalance"
97	        assert exc.response.code == exception_code, f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:97:8
96	        assert exc.response is not None, f"Exception responce is null during exceptio({error_message}) on getBalance"
97	        assert exc.response.code == exception_code, f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
98	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:102:27
101	        correct_login = "someLogin"
102	        correct_password = "somePassword"
103	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:118:8
117	        #assert
118	        assert ret_balance == delta_correct_deposit, "returned balance after correct deposit not equal to expected one"
119	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:123:27
122	        correct_login = "someLogin"
123	        correct_password = "somePassword"
124	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:141:8
140	        #assert
141	        assert ret_balance == delta_correct_deposit, "getBalance after correct deposit not equal to expected one"
142	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:146:27
145	        correct_login = "someLogin"
146	        correct_password = "somePassword"
147	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:168:8
167	        #assert
168	        assert exc.response is not None, "Exception responce is null for exception on incorrect deposit"
169	        assert exc.response.code == OperationResponse.NOT_LOGGED, (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:169:8
168	        assert exc.response is not None, "Exception responce is null for exception on incorrect deposit"
169	        assert exc.response.code == OperationResponse.NOT_LOGGED, (
170	            "Exception code is not relevant to server answer for exception on incorrect deposit")
171	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:175:27
174	        correct_login = "someLogin"
175	        correct_password = "somePassword"
176	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:203:8
202	        # assert
203	        assert start_balance == balance_after, "After not logged deposit balance was changed"
204	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:213:27
212	        correct_login = "someLogin"
213	        correct_password = "somePassword"
214	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:232:8
231	        # assert
232	        assert exception_code == exc.response.code, "Exception code is not relevant to server answer"
233	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:242:27
241	        correct_login = "someLogin"
242	        correct_password = "somePassword"
243	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:270:8
269	        # assert
270	        assert start_balance == balance_after_deposit, "After unsucceed not logged deposit balance was changed"
271	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:275:27
274	        correct_login = "someLogin"
275	        correct_password = "somePassword"
276	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:295:8
294	        # assert
295	        assert exception.response is not None, "Response is null for no-money call of withdraw"
296	        assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:296:8
295	        assert exception.response is not None, "Response is null for no-money call of withdraw"
296	        assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"
297	        assert exception.response.body == initial_balance, "Response body does not contain initial balance for no-money call of withdraw"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:297:8
296	        assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"
297	        assert exception.response.body == initial_balance, "Response body does not contain initial balance for no-money call of withdraw"
298	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:302:27
301	        correct_login = "someLogin"
302	        correct_password = "somePassword"
303	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:322:8
321	        # assert
322	        assert actual_balance == deposit_amount - withdraw_amount, "Incorrect balance after successful withdraw"
323	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:327:27
326	        correct_login = "someLogin"
327	        correct_password = "somePassword"
328	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:350:8
349	        #assert (сохранён оригинальный assert-текст)
350	        assert ret_balance == (
351	                    delta_deposit - delta_withdraw), "getBalance after correct withdraw not equal to expected one"
352	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:356:27
355	        correct_login = "someLogin"
356	        correct_password = "somePassword"
357	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:377:8
376	        #assert
377	        assert exc.response is not None, "Exception responce is null after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
378	        assert exc.response.code == OperationResponse.NOT_LOGGED, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:378:8
377	        assert exc.response is not None, "Exception responce is null after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
378	        assert exc.response.code == OperationResponse.NOT_LOGGED, \
379	            "Exception code is not relevant to server answer after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
380	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:384:27
383	        correct_login = "someLogin"
384	        correct_password = "somePassword"
385	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:410:8
409	        #assert
410	        assert balance_after == start_balance, "After not logged withdraw balance was changed"
411	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:420:27
419	        correct_login = "someLogin"
420	        correct_password = "somePassword"
421	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:439:8
438	        # assert
439	        assert exc.response is not None, \
440	            f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
441	        assert exc.response.code == exception_code, \

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:441:8
440	            f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
441	        assert exc.response.code == exception_code, \
442	            f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
443	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:452:27
451	        correct_login = "someLogin"
452	        correct_password = "somePassword"
453	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:480:8
479	        # assert
480	        assert balance_after_withdraw == start_balance, \
481	            "After not logged withdraw the balance was changed"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:19:4
18	    manager = AccountManager(auth, storage)
19	    assert getattr(manager, method)("user", "password") is None
20	    response = manager.get_exceptions()[-1].response

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:21:4
20	    response = manager.get_exceptions()[-1].response
21	    assert response.code == OperationResponse.INCORRECT_RESPONSE
22	    assert response.body is original

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:22:4
21	    assert response.code == OperationResponse.INCORRECT_RESPONSE
22	    assert response.body is original
23	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:32:4
31	    account = manager.login("user", "password")
32	    assert manager.logout(account) is False
33	    assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:33:4
32	    assert manager.logout(account) is False
33	    assert (
34	        manager.get_exceptions()[-1].response.code
35	        == OperationResponse.INCORRECT_RESPONSE
36	    )
37	    assert manager.active_accounts["user"] is account

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:37:4
36	    )
37	    assert manager.active_accounts["user"] is account
38	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:47:4
46	    snapshot.clear()
47	    assert len(manager.get_exceptions()) == 1
48	    assert AccountManager.get_encoded_password("") is None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:48:4
47	    assert len(manager.get_exceptions()) == 1
48	    assert AccountManager.get_encoded_password("") is None
49	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:56:4
55	    manager = AccountManager(auth, create_autospec(IAccountDataSource))
56	    assert manager.login("user", "password") is None
57	    assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:57:4
56	    assert manager.login("user", "password") is None
57	    assert (
58	        manager.get_exceptions()[-1].response.code
59	        == OperationResponse.INCORRECT_RESPONSE
60	    )
61	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:71:4
70	    response = account.withdraw(1.0)
71	    assert response.code == OperationResponse.INCORRECT_RESPONSE
72	    assert response.body is original

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:72:4
71	    assert response.code == OperationResponse.INCORRECT_RESPONSE
72	    assert response.body is original
73	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:82:4
81	    account = getattr(manager, method)("user", "password")
82	    assert account is not None
83	    assert account.active_session == 0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:83:4
82	    assert account is not None
83	    assert account.active_session == 0
84	    assert manager.logout(account) is True

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_manager_regression.py:84:4
83	    assert account.active_session == 0
84	    assert manager.logout(account) is True
85	    auth.logout.assert_called_once_with("user", 0)

--------------------------------------------------
>> Issue: [B403:blacklist] Consider possible security implications associated with pickletools module.
   Severity: Low   Confidence: High
   CWE: CWE-502 (https://cwe.mitre.org/data/definitions/502.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/blacklists/blacklist_imports.html#b403-import-pickle
   Location: tests/test_protocol_regression.py:2:0
1	import base64
2	import pickletools
3	import subprocess

--------------------------------------------------
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: tests/test_protocol_regression.py:3:0
2	import pickletools
3	import subprocess
4	from unittest.mock import Mock, patch

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:15:4
14	    response = OperationResponse(0, "hello|world")
15	    assert str(response) == "SUCCEED[hello|world]"
16	    parsed = OperationResponse.from_string(response.to_result_string())

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:17:4
16	    parsed = OperationResponse.from_string(response.to_result_string())
17	    assert (parsed.code, parsed.body) == (0, "hello|world")
18	    nested = OperationResponse(4, response)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:20:4
19	    parsed_nested = OperationResponse.from_string(nested.to_result_string())
20	    assert parsed_nested.code == 4
21	    assert parsed_nested.body.body == "hello|world"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:21:4
20	    assert parsed_nested.code == 4
21	    assert parsed_nested.body.body == "hello|world"
22	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:27:4
26	    response = OperationResponse.from_string(value)
27	    assert response.code == OperationResponse.UNDEFINED_ERROR
28	    assert response.body == value

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:28:4
27	    assert response.code == OperationResponse.UNDEFINED_ERROR
28	    assert response.body == value
29	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:38:4
37	    response = OperationResponse.from_string(f"0|2|{payload}")
38	    assert response.code == OperationResponse.SUCCEED
39	    assert response.body == 42

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:39:4
38	    assert response.code == OperationResponse.SUCCEED
39	    assert response.body == 42
40	    assert isinstance(response.body, int)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:40:4
39	    assert response.body == 42
40	    assert isinstance(response.body, int)
41	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:46:4
45	    prefix, payload = wire.rsplit("|", 1)
46	    assert prefix == "0|2"
47	    # Inspect opcodes without executing pickle.loads on external data.

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:49:4
48	    operations = list(pickletools.genops(base64.b64decode(payload)))
49	    assert operations[-1][0].name == "STOP"
50	    assert any(op.name == "BININT1" and value == 42 for op, value, _ in operations)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:50:4
49	    assert operations[-1][0].name == "STOP"
50	    assert any(op.name == "BININT1" and value == 42 for op, value, _ in operations)
51	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:57:4
56	        result = ApiClient("https://example.test").deposit("user", 42, 3.5)
57	    assert result.body == "ok"
58	    assert post.call_args.kwargs["timeout"] == 10

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:58:4
57	    assert result.body == "ok"
58	    assert post.call_args.kwargs["timeout"] == 10
59	    assert post.call_args.kwargs.get("verify", True) is True

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:59:4
58	    assert post.call_args.kwargs["timeout"] == 10
59	    assert post.call_args.kwargs.get("verify", True) is True
60	    assert post.call_args.kwargs["json"] == {

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:60:4
59	    assert post.call_args.kwargs.get("verify", True) is True
60	    assert post.call_args.kwargs["json"] == {
61	        "login": "user",
62	        "session": 42,
63	        "amount": 3.5,
64	    }
65	    response.raise_for_status.assert_called_once()

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:78:4
77	        response = ApiClient("https://example.test").register("user", "secret")
78	    assert response.code == code
79	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:87:8
86	    ):
87	        assert ApiClient("https://example.test").ping(host, 1) is False
88	    run.assert_not_called()

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:99:8
98	    ):
99	        assert ApiClient("https://example.test").ping("example.test", 2) is True
100	    assert run.call_count == 2

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:100:4
99	        assert ApiClient("https://example.test").ping("example.test", 2) is True
100	    assert run.call_count == 2
101	    assert run.call_args.args[0] == [

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:101:4
100	    assert run.call_count == 2
101	    assert run.call_args.args[0] == [
102	        "/usr/bin/ping",
103	        "-c",
104	        "1",
105	        "-W",
106	        "2",
107	        "--",
108	        "example.test",
109	    ]
110	    assert run.call_args.kwargs.get("shell", False) is False

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:110:4
109	    ]
110	    assert run.call_args.kwargs.get("shell", False) is False
111	    assert run.call_args.kwargs["timeout"] == 3

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:111:4
110	    assert run.call_args.kwargs.get("shell", False) is False
111	    assert run.call_args.kwargs["timeout"] == 3
112	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:117:8
116	    with patch("ru.hse.client.ApiClient.shutil.which", return_value=None):
117	        assert client.ping("example.test", 1) is False
118	    with (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: tests/test_protocol_regression.py:125:8
124	    ):
125	        assert client.ping("example.test", 1) is False

--------------------------------------------------

Code scanned:
	Total lines of code: 1136
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 218
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 32
		High: 186
Files skipped (0):

````

Итоговый код обязательного запуска: **0**.
