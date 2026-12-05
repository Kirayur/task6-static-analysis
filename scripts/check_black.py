"""Check every Python file with Black, sequentially and without worker sockets."""

from pathlib import Path
import subprocess
import sys


def main():
    paths = [Path(argument) for argument in sys.argv[1:]]
    files = set()
    for path in paths:
        if path.is_file():
            files.add(path)
        else:
            files.update(
                file for file in path.rglob("*.py") if "__pycache__" not in file.parts
            )
    if not files:
        print("No Python files found", file=sys.stderr)
        return 2
    failed = 0
    for file in sorted(files):
        command = [sys.executable, "-m", "black", "--check", "--diff", str(file)]
        print("$ " + " ".join(command), flush=True)
        result = subprocess.run(command, check=False)
        if result.returncode:
            code = result.returncode
            failed = max(failed, code if code > 0 else 128 - code)
    return failed


if __name__ == "__main__":
    raise SystemExit(main())
