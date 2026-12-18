"""Copy the dev skill into one explicit Codex scope without replacing a skill."""

import argparse
import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "skills" / "dev"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--project", type=Path, metavar="DIR",
                       help="existing root of the target project")
    scope.add_argument("--user", action="store_true", help="install for this user")
    args = parser.parse_args()
    root = Path.home() if args.user else args.project.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"Directory does not exist: {root}")
    dest = root / ".agents" / "skills" / "dev"
    try:
        for folder in (dest.parent.parent, dest.parent):
            if folder.is_symlink():
                parser.error(f"Refusing to install through symlink: {folder}")
        if args.user:
            legacy = Path(os.environ.get("CODEX_HOME") or root / ".codex") / "skills" / "dev"
            if legacy.exists() or legacy.is_symlink():
                parser.error(f"Existing user skill, left untouched: {legacy}")
        shutil.copytree(SOURCE, dest, ignore=shutil.ignore_patterns(".DS_Store", "__pycache__"))
    except FileExistsError:
        parser.error(f"Destination already exists, left untouched: {dest}")
    except OSError as exc:
        parser.error(str(exc))
    print(f"Installed $dev in {dest}")


if __name__ == "__main__":
    main()
