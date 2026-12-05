import base64
import pickletools
import subprocess
from unittest.mock import Mock, patch

import pytest
import requests

from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient


def test_response_string_and_nested_body():
    response = OperationResponse(0, "hello|world")
    assert str(response) == "SUCCEED[hello|world]"
    parsed = OperationResponse.from_string(response.to_result_string())
    assert (parsed.code, parsed.body) == (0, "hello|world")
    nested = OperationResponse(4, response)
    parsed_nested = OperationResponse.from_string(nested.to_result_string())
    assert parsed_nested.code == 4
    assert parsed_nested.body.body == "hello|world"


@pytest.mark.parametrize("value", ["", "bad", "-1", "0|1", "0|4|body", "0|2|bad"])
def test_invalid_response_preserves_original_input(value):
    response = OperationResponse.from_string(value)
    assert response.code == OperationResponse.UNDEFINED_ERROR
    assert response.body == value


def test_java_long_from_server():
    # Java ObjectOutputStream representation of java.lang.Long(42).
    payload = (
        "rO0ABXNyAA5qYXZhLmxhbmcuTG9uZzuL5JDMjyPfAgABSgAFdmFsdWV4"
        "cgAQamF2YS5sYW5nLk51bWJlcoaslR0LlOCLAgAAeHAAAAAAAAAAKg=="
    )
    response = OperationResponse.from_string(f"0|2|{payload}")
    assert response.code == OperationResponse.SUCCEED
    assert response.body == 42
    assert isinstance(response.body, int)


def test_outgoing_python_serialization_remains_compatible():
    wire = OperationResponse(0, [42]).to_result_string()
    prefix, payload = wire.rsplit("|", 1)
    assert prefix == "0|2"
    # Inspect opcodes without executing pickle.loads on external data.
    operations = list(pickletools.genops(base64.b64decode(payload)))
    assert operations[-1][0].name == "STOP"
    assert any(op.name == "BININT1" and value == 42 for op, value, _ in operations)


def test_http_timeout_and_certificate_verification():
    response = Mock(text="0|1|ok")
    with patch("ru.hse.client.ApiClient.requests.post", return_value=response) as post:
        result = ApiClient("https://example.test").deposit("user", 42, 3.5)
    assert result.body == "ok"
    assert post.call_args.kwargs["timeout"] == 10
    assert post.call_args.kwargs.get("verify", True) is True
    assert post.call_args.kwargs["json"] == {
        "login": "user",
        "session": 42,
        "amount": 3.5,
    }
    response.raise_for_status.assert_called_once()


@pytest.mark.parametrize(
    "error,code",
    [
        (requests.ConnectionError("offline"), OperationResponse.CONNECTION_ERROR),
        (requests.Timeout("slow"), OperationResponse.UNDEFINED_ERROR),
    ],
)
def test_http_errors_become_operation_responses(error, code):
    with patch("ru.hse.client.ApiClient.requests.post", side_effect=error):
        response = ApiClient("https://example.test").register("user", "secret")
    assert response.code == code


@pytest.mark.parametrize("host", ["example.test; echo bad", "-c 99", "x\ncommand"])
def test_ping_rejects_shell_and_option_injection(host):
    with (
        patch("ru.hse.client.ApiClient.shutil.which", return_value="/usr/bin/ping"),
        patch("ru.hse.client.ApiClient.subprocess.run") as run,
    ):
        assert ApiClient("https://example.test").ping(host, 1) is False
    run.assert_not_called()


def test_ping_uses_argument_list_and_retries():
    with (
        patch("ru.hse.client.ApiClient.shutil.which", return_value="/usr/bin/ping"),
        patch(
            "ru.hse.client.ApiClient.subprocess.run",
            side_effect=[Mock(returncode=1), Mock(returncode=0)],
        ) as run,
    ):
        assert ApiClient("https://example.test").ping("example.test", 2) is True
    assert run.call_count == 2
    assert run.call_args.args[0] == [
        "/usr/bin/ping",
        "-c",
        "1",
        "-W",
        "2",
        "--",
        "example.test",
    ]
    assert run.call_args.kwargs.get("shell", False) is False
    assert run.call_args.kwargs["timeout"] == 3


def test_ping_missing_command_and_timeout():
    client = ApiClient("https://example.test")
    with patch("ru.hse.client.ApiClient.shutil.which", return_value=None):
        assert client.ping("example.test", 1) is False
    with (
        patch("ru.hse.client.ApiClient.shutil.which", return_value="/usr/bin/ping"),
        patch(
            "ru.hse.client.ApiClient.subprocess.run",
            side_effect=subprocess.TimeoutExpired("ping", 3),
        ),
    ):
        assert client.ping("example.test", 1) is False
