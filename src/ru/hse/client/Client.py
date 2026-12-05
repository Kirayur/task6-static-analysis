from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.AccountManager import AccountManager
from ru.hse.client.ApiClient import ApiClient


class Client:
    def __init__(self, auth_source, data_source):
        if isinstance(auth_source, str) and data_source is None:
            base_api_client = ApiClient(auth_source)
            self.account_manager = AccountManager(base_api_client, base_api_client)
        else:
            self.account_manager = AccountManager(auth_source, data_source)

    # Для тестов только, не использовать в производственном коде
    def get_account_manager(self):
        return self.account_manager

    def _handle_new_errors(self, start: int, raised_codes: set[int]) -> None:
        for error in self.account_manager.get_exceptions()[start:]:
            if error.response.code in raised_codes:
                raise error
            print(error)

    def register(self, login, password):
        start = len(self.account_manager.get_exceptions())
        account = self.account_manager.register(login, password)
        if account is None:
            self._handle_new_errors(
                start,
                {
                    OperationResponse.NULL_ARGUMENT,
                    OperationResponse.ALREADY_INITIATED,
                    OperationResponse.UNDEFINED_ERROR,
                    OperationResponse.CONNECTION_ERROR,
                },
            )
        return account

    def login(self, login, password):
        start = len(self.account_manager.get_exceptions())
        account = self.account_manager.login(login, password)
        if account is None:
            self._handle_new_errors(
                start,
                {
                    OperationResponse.NULL_ARGUMENT,
                    OperationResponse.UNDEFINED_ERROR,
                    OperationResponse.CONNECTION_ERROR,
                    OperationResponse.ALREADY_LOGGED,
                    OperationResponse.NO_USER_INCORRECT_PASSWORD,
                },
            )
        return account

    def logout(self, account):
        start = len(self.account_manager.get_exceptions())
        result = self.account_manager.logout(account)
        if not result:
            self._handle_new_errors(
                start,
                {
                    OperationResponse.UNDEFINED_ERROR,
                    OperationResponse.NULL_ARGUMENT,
                    OperationResponse.NOT_LOGGED,
                    OperationResponse.INCORRECT_SESSION,
                    OperationResponse.CONNECTION_ERROR,
                },
            )
        return result

    @staticmethod
    def get_balance(account):
        response = account.get_balance()
        if response.code == OperationResponse.SUCCEED:
            return response.body
        if response.code == OperationResponse.INCORRECT_RESPONSE:
            print(response)
        else:
            raise OperationException(response)
        return float("nan")

    @staticmethod
    def withdraw(account, amount):
        response = account.withdraw(amount)
        if response.code == OperationResponse.SUCCEED:
            return response.body
        if response.code == OperationResponse.INCORRECT_RESPONSE:
            print(response)
        else:
            raise OperationException(response)
        return float("nan")

    @staticmethod
    def deposit(account, amount):
        response = account.deposit(amount)
        if response.code == OperationResponse.SUCCEED:
            return response.body
        if response.code == OperationResponse.INCORRECT_RESPONSE:
            print(response)
        else:
            raise OperationException(response)
        return float("nan")
