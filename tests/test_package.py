"""Public package smoke tests, run with python3 -m unittest discover -s tests."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KIND = "geo"
COLLECTION = ROOT / f"{KIND}-skills"
ITEMS = json.loads((COLLECTION / "assets/catalog.json").read_text(encoding="utf-8"))[
    "skills"
]


class PackageTest(unittest.TestCase):
    def setUp(self):
        home = tempfile.TemporaryDirectory()
        self.addCleanup(home.cleanup)
        self.home = Path(home.name)

    def cli(self, *args):
        return subprocess.run(
            [sys.executable, "-I", ROOT / "find_skill.py", *args],
            capture_output=True,
            text=True,
            cwd=self.home,
        )

    def test_discovery_by_platform(self):
        for token, key in (
            ("xhs", "xiaohongshu"),
            ("tk", "tiktok"),
            ("ins", "instagram"),
            ("x", "x-"),
            ("Redits", "reddit"),
            ("公众号", "wechat"),
            ("yt", "youtube"),
        ):
            with self.subTest(token=token):
                out = self.cli(token, "--group", "social", "--json")
                self.assertEqual(out.returncode, 0, out.stderr)
                self.assertTrue(any(key in s["name"] for s in json.loads(out.stdout)))

    def test_exact_and_no_match(self):
        first = ITEMS[0]
        self.assertEqual(
            json.loads(self.cli(first["name"], "--limit", "1", "--json").stdout),
            [first],
        )
        missing = self.cli("zzzzzzzzzzzzzzzz", "--json")
        self.assertEqual(missing.returncode, 1)
        self.assertEqual(json.loads(missing.stdout), [])

    def test_tool_filter(self):
        actual = json.loads(self.cli("--tools", "--json", "--limit", "100").stdout)
        self.assertEqual(
            {s["name"] for s in actual}, {s["name"] for s in ITEMS if s["tools"]}
        )

    def test_install_never_replaces(self):
        entry = ITEMS[0]
        request = ("--install", entry["name"], "--to", str(self.home))
        result = self.cli(*request)
        self.assertEqual(result.returncode, 0, result.stderr)
        dest = self.home / entry["name"]
        self.assertEqual(
            (dest / "SKILL.md").read_bytes(),
            (COLLECTION / entry["path"] / "SKILL.md").read_bytes(),
        )
        (dest / "SKILL.md").write_text("keep this file", encoding="utf-8")
        self.assertEqual(self.cli(*request).returncode, 2)
        self.assertEqual(
            (dest / "SKILL.md").read_text(encoding="utf-8"), "keep this file"
        )
        self.assertEqual(
            self.cli("--install", "../bad", "--to", str(self.home)).returncode, 2
        )

    def test_cli_with_all_isolated_samples(self):
        for entry in ITEMS:
            if not entry["tools"]:
                continue
            with self.subTest(name=entry["name"]):
                directory = self.home / entry["name"]
                shutil.copytree(COLLECTION / entry["path"], directory)
                sample = directory / "assets/example.json"
                original = sample.read_bytes()
                cmd = [sys.executable, "-I", directory / "scripts/analyze.py", sample]
                result = subprocess.run(
                    cmd, capture_output=True, text=True, cwd=self.home
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIsInstance(json.loads(result.stdout), dict)
                self.assertEqual(sample.read_bytes(), original)
                sample.write_text('{"unknown":0,"unknown":1}', encoding="utf-8")
                err = subprocess.run(cmd, capture_output=True, text=True, cwd=self.home)
                self.assertEqual(err.returncode, 2)
                self.assertIn("duplicate JSON key", err.stderr)
                self.assertEqual(err.stdout, "")
