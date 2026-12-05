import os
import time
import pytest
import requests
from unittest.mock import Mock, patch
from subprocess import Popen, PIPE, STDOUT, TimeoutExpired
import shutil
from pathlib import Path
from uuid import uuid4

from ru.hse.client.Client import Client
from ru.hse.OperationResponse import OperationResponse


def _wait_server(base_url: str, timeout_s: float = 10.0) -> None:
    deadline = time.monotonic() + timeout_s
    last_status = "no response"
    while time.monotonic() < deadline:
        try:
            response = requests.post(
                f"{base_url}/account/balance",
                json={"login": "__readiness_probe__", "session": -1, "amount": 0.0},
                timeout=0.5,
            )
            try:
                result = OperationResponse.from_string(response.text)
                if (
                    response.status_code == 200
                    and result.code == OperationResponse.NOT_LOGGED
                ):
                    return
                last_status = f"HTTP {response.status_code}, response {response.text}"
            finally:
                response.close()
        except requests.RequestException as error:
            last_status = str(error)
        time.sleep(0.1)
    raise RuntimeError(f"Server API did not become ready at {base_url}: {last_status}")


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self):
        server_url = os.getenv("SERVER_URL")
        if server_url:
            yield "external-server"
            return

        project_root = Path(__file__).resolve().parents[4]
        server_dir = project_root / "server"
        jar_path = server_dir / "HomeTask04Java.jar"

        java = shutil.which("java")
        if java is None:
            raise RuntimeError("Java must be installed to run system tests")
        with (server_dir / "server.log").open("w", encoding="utf-8") as log:
            process = Popen(
                [java, "-jar", jar_path.name],
                cwd=str(server_dir),
                stdin=PIPE,
                stdout=log,
                stderr=STDOUT,
                text=True,
            )
            try:
                _wait_server("http://127.0.0.1:7000", timeout_s=12)
                yield "local-server"
            finally:
                try:
                    if process.stdin is not None:
                        try:
                            if process.poll() is None:
                                process.stdin.write("stop\n")
                                process.stdin.flush()
                        finally:
                            process.stdin.close()
                except BrokenPipeError:
                    # The server may already have exited; wait still reaps it.
                    log.flush()
                finally:
                    try:
                        process.wait(timeout=5)
                    except TimeoutExpired:
                        process.terminate()
                        try:
                            process.wait(timeout=3)
                        except TimeoutExpired:
                            process.kill()
                            process.wait(timeout=3)

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)

    def test_client_register_success(self):
        # arrange
        rand_value = uuid4().hex[:20]
        login = f"loginRegisterCorrect_{rand_value}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)

    def test_client_login_success(self):
        # arrange
        rand_value = uuid4().hex[:20]
        login = f"loginCorrectForRelogin_{rand_value}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)


@pytest.mark.parametrize("first_status,first_body", [(404, "Not found"), (200, "0")])
def test_readiness_waits_for_a_registered_api_route(first_status, first_body):
    first_response = Mock(status_code=first_status, text=first_body)
    ready_response = Mock(status_code=200, text="2|1|No such session")
    with (
        patch(
            __name__ + ".requests.post", side_effect=[first_response, ready_response]
        ) as post,
        patch(__name__ + ".time.sleep") as sleep,
    ):
        _wait_server("http://server.test", timeout_s=2)
    assert post.call_count == 2
    assert post.call_args.kwargs["timeout"] == 0.5
    assert post.call_args.kwargs["json"]["session"] == -1
    sleep.assert_called_once_with(0.1)
    first_response.close.assert_called_once()
    ready_response.close.assert_called_once()
