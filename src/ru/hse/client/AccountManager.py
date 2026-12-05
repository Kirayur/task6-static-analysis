from collections import deque
from threading import Lock
from typing import Any, Optional

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse


class AccountManager:
    def __init__(
        self, serv: IAuthorizationSource, server_accounts_data: IAccountDataSource
    ):
        self.server_auth_data: Optional[IAuthorizationSource] = None
        self.server_accounts_data: Optional[IAccountDataSource] = None
        self.exceptions_list: deque[OperationException] = deque()
        self.accounts_lock = Lock()
        self.exceptions_lock = Lock()
        self.active_accounts: dict[str, Account] = {}
        self.init(serv, server_accounts_data)

    @staticmethod
    def get_encoded_password(password: Optional[str] = None) -> Optional[str]:
        return f"encoded_{password}" if password else None

    def init(self, auth_source: IAuthorizationSource, data_source: IAccountDataSource):
        if self.server_auth_data or self.server_accounts_data:
            raise OperationException(
                OperationResponse(OperationResponse.ALREADY_INITIATED)
            )
        if not auth_source or not data_source:
            raise OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
        self.server_auth_data = auth_source
        self.server_accounts_data = data_source

    def _record_error(self, code: int, body: Any = None) -> None:
        self.register_exception(OperationException(OperationResponse(code, body)))

    def _authenticate(
        self, login: str, password: str, registering: bool
    ) -> Optional[Account]:
        if not login or not password:
            self._record_error(OperationResponse.NULL_ARGUMENT)
            return None
        with self.accounts_lock:
            active = self.active_accounts.get(login)
            if active is not None:
                self._already_active(active, registering)
                return None
            response = self._request_account(login, password, registering)
            return self._finish_authentication(login, response, registering)

    def _already_active(self, account: Account, registering: bool) -> None:
        code = (
            OperationResponse.ALREADY_INITIATED
            if registering
            else OperationResponse.ALREADY_LOGGED
        )
        body = None if registering else account.active_session
        self._record_error(code, body)

    def _request_account(
        self, login: str, password: str, registering: bool
    ) -> OperationResponse:
        encoded = self.get_encoded_password(password)
        if encoded is None:
            return OperationResponse(OperationResponse.NULL_ARGUMENT)
        if registering:
            return self.call_register(login, encoded)
        return self.call_login(login, encoded)

    def _finish_authentication(
        self, login: str, response: OperationResponse, registering: bool
    ) -> Optional[Account]:
        if response.code == OperationResponse.SUCCEED and isinstance(
            response.body, Account
        ):
            self.active_accounts[login] = response.body
            return response.body
        allowed = {
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
            OperationResponse.INCORRECT_RESPONSE,
            OperationResponse.ALREADY_LOGGED,
        }
        if not registering:
            allowed.add(OperationResponse.NO_USER_INCORRECT_PASSWORD)
        self._record_response_error(response, allowed)
        return None

    def _record_response_error(
        self, response: OperationResponse, allowed: set[int]
    ) -> None:
        if response.code in allowed:
            self.register_exception(OperationException(response))
        else:
            self._record_error(OperationResponse.INCORRECT_RESPONSE, response)

    def register(self, login: str, password: str) -> Optional[Account]:
        return self._authenticate(login, password, True)

    def login(self, login: str, password: str) -> Optional[Account]:
        return self._authenticate(login, password, False)

    def _auth_source(self) -> IAuthorizationSource:
        if self.server_auth_data is None:
            raise OperationException(OperationResponse.CONNECTION_ERROR_RESPONSE)
        return self.server_auth_data

    def _account_response(
        self,
        login: str,
        response: OperationResponse,
        allowed: set[int],
    ) -> OperationResponse:
        if response.code != OperationResponse.SUCCEED:
            if response.code in allowed:
                return response
            return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
        session = response.body
        if not isinstance(session, int) or isinstance(session, bool):
            return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
        account = Account(login)
        account.active_session = session
        account.init_data_storage(self.server_accounts_data)
        return OperationResponse(OperationResponse.SUCCEED, account)

    def call_register(self, login: str, password: str) -> OperationResponse:
        response = self._auth_source().register(login, password)
        return self._account_response(
            login,
            response,
            {
                OperationResponse.CONNECTION_ERROR,
                OperationResponse.UNDEFINED_ERROR,
                OperationResponse.ALREADY_INITIATED,
            },
        )

    def call_login(self, login: str, password: str) -> OperationResponse:
        response = self._auth_source().login(login, password)
        return self._account_response(
            login,
            response,
            {
                OperationResponse.CONNECTION_ERROR,
                OperationResponse.UNDEFINED_ERROR,
                OperationResponse.NO_USER_INCORRECT_PASSWORD,
                OperationResponse.ALREADY_LOGGED,
            },
        )

    def call_logout(self, account: Account) -> OperationResponse:
        session = account.get_active_session()
        if session is None:
            return OperationResponse(OperationResponse.NOT_LOGGED)
        response = self._auth_source().logout(account.get_login(), session)
        if response.code in {
            OperationResponse.SUCCEED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
            OperationResponse.NOT_LOGGED,
            OperationResponse.INCORRECT_SESSION,
        }:
            return response
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def logout(self, account: Optional[Account]) -> bool:
        if account is None or not account.get_login():
            self._record_error(OperationResponse.NULL_ARGUMENT)
            return False
        with self.accounts_lock:
            active = self.active_accounts.get(account.get_login())
            if active is None:
                self._record_error(OperationResponse.NOT_LOGGED)
                return False
            response = self.call_logout(active)
            return self._finish_logout(account.get_login(), response)

    def _finish_logout(self, login: str, response: OperationResponse) -> bool:
        if response.code == OperationResponse.SUCCEED:
            del self.active_accounts[login]
            return True
        self._record_response_error(
            response,
            {
                OperationResponse.CONNECTION_ERROR,
                OperationResponse.UNDEFINED_ERROR,
                OperationResponse.NOT_LOGGED,
                OperationResponse.INCORRECT_SESSION,
                OperationResponse.INCORRECT_RESPONSE,
            },
        )
        return False

    def register_exception(self, exception: OperationException) -> None:
        with self.exceptions_lock:
            self.exceptions_list.append(exception)

    def get_exceptions(self) -> list[OperationException]:
        with self.exceptions_lock:
            return list(self.exceptions_list)
