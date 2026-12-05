import re
import shutil

# ICMP ping uses an argument list, never a shell.
import subprocess  # nosec B404
from pathlib import Path
from typing import Any

import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse


class ApiClient(IAccountDataSource, IAuthorizationSource):
    def __init__(self, url: str):
        self.connection_uri = url

    def _post(self, path: str, data: dict[str, Any]) -> OperationResponse:
        try:
            response = requests.post(
                f"{self.connection_uri}{path}",
                json=data,
                headers={"Content-Type": "application/json"},
                timeout=10,
            )
            response.raise_for_status()
            return OperationResponse.from_string(response.text)
        except requests.ConnectionError as error:
            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(error))
        except requests.RequestException as error:
            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(error))

    def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/withdraw",
            {"login": login, "session": session, "amount": balance},
        )

    def deposit(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/deposit",
            {"login": login, "session": session, "amount": balance},
        )

    def get_balance(self, login: str, session: int) -> OperationResponse:
        return self._post("/account/balance", {"login": login, "session": session})

    def register(self, login: str, password: str) -> OperationResponse:
        return self._post("/register", {"login": login, "password": password})

    def login(self, login: str, password: str) -> OperationResponse:
        return self._post("/login", {"login": login, "password": password})

    def logout(self, login: str, active_session: int) -> OperationResponse:
        return self._post(
            "/account/logout", {"login": login, "session": active_session}
        )

    def ping(self, host: str, retry_count: int) -> bool:
        executable = shutil.which("ping")
        if executable is None or retry_count < 1:
            return False
        if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.:-]{0,252}", host) is None:
            return False
        executable = str(Path(executable).resolve())
        for _ in range(retry_count):
            if self._ping_once(executable, host):
                return True
        return False

    @staticmethod
    def _ping_once(executable: str, host: str) -> bool:
        try:
            # B603: validated host follows --; no command interpolation or shell.
            result = subprocess.run(  # nosec B603
                [executable, "-c", "1", "-W", "2", "--", host],
                check=False,
                timeout=3,
                capture_output=True,
            )
            return result.returncode == 0
        except (OSError, subprocess.TimeoutExpired):
            return False
