"""Exercise the real Skills CLI in one disposable project per supported agent."""

import argparse
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills/dev"


def check(cli, agent):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        project = root / "sample project"
        home = root / "home"
        project.mkdir()
        home.mkdir()
        # Isolate discovery from other installed skills and credentials.
        env = dict(HOME=str(home), USERPROFILE=str(home), PATH=os.environ["PATH"],
                   CODEX_HOME=str(home / ".codex"), DISABLE_TELEMETRY="1", NO_COLOR="1")
        subprocess.run([str(cli), "add", str(ROOT), "--skill", "dev", "-a", agent,
                        "--copy", "-y"], cwd=project, env=env, timeout=60, check=True)
        parent = ".claude" if agent == "claude-code" else ".agents"
        dest = project / parent / "skills/dev"
        for path in SOURCE.rglob("*"):
            if path.is_file():
                target = dest / path.relative_to(SOURCE)
                if not target.resolve().is_relative_to(project.resolve()):
                    raise ValueError(f"{agent}: expected a project copy of {target}")
                if target.read_bytes() != path.read_bytes():
                    raise ValueError(f"{agent}: content mismatch for {target}")
        print(f"PASS {agent} -> {dest.relative_to(project)}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cli", type=Path, help="executable path to the skills CLI")
    args = parser.parse_args()
    for target in ("codex", "claude-code", "cursor", "opencode", "github-copilot"):
        check(args.cli.resolve(strict=True), target)
