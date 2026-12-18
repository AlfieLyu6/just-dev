"""Run from any directory. Installation tests use temporary projects and homes."""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "dev"
FIXTURES = ROOT / "tests" / "scenarios"

# Expected relative install paths, independently of the installer's routing.
TARGETS = {
    "codex": (".agents", ".agents"),
    "claude-code": (".claude", ".claude"),
    "cursor": (".agents", ".cursor"),
    "opencode": (".agents", ".config/opencode"),
    "github-copilot": (".github", ".copilot"),
}


def snapshot(path):
    return {p.relative_to(path): p.read_bytes() for p in path.rglob("*") if p.is_file()}


class Package(unittest.TestCase):
    def test_skill_and_interface(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        empty, header, body = text.split("---\n", 2)
        self.assertEqual(empty, "")
        meta = yaml.safe_load(header)
        self.assertEqual(meta["name"], SKILL.name)
        self.assertTrue(0 < len(meta["description"].strip()) <= 1024)
        self.assertTrue(body.strip())
        for shared in SKILL.rglob("*.md"):
            self.assertNotRegex(shared.read_text(encoding="utf-8"),
                                r"(?<![\w/])[$@/](dev|grill-me)\b")
        ui = yaml.safe_load((SKILL / "agents/openai.yaml").read_text(encoding="utf-8"))
        self.assertIn("$" + meta["name"], ui["interface"]["default_prompt"])
        self.assertIn(len(ui["interface"]["short_description"]), range(25, 65))
        refs = set((SKILL / "references").glob("*.md"))
        linked = {SKILL / p for p in re.findall(r"\]\((references/[^)]+)\)", body)}
        self.assertTrue(refs)
        self.assertEqual(refs, linked)

    def test_bilingual_install_commands(self):
        for page in ("README.md", "README.zh-CN.md"):
            content = (ROOT / page).read_text(encoding="utf-8")
            commands = re.findall(
                r"^npx skills add AlfieLyu6/just-dev --skill dev -a ([\w-]+)$",
                content, re.MULTILINE)
            self.assertCountEqual(commands, list(TARGETS), page)
            for project, user in TARGETS.values():
                self.assertIn(f"`{project}/skills/dev` | `~/{user}/skills/dev`", content, page)

    def test_local_links_and_portability(self):
        pages = list(ROOT.glob("*.md"))
        for folder in ("docs", "examples", "tests", "skills"):
            pages.extend((ROOT / folder).rglob("*.md"))
        for path in pages:
            content = path.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)]+)\)", content):
                if target.startswith(("https://", "#")):
                    continue
                resolved = (path.parent / target.split("#")[0]).resolve()
                self.assertIn(ROOT, resolved.parents, (path, target))
                self.assertTrue(resolved.exists(), (path, target))
        for path in SKILL.rglob("*"):
            self.assertFalse(path.is_symlink(), path)
            if path.is_file():
                self.assertNotRegex(path.read_text(encoding="utf-8"),
                                    r"/(?:Users|home)/[^/]+/|[A-Za-z]:\\Users\\|\[TODO:")


class Install(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        self.project = self.home / "sample project"
        self.project.mkdir()
        self.env = dict(HOME=str(self.home), USERPROFILE=str(self.home),
                        PATH=os.environ["PATH"], CODEX_HOME=str(self.home / ".codex"),
                        DISABLE_TELEMETRY="1", NO_COLOR="1")
        for key in ("SystemRoot", "TEMP", "TMP", "TMPDIR"):
            if key in os.environ:
                self.env[key] = os.environ[key]

    def run_installer(self, *args):
        return subprocess.run([sys.executable, "-B", str(ROOT / "scripts/install.py"), *args],
                              cwd=self.project, env=self.env, capture_output=True,
                              text=True, timeout=10)

    def test_supported_agents_both_scopes(self):
        for agent, (project_root, user_root) in TARGETS.items():
            for scope, parent in [("--project", project_root), ("--user", user_root)]:
                with self.subTest(agent=agent, scope=scope):
                    root = self.home / agent / scope
                    root.mkdir(parents=True)
                    self.env.update(HOME=str(root), USERPROFILE=str(root))
                    args = ["--agent", agent, scope]
                    if scope == "--project":
                        args.append(str(root))
                    result = self.run_installer(*args)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    dest = root / parent / "skills" / "dev"
                    self.assertEqual(snapshot(dest), snapshot(SKILL))
                    (dest / "SKILL.md").write_bytes(b"local changes")
                    self.assertNotEqual(self.run_installer(*args).returncode, 0)
                    self.assertEqual((dest / "SKILL.md").read_bytes(), b"local changes")

    def test_opencode_custom_config_root(self):
        config = self.home / "custom-config"
        self.env["XDG_CONFIG_HOME"] = str(config)
        result = self.run_installer("--user", "--agent", "opencode")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(snapshot(config / "opencode/skills/dev"), snapshot(SKILL))

    def test_shared_project_copy_is_not_overwritten(self):
        self.assertEqual(self.run_installer("--project", ".").returncode, 0)
        before = snapshot(self.project)
        for agent in ("opencode", "cursor", "unknown-agent"):
            result = self.run_installer("--agent", agent, "--project", ".")
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(snapshot(self.project), before)

    def test_project_install_and_refusal_to_overwrite(self):
        out = self.run_installer("--project", ".")
        self.assertEqual(out.returncode, 0, out.stderr)
        installed = self.project / ".agents/skills/dev"
        self.assertEqual(snapshot(installed), snapshot(SKILL))
        (installed / "SKILL.md").write_text("local edits", encoding="utf-8")
        before = snapshot(self.home)
        self.assertNotEqual(self.run_installer("--project", ".").returncode, 0)
        self.assertEqual(snapshot(self.home), before)
        self.assertFalse((self.home / ".agents").exists())

    def test_user_install_preserves_optional_skill(self):
        other = self.home / ".agents/skills/grill-me"
        other.mkdir(parents=True)
        marker = other / "SKILL.md"
        marker.write_bytes(b"original")
        out = self.run_installer("--user")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(snapshot(other.parent / "dev"), snapshot(SKILL))
        self.assertEqual(marker.read_bytes(), b"original")

    def test_legacy_skill_and_invalid_targets(self):
        legacy = self.home / ".codex/skills/dev"
        legacy.mkdir(parents=True)
        (legacy / "SKILL.md").write_bytes(b"existing global copy")
        before = snapshot(self.home)
        for args in [("--user",), (), ("--project", "missing"), ("--project", ".", "--user")]:
            self.assertNotEqual(self.run_installer(*args).returncode, 0)
        self.assertEqual(snapshot(self.home), before)
        self.assertFalse((self.home / ".agents").exists())
        self.assertFalse((self.project / "missing").exists())

    @unittest.skipIf(os.name == "nt", "symlink creation can require Windows privileges")
    def test_redirected_parent(self):
        (self.project / ".agents").symlink_to(self.home, target_is_directory=True)
        self.assertNotEqual(self.run_installer("--project", ".").returncode, 0)
        self.assertFalse((self.home / "skills").exists())


class Demo(unittest.TestCase):
    def test_fixture_and_regression_oracle(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "tasks.py"
            shutil.copyfile(FIXTURES / "tasks.py", target)
            cmd = [sys.executable, str(FIXTURES / "check.py"), "bug-fix", tmp]
            before = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
            self.assertNotEqual(before.returncode, 0)
            self.assertIn("expected [2, 4]", before.stderr)
            target.write_text(target.read_text().replace("if active:", "if active is not None:"))
            after = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
            self.assertEqual(after.returncode, 0, after.stderr)

    def test_feature_oracle(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "tasks.py"
            shutil.copyfile(FIXTURES / "tasks.py", Path(tmp) / "sample.py")
            source = """import argparse
import json
from sample import TASKS

parser = argparse.ArgumentParser()
parser.add_argument("--active")
parser.add_argument("--ids-only", action="store_true")
args = parser.parse_args()
rows = TASKS if args.active is None else [
    row for row in TASKS if row["active"] == (args.active == "yes")
]
print(json.dumps([row["id"] for row in rows] if args.ids_only else rows))
"""
            target.write_text(source)
            command = [sys.executable, str(FIXTURES / "check.py"), "feature", tmp]
            result = subprocess.run(command, capture_output=True, text=True, timeout=15)
            self.assertEqual(result.returncode, 0, result.stderr)
            target.write_text(source.replace("for row in rows", "for row in reversed(rows)"))
            wrong = subprocess.run(command, capture_output=True, text=True, timeout=15)
            self.assertNotEqual(wrong.returncode, 0)
            self.assertIn("expected [1, 2, 3, 4]", wrong.stderr)

    def test_review_fixture(self):
        code = "import tasks, json; print(json.dumps(tasks.export_tasks('red', True)))"
        out = subprocess.check_output([sys.executable, "-B", "-c", code],
                                      cwd=FIXTURES, text=True, timeout=10)
        self.assertEqual(json.loads(out), [1, 2, 3, 4])


if __name__ == "__main__":
    unittest.main(verbosity=2)
