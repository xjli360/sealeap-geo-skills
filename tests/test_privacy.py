"""Exercise scanner behavior using isolated synthetic records; no network or user accounts."""

import json
import os
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = runpy.run_path(str(ROOT / "privacy_check.py"))
KIND = "geo"
COLLECTION = ROOT / (KIND + "-skills")


class PrivacyChecks(unittest.TestCase):
    def test_contact_and_token_shapes(self):
        examples = [
            ("email", "demo" + "@" + "sample.example"),
            ("mobile_cn", "13" + "800" + "000000"),
            ("id_number", "110" + "101" + "20000101" + "000X"),
            ("home_path", "/Us" + "ers/demo/Documents/private"),
            ("credential", "Bear" + "er " + "Q" * 18),
            ("sensitive_field", "api_" + "key" + "=" + "p" * 21),
            ("url_token", "?" + "ac" + "cess_token%253D" + "x" * 8),
            ("personal_source", "you" + "tube.com/watch" + "?v=sample"),
            ("creator_id", "author_" + "id" + "=sample_name"),
        ]
        for key, text in examples:
            with self.subTest(category=key):
                self.assertIn(key, AUDIT["categories"](text))

    def test_json_escaped_value_and_file_policy(self):
        scan = AUDIT["inspect_file"]
        self.assertIn("email", scan("test.json", b'{"a":"unit\\u0040demo.example"}'))
        self.assertIn("unexpected_file", scan("local-data/.env", b""))
        self.assertIn("unexpected_binary", scan("abc.md", bytes([0, 2, 4])))
        self.assertIn("unreviewed_logo", scan(AUDIT["LOGO"], b"unreviewed"))
        self.assertFalse(scan(AUDIT["LOGO"], (ROOT / AUDIT["LOGO"]).read_bytes()))
        self.assertFalse(scan("SKILL.md", "合成案例，包含百分数 9.5%".encode()))

    def test_deleted_content_survives_in_history(self):
        if not shutil.which("git"):
            self.skipTest("Requires Git")
        with tempfile.TemporaryDirectory() as td:
            work = Path(td)
            shutil.copyfile(ROOT / "privacy_check.py", work / "privacy_check.py")
            env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
            relay = "sample" + "@" + "users.noreply.github.com"
            env.update(
                GIT_CONFIG_NOSYSTEM="1",
                GIT_CONFIG_GLOBAL=os.devnull,
                GIT_AUTHOR_NAME="Test",
                GIT_COMMITTER_NAME="Test",
                GIT_AUTHOR_EMAIL=relay,
                GIT_COMMITTER_EMAIL=relay,
            )

            def git(*args):
                return subprocess.run(
                    ["git", *args], cwd=work, check=True, env=env, capture_output=True
                )

            def audit(*args):
                return subprocess.run(
                    [sys.executable, "-I", work / "privacy_check.py", *args],
                    cwd=work,
                    env=env,
                    text=True,
                    capture_output=True,
                )

            git("init", "-q")
            secret = "private-test-string" + "@" + "sample.example"
            item = work / "example.md"
            item.write_text(secret, encoding="utf-8")
            git("add", "example.md")
            git("commit", "-qm", "history sample")
            item.unlink()
            git("add", "-u")
            git("commit", "-qm", "remove sample")
            self.assertEqual(audit().returncode, 0)
            result = audit("--history")
            self.assertEqual(result.returncode, 1)
            self.assertEqual(json.loads(result.stdout)["flags"]["email"], 1)
            self.assertNotIn("private-test-string", result.stdout + result.stderr)
            self.assertNotIn(td, result.stdout + result.stderr)

    def test_index_and_worktree_can_differ(self):
        if not shutil.which("git"):
            self.skipTest("Requires Git")
        with tempfile.TemporaryDirectory() as td:
            work = Path(td)
            shutil.copyfile(ROOT / "privacy_check.py", work / "privacy_check.py")
            env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
            env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)

            def git(*args):
                subprocess.run(
                    ["git", *args], cwd=work, env=env, check=True, capture_output=True
                )

            git("init", "-q")
            git(
                "-c",
                "user.name=Test",
                "-c",
                "user.email=sample" + "@" + "users.noreply.github.com",
                "commit",
                "--allow-empty",
                "-qm",
                "baseline",
            )
            p = work / "example.md"
            p.write_text("author_" + "id=" + "private", encoding="utf-8")
            git("add", "example.md")
            p.write_text("updated", encoding="utf-8")
            output = subprocess.run(
                [sys.executable, "-I", work / "privacy_check.py", "--history"],
                cwd=work,
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(output.returncode, 1)
            self.assertEqual(json.loads(output.stdout)["flags"]["creator_id"], 1)

    def test_local_paths_not_in_calculator_errors(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "unknown-sensitive-location.json"
            for script in COLLECTION.glob("*/*/scripts/analyze.py"):
                p = subprocess.run(
                    [sys.executable, "-I", script, path], capture_output=True, text=True
                )
                self.assertEqual(p.returncode, 2)
                self.assertNotIn(td, p.stdout + p.stderr)
                self.assertNotIn(path.name, p.stdout + p.stderr)

    def test_project_filter_and_single_install(self):
        meta = json.loads(
            (COLLECTION / "assets/github-sources.json").read_text(encoding="utf-8")
        )["github"]
        entry = next(x for x in meta if x["used_by"])
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "collection"
            (src / COLLECTION.name / "assets").mkdir(parents=True)
            shutil.copyfile(ROOT / "find_skill.py", src / "find_skill.py")
            for filename in ["catalog.json", "github-sources.json"]:
                shutil.copyfile(
                    COLLECTION / "assets" / filename,
                    src / COLLECTION.name / "assets" / filename,
                )

            def cli(*args):
                return subprocess.run(
                    [sys.executable, "-I", src / "find_skill.py", *args],
                    cwd=src,
                    capture_output=True,
                    text=True,
                    check=True,
                )

            for token in (entry["id"], entry["project"]):
                found = json.loads(
                    cli("--github", token, "--json", "--limit", "1000").stdout
                )
                self.assertEqual(sorted(s["name"] for s in found), entry["used_by"])
            target = found[0]
            original = src / COLLECTION.name / target["path"]
            shutil.copytree(COLLECTION / target["path"], original)
            (original / ".env").write_text("not for release")
            (original / "private.tsv").write_text("sample data")
            (original / "references" / "unlisted.md").write_text("not for release")
            to = Path(td) / "skills"
            cli("--install", target["name"], "--to", to)
            dest = to / target["name"]
            self.assertTrue((dest / "references/github.md").is_file())
            for item in [".env", "private.tsv", "references/unlisted.md"]:
                self.assertFalse((dest / item).exists())
