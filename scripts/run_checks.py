"""Run the required checks in order and preserve their complete console output."""

import argparse
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version
import os
from pathlib import Path
import shlex
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    (
        "1. black: форматирование",
        [
            sys.executable,
            str(ROOT / "scripts" / "check_black.py"),
            "src",
            "scripts",
            "vulture_whitelist.py",
        ],
    ),
    (
        "2. flake8: стиль и базовые ошибки",
        [sys.executable, "-m", "flake8", "src", "--extend-ignore=CCR001", "--jobs=1"],
    ),
    (
        "3. flake8-cognitive-complexity: порог 7",
        [
            sys.executable,
            "-m",
            "flake8",
            "src",
            "--select=CCR001",
            "--max-cognitive-complexity=7",
            "--jobs=1",
        ],
    ),
    (
        "4. pyrefly: типы",
        [
            sys.executable,
            "-m",
            "pyrefly",
            "check",
            "--python-interpreter-path",
            sys.executable,
        ],
    ),
    (
        "5. vulture: мёртвый код src",
        [sys.executable, "-m", "vulture", "src", "vulture_whitelist.py"],
    ),
    ("6. bandit: безопасность src", [sys.executable, "-m", "bandit", "-r", "src"]),
    ("7. pytest: все тесты", [sys.executable, "-m", "pytest", "-v"]),
]
ADDITIONAL = [
    (
        "Дополнительно: vulture tests",
        [sys.executable, "-m", "vulture", "tests"],
    ),
    (
        "Дополнительно: bandit tests",
        [sys.executable, "-m", "bandit", "-r", "tests"],
    ),
]
PACKAGES = [
    "black",
    "flake8",
    "flake8-cognitive-complexity",
    "pyrefly",
    "vulture",
    "bandit",
    "pytest",
    "requests",
    "javaobj-py3",
]


def run_check(title, command, report, log_dir, index, cwd=None):
    print(f"\n=== {title} ===", flush=True)
    report.write(f"\n## {title}\n\nКоманда: `{shlex.join(command)}`\n\n")
    try:
        result = subprocess.run(
            command,
            cwd=ROOT if cwd is None else cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        output, code = result.stdout, result.returncode
    except OSError as error:
        output, code = f"Не удалось запустить процесс: {error}\n", 127
    print(output, end="", flush=True)
    print(f"Код возврата: {code}", flush=True)
    (log_dir / f"{index:02d}.log").write_text(output, encoding="utf-8")
    report.write(f"Код возврата: **{code}**\n\n````text\n{output}\n````\n")
    report.flush()
    return code


def write_comparison():
    report_dir = ROOT / "reports"
    lines = [
        "# Сравнение результатов до и после исправлений",
        "",
        "Полный вывод: [до](before.md), [после](static-analysis.md).",
        "",
        "Результаты ниже извлечены из реально созданных отчётов этого запуска.",
        "Отсутствие результата не означает успешную проверку.",
        "",
    ]
    for filename, title in [
        ("before.md", "Исходный проект"),
        ("static-analysis.md", "Исправленный проект"),
    ]:
        lines.extend([f"## {title}", ""])
        path = report_dir / filename
        if not path.exists():
            lines.extend(["Отчёт ещё не сформирован.", ""])
            continue
        content = path.read_text(encoding="utf-8")
        entries = re.findall(
            r"^## ([^\n]+)\n(?:(?!^## ).)*?Код возврата: \*\*(-?\d+)\*\*",
            content,
            re.MULTILINE | re.DOTALL,
        )
        lines.extend(["| Проверка | Код возврата |", "| --- | --- |"])
        for name, code in entries:
            lines.append(f"| {name} | {code} |")
        lines.append("")
    report_dir.mkdir(exist_ok=True)
    (report_dir / "comparison.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", default="reports/static-analysis.md")
    args = parser.parse_args()
    report_path = ROOT / args.report
    report_path.parent.mkdir(parents=True, exist_ok=True)
    log_dir = report_path.parent / f"{report_path.stem}_logs"
    log_dir.mkdir(exist_ok=True)
    for stale_log in log_dir.glob("*.log"):
        stale_log.unlink()
    failed = 0
    with report_path.open("w", encoding="utf-8") as report:
        report.write("# Фактический отчёт статического анализа\n\n")
        report.write(f"Дата UTC: {datetime.now(timezone.utc).isoformat()}\n\n")
        report.write(f"Python: `{sys.version.split()[0]}`\n\n")
        report.write(f"Commit: `{os.getenv('GITHUB_SHA', 'локальный запуск')}`\n\n")
        report.write("## Версии инструментов и зависимостей\n\n")
        for package in PACKAGES:
            try:
                package_version = version(package)
            except PackageNotFoundError:
                package_version = "не установлен"
            report.write(f"- {package}: `{package_version}`\n")
        for index, (title, command) in enumerate(REQUIRED, start=1):
            code = run_check(title, command, report, log_dir, index)
            if code:
                failed = code
                report.write(
                    "\nОбязательная цепочка остановлена на ошибке. "
                    "Следующие обязательные проверки не запускались.\n"
                )
                break
        if not failed:
            report.write(
                "\n**Все семь обязательных проверок завершились с кодом 0.**\n"
            )
        report.write(
            "\n## Дополнительный анализ тестов\n\n"
            "Следующие запуски сохраняют все замечания и исходные коды возврата. "
            "Это диагностический анализ тестов, а не обязательный барьер для src. "
            "Причины срабатываний разобраны в аналитическом отчёте.\n"
        )
        for index, (title, command) in enumerate(ADDITIONAL, start=8):
            code = run_check(title, command, report, log_dir, index)
            # Findings are expected in tests; tool execution failures are not.
            expected_codes = (0, 3) if "vulture" in title else (0, 1)
            if code not in expected_codes and not failed:
                failed = code
        report.write(f"\nИтоговый код обязательного запуска: **{failed}**.\n")
    write_comparison()
    summary_path = os.getenv("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as summary:
            summary.write(report_path.read_text(encoding="utf-8"))
    return failed


if __name__ == "__main__":
    raise SystemExit(main())
