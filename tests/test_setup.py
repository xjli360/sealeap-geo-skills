"""Offline first-use and installation checks. All example settings are synthetic."""

import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("swanyo_tools", ROOT / "swanyo_tools.py")
sw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sw)
ITEMS = json.loads((sw.ASSETS / "catalog.json").read_text(encoding="utf-8"))["skills"]
CONNECT = "https://mcp.swanyo.com/connect-agents"
KEYS = "https://model.swanyo.com/key"
ACCESS = "https://mcp.swanyo.com/access"
TOOLS = "https://mcp.swanyo.com/tools"
STORE = "https://mcp.swanyo.com/authorizations"
MCP_VAR = "SWANYO_MCP_TOKEN"
MODEL_VAR = "SWANYO_MODEL_API_KEY"
FIXTURE = "example-test-value"
NO_AUTH = {k: v for k, v in os.environ.items() if not k.startswith("SWANYO_")}


def services(row):
    r = row["swanyo"]
    return bool(r["candidates"] or r["discovery"]), bool(r["model_role"])


def example(mcp, model):
    return next(row for row in ITEMS if services(row) == (mcp, model))


def cli(script, *args, auth=None):
    return subprocess.run(
        [sys.executable, "-I", ROOT / script, *args],
        env={**NO_AUTH, **(auth or {})},
        text=True,
        capture_output=True,
        input="",
        timeout=10,
    )


class FirstUse(unittest.TestCase):
    def test_all_profiles_and_each_environment(self):
        for row in ITEMS:
            mcp, model = services(row)
            for has_data, has_model in (
                (False, False),
                (True, False),
                (False, True),
                (True, True),
            ):
                env = {}
                if has_data:
                    env[MCP_VAR] = FIXTURE
                if has_model:
                    env[MODEL_VAR] = FIXTURE
                with (
                    self.subTest(
                        skill=row["name"], has_data=has_data, has_model=has_model
                    ),
                    patch.dict(os.environ, env, clear=True),
                ):
                    info = sw.setup(row)
                    self.assertFalse(info["network_used"])
                    self.assertNotIn(FIXTURE, json.dumps(info))
                    records = info["services"]
                    self.assertEqual(len(records), int(mcp) + int(model))
                    self.assertEqual(
                        [s["url"] for s in records if "url" in s],
                        ([CONNECT] if mcp and not has_data else [])
                        + ([KEYS] if model and not has_model else []),
                    )
                    for record in records:
                        if record["variable"] in env:
                            self.assertEqual(record["state"], "present_unverified")

    def test_first_install_suggests_only_missing_service(self):
        cases = [
            (True, True, {}, [CONNECT, KEYS]),
            (True, True, {MCP_VAR: FIXTURE}, [KEYS]),
            (True, True, {MODEL_VAR: FIXTURE}, [CONNECT]),
            (True, True, {MODEL_VAR: FIXTURE, MCP_VAR: FIXTURE}, []),
            (True, False, {}, [CONNECT]),
            (False, True, {}, [KEYS]),
            (False, False, {}, []),
        ]
        for mcp, model, env, urls in cases:
            entry = example(mcp, model)
            with (
                self.subTest(name=entry["name"], urls=urls),
                tempfile.TemporaryDirectory() as td,
            ):
                result = cli(
                    "find_skill.py", "--install", entry["name"], "--to", td, auth=env
                )
                dest = Path(td) / entry["name"]
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.strip(), str(dest.resolve()))
                self.assertNotIn(FIXTURE, result.stderr)
                self.assertEqual(
                    [s for s in (CONNECT, KEYS) if s in result.stderr], urls
                )
                if not urls:
                    self.assertEqual(result.stderr, "")
                content = (dest / "SKILL.md").read_text(encoding="utf-8")
                self.assertEqual(CONNECT in content, mcp)
                self.assertEqual(KEYS in content, model)
                self.assertEqual(STORE in content, entry["swanyo"]["store_scoped"])
                self.assertEqual((dest / "references/swanyo.md").exists(), mcp or model)

    def test_existing_install_is_untouched(self):
        entry = example(True, True)
        with tempfile.TemporaryDirectory() as td:
            args = ("find_skill.py", "--install", entry["name"], "--to", td)
            self.assertEqual(cli(*args).returncode, 0)
            again = cli(*args)
            self.assertEqual(again.returncode, 2)
            self.assertNotIn(CONNECT, again.stderr)
            self.assertNotIn(KEYS, again.stderr)

    def test_setup_does_not_contact_service(self):
        with (
            patch.object(sw.urllib.request, "build_opener", side_effect=AssertionError),
            patch.dict(os.environ, {}, clear=True),
        ):
            both = example(True, True)
            self.assertEqual(sw.main(["setup", both["name"]]), sw.setup(both))
            self.assertEqual(
                sw.main(["setup", example(False, False)["name"]])["services"], []
            )
            self.assertFalse(sw.plan(example(False, False))["setup_pages"])

    def test_swapped_credentials(self):
        env = {
            MCP_VAR: "swy_" + "models_" + FIXTURE,
            MODEL_VAR: "swy_" + "live_" + FIXTURE,
        }
        result = cli("swanyo_tools.py", "setup", example(True, True)["name"], auth=env)
        self.assertEqual(result.returncode, 0)
        self.assertNotIn(FIXTURE, result.stdout + result.stderr)
        self.assertTrue(
            all(
                s["state"] == "check_credential_type"
                for s in json.loads(result.stdout)["services"]
            )
        )

    def test_cli_reports_right_missing_key(self):
        multi = next(s for s in ITEMS if len(s["swanyo"]["candidates"]) > 1)
        for args, match, exclude in [
            (["inspect", multi["name"]], CONNECT, KEYS),
            (["models"], KEYS, CONNECT),
            (["review", example(False, True)["name"], "--send"], KEYS, CONNECT),
        ]:
            with self.subTest(args=args):
                process = cli("swanyo_tools.py", *args)
                self.assertEqual(process.returncode, 2)
                self.assertEqual(process.stdout, "")
                self.assertIn(match, process.stderr)
                self.assertNotIn(exclude, process.stderr)

    def test_http_error_routing_and_no_echo(self):
        for endpoint, code, expect, excluded in [
            (sw.MCP, 401, ACCESS, KEYS),
            (sw.MCP, 403, ACCESS, KEYS),
            (sw.MCP, 402, sw.PAGES["usage"], KEYS),
            (sw.MODELS, 402, sw.PAGES["account"], CONNECT),
            (sw.MODELS, 401, KEYS, CONNECT),
            (sw.MODELS, 403, KEYS, ACCESS),
        ]:
            with (
                self.subTest(endpoint=endpoint, code=code),
                patch.dict(
                    os.environ, {MODEL_VAR: FIXTURE, MCP_VAR: FIXTURE}, clear=True
                ),
                patch.object(sw.urllib.request, "build_opener") as op,
            ):
                op.return_value.open.side_effect = HTTPError(
                    endpoint, code, FIXTURE, None, None
                )
                with self.assertRaises(sw.Stop) as caught:
                    sw.call(endpoint)
                msg = str(caught.exception)
                self.assertIn(expect, msg)
                self.assertNotIn(excluded, msg)
                self.assertNotIn(FIXTURE, msg)
                self.assertEqual(op.return_value.open.call_count, 1)

    def test_transient_errors_do_not_push_configuration(self):
        for service in ("model", "mcp"):
            for status in (429, 500, 502, 503, 504):
                self.assertNotIn("https", sw.http_failure(service, status))

    def test_mcp_discovery_and_permissions_are_distinct(self):
        data = next(s for s in ITEMS if s["swanyo"]["candidates"])
        pair = data["swanyo"]["candidates"][0]
        provider, operation = pair.split("/")
        client = object.__new__(sw.MCPClient)
        client.tools = {"swanyo_search_capabilities", "swanyo_describe_capability"}
        for page, expect in [
            ({"items": []}, TOOLS),
            (
                {
                    "items": [
                        dict(
                            provider=provider, capability=operation, query_allowed=False
                        )
                    ]
                },
                ACCESS,
            ),
        ]:
            with (
                self.subTest(expected=expect),
                patch.object(client, "invoke", return_value=page),
            ):
                with self.assertRaises(sw.Stop) as caught:
                    client.inspect(data, pair)
                self.assertIn(expect, str(caught.exception))
                self.assertNotIn(CONNECT, str(caught.exception))
        with patch.object(
            client,
            "rpc",
            return_value=dict(isError=True, structuredContent={"status_code": 403}),
        ):
            with self.assertRaises(sw.Stop) as caught:
                client.invoke("swanyo_search_capabilities", {})
            self.assertIn(ACCESS, str(caught.exception))
        with patch.object(client, "invoke", return_value={"items": []}):
            row = next(s for s in ITEMS if s["swanyo"]["mode"] == "discover")
            self.assertIn(TOOLS, client.inspect(row)["action"])

    def test_model_list_and_protocol_guidance_without_inference(self):
        def available(url):
            self.assertEqual(url, sw.MODELS)
            return {"data": [dict(id="fixture", kind="chat", protocols=["messages"])]}

        with patch.object(sw, "model_list", return_value=[]):
            with self.assertRaises(sw.Stop) as caught:
                sw.main(["models"])
            self.assertIn(KEYS, str(caught.exception))
        for model, need in [
            ("unlisted", sw.PAGES["catalog"]),
            ("fixture", sw.PAGES["docs"]),
        ]:
            with self.subTest(model=model), self.assertRaises(sw.Stop) as caught:
                sw.send_review(example(False, True), "sample", model, "chat", available)
            self.assertIn(need, str(caught.exception))
            self.assertNotIn(CONNECT, str(caught.exception))
