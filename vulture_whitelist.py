"""Public API entry points used by callers outside src; no rules are disabled."""

from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client
from ru.hse.OperationResponse import OperationResponse

# Required by IAuthorizationSource; ICMP ping is an externally callable method.
ApiClient.ping

# The facade and its accessor are instantiated/called by tests and library users.
Client
Client.get_account_manager

# Public predefined response objects are part of the original library interface.
# Removing them would break callers even where src currently constructs a response.
OperationResponse.ACCOUNT_MANAGER_RESPONSE
OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE
OperationResponse.UNDEFINED_ERROR_RESPONSE
OperationResponse.SUCCEED_RESPONSE
OperationResponse.NO_MONEY_RESPONSE
OperationResponse.ENCODING_ERROR_RESPONSE
OperationResponse.ALREADY_INITIATED_RESPONSE
OperationResponse.NULL_ARGUMENT_EXCEPTION

# Public response constant now constructed through _normalize_response.
OperationResponse.INCORRECT_SESSION_RESPONSE
