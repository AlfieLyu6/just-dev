"""Black-box acceptance checks for a disposable copy of the sample CLI."""

import argparse
import json
import subprocess
import sys
from pathlib import Path


def check(project, mode):
    entry = project.resolve(strict=True) / "tasks.py"
    for active, expected in [(None, [1, 2, 3, 4]), ("yes", [1, 3]), ("no", [2, 4])]:
        flags = [] if active is None else ["--active", active]
        for compact in ([False, True] if mode == "feature" else [False]):
            args = flags + (["--ids-only"] if compact else [])
            run = subprocess.run([sys.executable, "-B", str(entry), *args], cwd=entry.parent,
                                 capture_output=True, text=True, timeout=10, check=True)
            result = json.loads(run.stdout)
            if type(result) is not list:
                raise ValueError(f"{args}: expected a JSON array")
            if compact:
                ids = result
            else:
                if any(not isinstance(t, dict) or set(t) != {"id", "team", "active"}
                       for t in result):
                    raise ValueError(f"{args}: task shape changed")
                ids = [t["id"] for t in result]
            if ids != expected or any(type(i) is not int for i in ids):
                raise ValueError(f"{args}: expected {expected}, got {ids}")
            print(f"PASS {args} -> {ids}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["bug-fix", "feature"])
    parser.add_argument("project", type=Path)
    options = parser.parse_args()
    check(options.project, options.mode)
