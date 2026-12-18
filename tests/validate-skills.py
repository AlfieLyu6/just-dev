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
        ui = yaml.safe_load((SKILL / "agents/openai.yaml").read_text(encoding="utf-8"))
        self.assertIn("$" + meta["name"], ui["interface"]["default_prompt"])
        self.assertIn(len(ui["interface"]["short_description"]), range(25, 65))
        refs = set((SKILL / "references").glob("*.md"))
        linked = {SKILL / p for p in re.findall(r"\]\((references/[^)]+)\)", body)}
        self.assertTrue(refs)
        self.assertEqual(refs, linked)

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
        self.env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home),
                        CODEX_HOME=str(self.home / ".codex"))

    def run_installer(self, *args):
        return subprocess.run([sys.executable, "-B", str(ROOT / "scripts/install.py"), *args],
                              cwd=self.project, env=self.env, capture_output=True,
                              text=True, timeout=10)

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
