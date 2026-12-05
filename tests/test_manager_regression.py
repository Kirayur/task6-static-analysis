from unittest.mock import create_autospec

import pytest

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.AccountManager import AccountManager


@pytest.mark.parametrize("method", ["register", "login"])
def test_unknown_auth_response_is_wrapped(method):
    auth = create_autospec(IAuthorizationSource)
    storage = create_autospec(IAccountDataSource)
    original = OperationResponse(999, "unexpected")
    getattr(auth, method).return_value = original
    manager = AccountManager(auth, storage)
    assert getattr(manager, method)("user", "password") is None
    response = manager.get_exceptions()[-1].response
    assert response.code == OperationResponse.INCORRECT_RESPONSE
    assert response.body is original


def test_unknown_logout_response_is_recorded_without_type_error():
    auth = create_autospec(IAuthorizationSource)
    storage = create_autospec(IAccountDataSource)
    auth.login.return_value = OperationResponse(OperationResponse.SUCCEED, 42)
    auth.logout.return_value = OperationResponse(999)
    manager = AccountManager(auth, storage)
    account = manager.login("user", "password")
    assert manager.logout(account) is False
    assert (
        manager.get_exceptions()[-1].response.code
        == OperationResponse.INCORRECT_RESPONSE
    )
    assert manager.active_accounts["user"] is account


def test_exception_snapshot_does_not_expose_internal_queue():
    manager = AccountManager(
        create_autospec(IAuthorizationSource), create_autospec(IAccountDataSource)
    )
    manager.login("", "password")
    snapshot = manager.get_exceptions()
    snapshot.clear()
    assert len(manager.get_exceptions()) == 1
    assert AccountManager.get_encoded_password("") is None


@pytest.mark.parametrize("body", [None, "42", False])
def test_invalid_session_cannot_create_account(body):
    auth = create_autospec(IAuthorizationSource)
    auth.login.return_value = OperationResponse(OperationResponse.SUCCEED, body)
    manager = AccountManager(auth, create_autospec(IAccountDataSource))
    assert manager.login("user", "password") is None
    assert (
        manager.get_exceptions()[-1].response.code
        == OperationResponse.INCORRECT_RESPONSE
    )


def test_invalid_numeric_body_is_preserved_in_error():
    storage = create_autospec(IAccountDataSource)
    original = OperationResponse(OperationResponse.SUCCEED, "not a float")
    storage.withdraw.return_value = original
    account = Account("user")
    account.active_session = 42
    account.init_data_storage(storage)
    response = account.withdraw(1.0)
    assert response.code == OperationResponse.INCORRECT_RESPONSE
    assert response.body is original


@pytest.mark.parametrize("method", ["register", "login"])
def test_zero_session_is_valid_for_authentication_and_logout(method):
    auth = create_autospec(IAuthorizationSource)
    getattr(auth, method).return_value = OperationResponse(OperationResponse.SUCCEED, 0)
    auth.logout.return_value = OperationResponse(OperationResponse.SUCCEED)
    manager = AccountManager(auth, create_autospec(IAccountDataSource))
    account = getattr(manager, method)("user", "password")
    assert account is not None
    assert account.active_session == 0
    assert manager.logout(account) is True
    auth.logout.assert_called_once_with("user", 0)
