"""Install one copy of just-dev without replacing an existing skill."""

import argparse
import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "skills" / "dev"
# These are parent directories of skills/ under the selected root.
# Keep the default compatible with v0.1 installations.
ROOTS = {
    "codex": (".agents", ".agents"),
    "claude-code": (".claude", ".claude"),
    "cursor": (".agents", ".cursor"),
    "opencode": (".agents", ".config/opencode"),
    "github-copilot": (".github", ".copilot"),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=ROOTS, default="codex",
                        help="target agent (default: codex)")
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--project", type=Path, metavar="DIR",
                       help="existing root of the target project")
    scope.add_argument("--user", action="store_true", help="install for this user")
    args = parser.parse_args()
    root = Path.home() if args.user else args.project.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"Directory does not exist: {root}")

    project_dir, user_dir = ROOTS[args.agent]
    parent = user_dir if args.user else project_dir
    if args.user and args.agent == "opencode" and os.environ.get("XDG_CONFIG_HOME"):
        root = Path(os.environ["XDG_CONFIG_HOME"])
        if not root.is_absolute():
            parser.error("XDG_CONFIG_HOME must be absolute")
        parent = "opencode"

    dest = root / parent / "skills" / "dev"
    try:
        folder = root
        for part in dest.parent.relative_to(root).parts:
            folder = folder / part
            if folder.is_symlink():
                parser.error(f"Refusing to install through symlink: {folder}")
        if args.user and args.agent == "codex":
            legacy = Path(os.environ.get("CODEX_HOME") or root / ".codex") / "skills" / "dev"
            if legacy.exists() or legacy.is_symlink():
                parser.error(f"Existing user skill, left untouched: {legacy}")
        shutil.copytree(SOURCE, dest, ignore=shutil.ignore_patterns(".DS_Store", "__pycache__"))
    except FileExistsError:
        parser.error(f"Destination already exists, left untouched: {dest}")
    except OSError as exc:
        parser.error(str(exc))
    print(f"Installed dev for {args.agent} in {dest}")


if __name__ == "__main__":
    main()
