"""Capture real diagnostics of the archived original code without editing it."""

from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import os
from pathlib import Path
import shutil
import sys
import tempfile
import zipfile

from run_checks import (
    ADDITIONAL,
    PACKAGES,
    REQUIRED,
    ROOT,
    run_check,
    write_comparison,
)


VERSION_COMMANDS = [
    [sys.executable, "-m", "black", "--version"],
    [sys.executable, "-m", "flake8", "--version"],
    [sys.executable, "-m", "pyrefly", "--version"],
    [sys.executable, "-m", "vulture", "--version"],
    [sys.executable, "-m", "bandit", "--version"],
    [sys.executable, "-m", "pytest", "--version"],
]


def baseline_commands():
    commands = [(title, list(command)) for title, command in REQUIRED[:6]]
    commands[0] = (
        commands[0][0],
        [sys.executable, str(ROOT / "scripts" / "check_black.py"), "src"],
    )
    commands[4] = (
        commands[4][0],
        [sys.executable, "-m", "vulture", "src"],
    )
    commands.append(
        (
            "7. pytest: исходный код, unit-тесты",
            [
                sys.executable,
                "-m",
                "pytest",
                "-v",
                "tests/ru/hse/client/TestServerlessAccountManagerAuth.py",
                "tests/ru/hse/client/TestServerlessAccountModuleData.py",
                "tests/ru/hse/client/TestServerlessClientIntegrationAuth.py",
                "tests/ru/hse/client/TestServerlessClientIntegrationData.py",
            ],
        )
    )
    return commands + ADDITIONAL


def capture(report, log_dir, work_dir):
    # A missing or broken tool is an infrastructure failure, not a finding.
    for index, command in enumerate(VERSION_COMMANDS, start=1):
        code = run_check(
            f"Инструмент {index}: проверка запуска",
            command,
            report,
            log_dir,
            index,
            cwd=work_dir,
        )
        if code:
            return code
    allowed_codes = [(0, 1, 123), (0, 1), (0, 1), (0, 1), (0, 1, 3)]
    allowed_codes.extend([(0, 1), (0, 1, 2), (0, 3), (0, 1)])
    for index, ((title, command), allowed) in enumerate(
        zip(baseline_commands(), allowed_codes), start=7
    ):
        code = run_check(title, command, report, log_dir, index, cwd=work_dir)
        if code not in allowed:
            report.write("\nНеожиданный код: запуск исходного анализа прерван.\n")
            return code
        if index == 11 and code == 1:
            output = (log_dir / f"{index:02d}.log").read_text(encoding="utf-8")
            syntax_markers = (
                "invalid syntax",
                "unexpected indent",
                "unindent does not match",
                "SyntaxError",
                "IndentationError",
            )
            if not any(marker in output for marker in syntax_markers):
                report.write("\nОшибка vulture не распознана как синтаксическая.\n")
                return code
    return 0


def capture_compatible_source(report, log_dir, work_dir):
    report.write(
        "\n## Дополнительный разбор исходника после двух подготовительных правок\n\n"
        "Это не исходный baseline: только исправлен отступ call_register и "
        "переименовано неподдерживаемое правило Pyrefly в равнозначное "
        "bad-param-name-override. Другие ошибки исходного кода сохранены. "
        "Так синтаксическая ошибка и ошибка конфигурации не скрывают "
        "последующие замечания анализаторов.\n"
    )
    manager = work_dir / "src/ru/hse/client/AccountManager.py"
    source = manager.read_text(encoding="utf-8")
    source = source.replace("\ndef call_register(", "\n    def call_register(")
    manager.write_text(source, encoding="utf-8")
    config = work_dir / "pyrefly.toml"
    config.write_text(
        config.read_text(encoding="utf-8").replace(
            "bad-override-param-name", "bad-param-name-override"
        ),
        encoding="utf-8",
    )
    for index, (title, command) in enumerate(baseline_commands()[:6], start=16):
        code = run_check(
            "Подготовленный исходник: " + title,
            command,
            report,
            log_dir,
            index,
            cwd=work_dir,
        )
        if code not in (0, 1, 3, 123):
            return code
    return 0


def main():
    archive_path = ROOT / "reports" / "baseline.zip"
    report_path = ROOT / "reports" / "before.md"
    log_dir = ROOT / "reports" / "before_logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    for stale_log in log_dir.glob("*.log"):
        stale_log.unlink()
    digest = hashlib.sha256(archive_path.read_bytes()).hexdigest()
    with report_path.open("w", encoding="utf-8") as report:
        report.write("# Исходный проект: фактические диагностики до исправлений\n\n")
        report.write(f"Дата UTC: {datetime.now(timezone.utc).isoformat()}\n\n")
        report.write(f"Python: `{sys.version.split()[0]}`\n\n")
        report.write(f"Commit: `{os.getenv('GITHUB_SHA', 'локальный запуск')}`\n\n")
        report.write(f"SHA-256 baseline.zip: `{digest}`\n\n")
        report.write("## Версии\n\n")
        for package in PACKAGES:
            report.write(f"- {package}: `{version(package)}`\n")
        report.write(
            "\nИсходные src, pyrefly.toml и pytest.ini взяты из baseline.zip. "
            "Исходные тесты также взяты из baseline.zip; сервер скопирован из проекта. "
            ""
            "Конфигурации и whitelist исправленного кода не применяются.\n\n"
            "Ненулевые коды анализаторов ниже являются ожидаемыми "
            "диагностиками исходного проекта и сохраняются без изменения. "
            "Ошибка запуска инструмента прерывает подготовку baseline.\n"
        )
        with tempfile.TemporaryDirectory(prefix="task6-baseline-") as directory:
            work_dir = Path(directory)
            with zipfile.ZipFile(archive_path) as archive:
                for name in archive.namelist():
                    destination = (work_dir / name).resolve()
                    if not destination.is_relative_to(work_dir):
                        raise ValueError(f"Unsafe archive member: {name}")
                archive.extractall(work_dir)
            shutil.copytree(ROOT / "server", work_dir / "server")
            code = capture(report, log_dir, work_dir)
            if code == 0:
                code = capture_compatible_source(report, log_dir, work_dir)
        report.write(f"\nКод подготовки диагностик baseline: **{code}**.\n")
    write_comparison()
    summary_path = os.getenv("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as summary:
            summary.write(report_path.read_text(encoding="utf-8"))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
