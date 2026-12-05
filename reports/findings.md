# Реестр фактических диагностик исходного кода

Источник: сохранённые полные логи before_logs. Для подготовленного исходника
исправлены только отступ call_register и имя правила Pyrefly; это обозначено
отдельно в before.md. Все перечисленные ниже замечания получены инструментами.

## Flake8: группы замечаний

| Код | Число | Решение |
| --- | ---: | --- |
| E203 | 1 | Форматирование настоящим Black и согласование max-line-length=88 |
| E225 | 1 | Форматирование настоящим Black и согласование max-line-length=88 |
| E303 | 1 | Форматирование настоящим Black и согласование max-line-length=88 |
| E305 | 1 | Форматирование настоящим Black и согласование max-line-length=88 |
| E501 | 58 | Форматирование настоящим Black и согласование max-line-length=88 |
| F401 | 11 | Удалены неиспользуемые и дублирующие импорты |
| F811 | 1 | Удалены неиспользуемые и дублирующие импорты |
| F821 | 2 | Удалены ошибочные неиспользуемые ветки random/timeout |
| W292 | 7 | Форматирование настоящим Black и согласование max-line-length=88 |
| W293 | 1 | Форматирование настоящим Black и согласование max-line-length=88 |

Полный построчный вывод: [17.log](before_logs/17.log). Исходная ошибка
отступа отдельно зафиксирована в [08.log](before_logs/08.log).

## Pyrefly: каждое из 30 замечаний

| Место исходника | Код | Диагностика | Исправление |
| --- | --- | --- | --- |
| `src/ru/hse/Account.py:15:13` | unknown-name | Could not find name `random` | Удалён неиспользуемый _private_key вместе с ошибочной генерацией |
| `src/ru/hse/Account.py:17:13` | unsupported-operation | Cannot set item in `list[None]` | Удалён неиспользуемый _private_key вместе с ошибочной генерацией |
| `src/ru/hse/OperationResponse.py:103:20` | not-callable | Expected a callable, got `str` | __str__ возвращает sb вместо вызова sb() |
| `src/ru/hse/OperationResponse.py:130:46` | bad-assignment | `OperationResponse` is not assignable to attribute `ACCOUNT_MANAGER_RESPONSE` with type `None` | ClassVar[OperationResponse] вместо вывода типа None |
| `src/ru/hse/OperationResponse.py:131:57` | bad-assignment | `OperationResponse` is not assignable to attribute `NO_USER_INCORRECT_PASSWORD_RESPONSE` with type `None` | ClassVar[OperationResponse] вместо вывода типа None |
| `src/ru/hse/OperationResponse.py:132:46` | bad-assignment | `OperationResponse` is not assignable to attribute `UNDEFINED_ERROR_RESPONSE` with type `None` | ClassVar[OperationResponse] вместо вывода типа None |
| `src/ru/hse/OperationResponse.py:133:41` | bad-assignment | `OperationResponse` is not assignable to attribute `NOT_LOGGED_RESPONSE` with type `None` | ClassVar[OperationResponse] вместо вывода типа None |
| `src/ru/hse/OperationResponse.py:134:48` | bad-assignment | `OperationResponse` is not assignable to attribute `INCORRECT_SESSION_RESPONSE` with type `None` | ClassVar[OperationResponse] вместо вывода типа None |
| `src/ru/hse/OperationResponse.py:135:38` | bad-assignment | `OperationResponse` is not assignable to attribute `SUCCEED_RESPONSE` with type `None` | ClassVar[OperationResponse] вместо вывода типа None |
| `src/ru/hse/OperationResponse.py:136:39` | bad-assignment | `OperationResponse` is not assignable to attribute `NO_MONEY_RESPONSE` with type `None` | ClassVar[OperationResponse] вместо вывода типа None |
| `src/ru/hse/OperationResponse.py:137:45` | bad-assignment | `OperationResponse` is not assignable to attribute `ENCODING_ERROR_RESPONSE` with type `None` | ClassVar[OperationResponse] вместо вывода типа None |
| `src/ru/hse/OperationResponse.py:138:48` | bad-assignment | `OperationResponse` is not assignable to attribute `ALREADY_INITIATED_RESPONSE` with type `None` | ClassVar[OperationResponse] вместо вывода типа None |
| `src/ru/hse/OperationResponse.py:139:45` | bad-assignment | `OperationResponse` is not assignable to attribute `NULL_ARGUMENT_EXCEPTION` with type `None` | ClassVar[OperationResponse] вместо вывода типа None |
| `src/ru/hse/OperationResponse.py:140:47` | bad-assignment | `OperationResponse` is not assignable to attribute `CONNECTION_ERROR_RESPONSE` with type `None` | ClassVar[OperationResponse] вместо вывода типа None |
| `src/ru/hse/client/AccountManager.py:52:50` | bad-argument-type | Argument `str \| None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` | Явная проверка Optional перед передачей str/int; сохранение значения в локальной переменной |
| `src/ru/hse/client/AccountManager.py:65:106` | bad-argument-count | Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` | OperationException получает один объект OperationResponse |
| `src/ru/hse/client/AccountManager.py:80:47` | bad-argument-type | Argument `str \| None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` | Явная проверка Optional перед передачей str/int; сохранение значения в локальной переменной |
| `src/ru/hse/client/AccountManager.py:94:106` | bad-argument-count | Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` | OperationException получает один объект OperationResponse |
| `src/ru/hse/client/AccountManager.py:104:42` | bad-assignment | `int` is not assignable to attribute `active_session` with type `None` | active_session явно Optional[int] |
| `src/ru/hse/client/AccountManager.py:124:42` | bad-assignment | `int` is not assignable to attribute `active_session` with type `None` | active_session явно Optional[int] |
| `src/ru/hse/client/AccountManager.py:142:70` | bad-argument-type | Argument `None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` | Явная проверка Optional перед передачей str/int; сохранение значения в локальной переменной |
| `src/ru/hse/client/AccountManager.py:174:63` | missing-argument | Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` | OperationException получает один объект OperationResponse |
| `src/ru/hse/client/AccountManager.py:174:64` | unexpected-keyword | Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` | OperationException получает один объект OperationResponse |
| `src/ru/hse/client/AccountManager.py:174:107` | unexpected-keyword | Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` | OperationException получает один объект OperationResponse |
| `src/ru/hse/client/ApiClient.py:31:16` | unknown-name | Could not find name `timeout` | get_exceptions возвращает list, поддерживающий срез |
| `src/ru/hse/client/ApiClient.py:33:28` | bad-argument-type | Argument `Literal['5']` is not assignable to parameter `seconds` with type `float` in function `time.sleep` | get_exceptions возвращает list, поддерживающий срез |
| `src/ru/hse/client/ApiClient.py:41:9` | bad-param-name-override | Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner | get_exceptions возвращает list, поддерживающий срез |
| `src/ru/hse/client/Client.py:23:19` | bad-index | Cannot index into `Collection[OperationException]` | get_exceptions возвращает list, поддерживающий срез |
| `src/ru/hse/client/Client.py:40:19` | bad-index | Cannot index into `Collection[OperationException]` | get_exceptions возвращает list, поддерживающий срез |
| `src/ru/hse/client/Client.py:58:19` | bad-index | Cannot index into `Collection[OperationException]` | get_exceptions возвращает list, поддерживающий срез |

Исходный pyrefly.toml сначала вызывал отдельную фатальную ошибку:
bad-override-param-name не поддерживается 0.40.0. В сдаваемом конфиге
он заменён на bad-param-name-override=true без выключения проверки.

## Vulture: каждое замечание src

| Место | Замечание | Решение |
| --- | --- | --- |
| `src/ru/hse/Account.py:60` | unreachable code after 'return' (100% confidence) | Реальный неиспользуемый/недостижимый код удалён |
| `src/ru/hse/client/AccountManager.py:1` | unused import 'atexit' (90% confidence) | Реальный неиспользуемый/недостижимый код удалён |
| `src/ru/hse/client/AccountManager.py:5` | unused import 'Dict' (90% confidence) | Реальный неиспользуемый/недостижимый код удалён |
| `src/ru/hse/client/ApiClient.py:1` | unused import 'closing' (90% confidence) | Реальный неиспользуемый/недостижимый код удалён |
| `src/ru/hse/client/ApiClient.py:2` | unused import 'urlencode' (90% confidence) | Реальный неиспользуемый/недостижимый код удалён |
| `src/ru/hse/client/ApiClient.py:93` | unused method 'ping_server' (60% confidence) | Реальный неиспользуемый/недостижимый код удалён |
| `src/ru/hse/client/ApiClient.py:96` | unused method 'ping' (60% confidence) | Публичная точка входа; конкретная ссылка в whitelist |
| `src/ru/hse/client/ApiClient.py:96` | unused variable 'retry_count' (100% confidence) | ApiClient теперь использует число попыток; декларация интерфейса описывает контракт |
| `src/ru/hse/client/Client.py:7` | unused class 'Client' (60% confidence) | Публичная точка входа; конкретная ссылка в whitelist |
| `src/ru/hse/client/Client.py:16` | unused method 'get_account_manager' (60% confidence) | Публичная точка входа; конкретная ссылка в whitelist |
| `src/ru/hse/IAuthorizationSource.py:19` | unused method 'ping' (60% confidence) | Публичная точка входа; конкретная ссылка в whitelist |
| `src/ru/hse/IAuthorizationSource.py:20` | unused variable 'retry_count' (100% confidence) | ApiClient теперь использует число попыток; декларация интерфейса описывает контракт |
| `src/ru/hse/OperationResponse.py:3` | unused import 'Union' (90% confidence) | Реальный неиспользуемый/недостижимый код удалён |
| `src/ru/hse/OperationResponse.py:5` | unused import 'javaobj' (90% confidence) | Реальный неиспользуемый/недостижимый код удалён |
| `src/ru/hse/OperationResponse.py:9` | unused import 'JavaInt' (90% confidence) | Реальный неиспользуемый/недостижимый код удалён |
| `src/ru/hse/OperationResponse.py:28` | unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:29` | unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:30` | unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:33` | unused variable 'SUCCEED_RESPONSE' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:34` | unused variable 'NO_MONEY_RESPONSE' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:35` | unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:36` | unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:37` | unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:70` | unsatisfiable 'if' condition (100% confidence) | Реальный неиспользуемый/недостижимый код удалён |
| `src/ru/hse/OperationResponse.py:114` | unused function 'helper_function' (60% confidence) | Реальный неиспользуемый/недостижимый код удалён |
| `src/ru/hse/OperationResponse.py:117` | unreachable code after 'return' (100% confidence) | Реальный неиспользуемый/недостижимый код удалён |
| `src/ru/hse/OperationResponse.py:130` | unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:131` | unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:132` | unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:135` | unused attribute 'SUCCEED_RESPONSE' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:136` | unused attribute 'NO_MONEY_RESPONSE' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:137` | unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:138` | unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |
| `src/ru/hse/OperationResponse.py:139` | unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence) | Публичная константа сохранена; конкретная ссылка в whitelist |

После рефакторинга добавлена также конкретная ссылка на публичную
INCORRECT_SESSION_RESPONSE, которую src теперь конструирует через общий helper.

## Bandit: каждое замечание src

| Правило | Место | Решение |
| --- | --- | --- |
| B311 | `src/ru/hse/Account.py:15:12` | Удалена неиспользуемая генерация _private_key |
| B403 | `src/ru/hse/OperationResponse.py:2:0` | Только исходящий pickle.dumps; точечное обоснование nosec B403 |
| B107 | `src/ru/hse/client/AccountManager.py:29:4` | Optional[str]=None вместо строкового пароля по умолчанию |
| B101 | `src/ru/hse/client/AccountManager.py:98:8` | Явная _auth_source вместо отключаемых assert |
| B101 | `src/ru/hse/client/AccountManager.py:118:8` | Явная _auth_source вместо отключаемых assert |
| B101 | `src/ru/hse/client/AccountManager.py:139:8` | Явная _auth_source вместо отключаемых assert |
| B404 | `src/ru/hse/client/ApiClient.py:4:0` | subprocess нужен для ICMP ping; точечное обоснование nosec B404 |
| B113 | `src/ru/hse/client/ApiClient.py:25:23` | Единый _post с timeout=10 для всех шести методов |
| B501 | `src/ru/hse/client/ApiClient.py:53:23` | Убрано verify=False, стандартная проверка TLS |
| B113 | `src/ru/hse/client/ApiClient.py:49:23` | Единый _post с timeout=10 для всех шести методов |
| B113 | `src/ru/hse/client/ApiClient.py:69:23` | Единый _post с timeout=10 для всех шести методов |
| B113 | `src/ru/hse/client/ApiClient.py:81:23` | Единый _post с timeout=10 для всех шести методов |
| B602 | `src/ru/hse/client/ApiClient.py:94:15` | shell=True удалён; argv, валидация host, разделитель -- и timeout |
| B602 | `src/ru/hse/client/ApiClient.py:97:15` | shell=True удалён; argv, валидация host, разделитель -- и timeout |
| B113 | `src/ru/hse/client/ApiClient.py:105:23` | Единый _post с timeout=10 для всех шести методов |
| B113 | `src/ru/hse/client/ApiClient.py:125:23` | Единый _post с timeout=10 для всех шести методов |

Сохранённые в итоговом src B403/B404/B603 объяснены в analysis.md;
они локальны, без глобального skips и без фильтра severity.

## Когнитивная сложность

| Метод | До | После |
| --- | ---: | ---: |
| Account.py: withdraw | 11 | 2 |
| Account.py: deposit | 8 | 2 |
| Account.py: get_balance | 9 | 2 |
| OperationResponse.py: from_string | 8 | 4 |

Числа рассчитаны установленной cognitive_complexity 1.3.0, используемой
flake8-cognitive-complexity. Полные значения всех функций: [complexity.json](complexity.json).
Максимум итогового src: 6; превышений порога нет.
