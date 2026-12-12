"""Smoke-test all editable Python starters in clean subprocesses."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile

course = json.loads(Path("course.json").read_text())
assert [row["id"] for row in course] == list(range(1, 45))
with tempfile.TemporaryDirectory() as cwd:
    for lesson in course:
        result = subprocess.run(
            [sys.executable, "-I", "-c", lesson["code"]],
            cwd=cwd, text=True, capture_output=True, timeout=10,
            stdin=subprocess.DEVNULL,
        )
        if result.returncode or not result.stdout.strip():
            raise SystemExit(f"Lesson {lesson['id']}: {result.stderr}")
print("All 44 Python starters run and produce output.")
