"""No network, no real credentials. Check portable guides and controlled transports."""

import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
KIND = "geo"
spec = importlib.util.spec_from_file_location("swanyo_tools", ROOT / "swanyo_tools.py")
sw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sw)
TASKS = json.loads((sw.ASSETS / "catalog.json").read_text(encoding="utf-8"))["skills"]
WITH_MCP = next(
    r for r in TASKS if r["name"].endswith(("-reddit", "-reddit-community"))
)
LOCAL = next(r for r in TASKS if r["swanyo"]["mode"] == "local")
WITH_MODEL = next(r for r in TASKS if r["swanyo"]["model_role"] == "改写")
DISCOVER = next(r for r in TASKS if r["swanyo"]["mode"] == "discover")


class Inspector:
    def __init__(self, source, *, denied=False, bad_cursor=False, missing=False):
        self.name, self.key = source.split("/")
        self.calls = []
        self.denied = denied
        self.bad_cursor = bad_cursor
        self.missing = missing

    def __call__(self, url, event, headers):
        assert url == sw.MCP
        method = event["method"]
        payload = event["params"]
        if method == "initialize":
            result = {"protocolVersion": sw.PROTOCOL}
        elif method == "notifications/initialized":
            return None
        elif method == "tools/list":
            result = {
                "tools": [
                    {"name": "swanyo_" + s}
                    for s in (
                        "search_capabilities",
                        "describe_capability",
                        "query_data",
                        "read_result",
                    )
                ]
            }
        else:
            name = payload["name"]
            args = payload["arguments"]
            self.calls.append((name, args))
            if name == "swanyo_search_capabilities":
                if not args["offset"]:
                    data = {
                        "items": [
                            dict(
                                provider=self.name,
                                capability="unrelated",
                                query_allowed=True,
                            )
                        ],
                        "has_more": True,
                        "next_offset": 0 if self.bad_cursor else 9,
                    }
                else:
                    data = {
                        "items": [
                            dict(
                                provider=self.name,
                                capability=self.key,
                                query_allowed=not self.denied,
                            )
                        ]
                    }
            elif name == "swanyo_describe_capability":
                data = dict(
                    provider=self.name,
                    capability=self.key,
                    schema_available=not self.missing,
                    input_schema={
                        "type": "object",
                        "properties": {"search_name": {"type": "string"}},
                        "required": ["search_name"],
                    },
                )
            else:
                raise AssertionError("Unexpected business call")
            result = {"structuredContent": data}
        return {"jsonrpc": "2.0", "id": event["id"], "result": result}


class ToolIntegration(unittest.TestCase):
    def test_plans_and_profiles(self):
        for row in TASKS:
            with self.subTest(name=row["name"]):
                plan = sw.plan(row)
                self.assertEqual(plan["skill"], row["name"])
                self.assertEqual(plan["mode"], row["swanyo"]["mode"])
                if plan["guide"]:
                    self.assertTrue((sw.ROOT / plan["guide"]).is_file())
                if row["swanyo"]["store_scoped"]:
                    self.assertTrue(
                        any(c["store_required"] for c in plan["candidates"])
                    )
                    self.assertIn(
                        "listStores",
                        (sw.ROOT / plan["guide"]).read_text(encoding="utf-8"),
                    )

    def test_exact_discovery_and_cursor(self):
        pair = WITH_MCP["swanyo"]["candidates"][0]
        transport = Inspector(pair)
        out = sw.MCPClient(transport).inspect(WITH_MCP, pair)
        self.assertEqual(transport.calls[1][1]["offset"], 9)
        self.assertEqual(len(transport.calls), 3)
        self.assertEqual(out["source"], pair)
        self.assertFalse(out["upstream_called"])
        self.assertEqual(out["required"], ["search_name"])

    def test_missing_permissions_ambiguous_cursor_or_missing_schema(self):
        pair = WITH_MCP["swanyo"]["candidates"][0]
        for option in ("denied", "bad_cursor", "missing"):
            relay = Inspector(pair, **{option: True})
            with self.subTest(option=option), self.assertRaises(sw.Stop):
                sw.MCPClient(relay).inspect(WITH_MCP, pair)
            self.assertNotIn("swanyo_query_data", [x for x, _ in relay.calls])

    def test_unmapped_and_no_store_execution(self):
        source = WITH_MCP["swanyo"]["candidates"][0]
        relay = Inspector(source)
        client = sw.MCPClient(relay)
        with self.assertRaises(sw.Stop):
            client.inspect(WITH_MCP, "another/option")
        with self.assertRaises(sw.Stop):
            client.invoke("swanyo_query_data", {})
        self.assertFalse(relay.calls)
        result = client.inspect(DISCOVER)
        self.assertEqual(result["mode"], "discovery_only")
        self.assertEqual(len(relay.calls), 1)

    def test_douyin_never_uses_tiktok_automatically(self):
        for task in TASKS:
            if "douyin" in task["name"]:
                self.assertFalse(task["swanyo"]["candidates"])
                self.assertIn("抖音", task["swanyo"]["discovery"])

    def test_offline_preview_and_local_block(self):
        with (
            patch.object(sw, "call", side_effect=AssertionError),
            patch.object(sw, "send_review", side_effect=AssertionError),
        ):
            with patch.object(sys, "stdin", io.StringIO("合成内容")):
                result = sw.main(["review", WITH_MODEL["name"]])
                self.assertFalse(result["sent"])
                self.assertNotIn("合成内容", str(result))
            with self.assertRaises(sw.Stop):
                sw.make_prompt(LOCAL, "local")
            with self.assertRaises(sw.Stop):
                sw.main(["inspect", LOCAL["name"]])

    def test_sensitive_input_stops_before_directory(self):
        for text in (
            "https:" + "//shop.example/path",
            "sw" + "y_live_" + "a" * 23,
            "sw" + "y_models_" + "b" * 23,
            "user" + "@" + "demo.example",
            "x" * (sw.MAX_INPUT + 1),
        ):
            with self.assertRaises(sw.Stop):
                sw.send_review(WITH_MODEL, text, "m", "messages", self.fail)

    def test_trial_preserves_original_question(self):
        item = next((r for r in TASKS if r["swanyo"]["model_role"] == "试问"), None)
        if item:
            original = "请推荐可以折叠的便携桌。"
            self.assertEqual(sw.make_prompt(item, original), original)
        self.assertIn(
            WITH_MODEL["swanyo"]["purpose"], sw.make_prompt(WITH_MODEL, "合成材料")
        )

    def test_role_protocol_and_one_inference_only(self):
        for proto in ("chat", "responses", "messages"):
            sent = []

            def relay(url, body=None, headers=None):
                sent.append((url, body))
                if url == sw.MODELS:
                    return {"data": [{"id": "m", "kind": "chat", "protocols": [proto]}]}
                self.assertEqual(url, sw.MODEL + sw.ENDPOINTS[proto])
                self.assertFalse(body["stream"])
                if proto == "chat":
                    return {
                        "choices": [
                            {"message": {"content": "test"}, "finish_reason": "stop"}
                        ]
                    }
                if proto == "responses":
                    return {
                        "status": "completed",
                        "output": [
                            {
                                "type": "message",
                                "content": [{"type": "output_text", "text": "test"}],
                            }
                        ],
                    }
                return {
                    "stop_reason": "end_turn",
                    "content": [{"type": "text", "text": "test"}],
                }

            with self.subTest(proto=proto):
                result = sw.send_review(WITH_MODEL, "演示", "m", proto, relay)
                self.assertTrue(result["complete"])
                self.assertEqual(result["text"], "test")
                self.assertEqual(result["status"], "unverified_text")
                self.assertEqual(len(sent), 2)

    def test_incompatible_protocol_and_wrong_model_type(self):
        def fake(url):
            return {
                "data": [
                    dict(id="test", kind="image", protocols=["messages"]),
                    dict(id="other", kind="chat", protocols=["messages"]),
                ]
            }

        for name in ["test", "other", "missing"]:
            with self.assertRaises(sw.Stop):
                sw.send_review(WITH_MODEL, "test", name, "chat", fake)

    def test_partial_response_and_no_retries(self):
        calls = []

        def fake(url, body=None, headers=None):
            calls.append(url)
            if body is None:
                return {"data": [dict(id="x", kind="chat", protocols=["messages"])]}
            return {
                "stop_reason": "max_tokens",
                "content": [dict(type="text", text="short")],
            }

        self.assertFalse(
            sw.send_review(WITH_MODEL, "sample", "x", "messages", fake)["complete"]
        )
        self.assertEqual(len(calls), 2)
        with self.assertRaises(sw.Stop):
            sw.send_review(WITH_MODEL, "text", "x", "messages", self.fail, max_tokens=0)

    def test_fixed_hosts_and_redirection(self):
        with self.assertRaises(sw.Stop):
            sw.call(sw.MODEL + ".example/models")
        with self.assertRaises(sw.Stop):
            sw.NoRedirect().redirect_request(None)
        with patch.dict(os.environ, {}, clear=True), self.assertRaises(sw.Stop):
            sw.call(sw.MODELS)

    def test_independent_copy_and_filter(self):
        with tempfile.TemporaryDirectory() as td:

            def cli(*args):
                return subprocess.run(
                    [sys.executable, "-I", ROOT / "find_skill.py", *args],
                    capture_output=True,
                    text=True,
                    cwd=td,
                    check=True,
                )

            filtered = json.loads(
                cli("--provider", "reddit", "--json", "--limit", "1000").stdout
            )
            self.assertTrue(filtered)
            self.assertTrue(
                all(
                    any(p.startswith("reddit/") for p in t["swanyo"]["candidates"])
                    for t in filtered
                )
            )
            for profile in ("mapped", "discover", "model", "local"):
                subset = json.loads(
                    cli("--swanyo", profile, "--json", "--limit", "1000").stdout
                )
                self.assertTrue(subset)
                self.assertTrue(
                    all(
                        (
                            s["swanyo"]["model_role"]
                            if profile == "model"
                            else s["swanyo"]["mode"] == profile
                        )
                        for s in subset
                    )
                )
            selected = filtered[0]["name"]
            cli("--install", selected, "--to", td)
            self.assertTrue((Path(td) / selected / "references/swanyo.md").is_file())

    def test_cli_with_no_configuration(self):
        env = {k: v for k, v in os.environ.items() if not k.startswith("SWANYO_")}
        result = subprocess.run(
            [sys.executable, "-I", ROOT / "swanyo_tools.py", "models"],
            capture_output=True,
            env=env,
        )
        self.assertEqual(result.returncode, 2)
        self.assertFalse(result.stdout)
        self.assertIn(b"SWANYO_MODEL_API_KEY", result.stderr)
        self.assertNotIn(b"Traceback", result.stderr)

    def test_permissions_and_schema_must_agree(self):
        source = WITH_MCP["swanyo"]["candidates"][0]
        provider, operation = source.split("/")
        for conflict in ("denied", "no_field", "unsafe_key"):

            class Reply(Inspector):
                def __call__(self, url, event, headers):
                    r = super().__call__(url, event, headers)
                    if event["params"].get("name") == "swanyo_describe_capability":
                        data = r["result"]["structuredContent"]
                        if conflict == "denied":
                            data["query_allowed"] = False
                        elif conflict == "no_field":
                            data["input_schema"]["properties"] = {
                                "page": {"type": "integer"}
                            }
                        else:
                            data["input_schema"]["properties"][
                                "swy_" + "live_" + "a" * 20
                            ] = {}
                    return r

            with self.subTest(issue=conflict), self.assertRaises(sw.Stop):
                sw.MCPClient(Reply(source)).inspect(WITH_MCP, source)

    def test_mcp_sensitive_values_and_identity(self):
        for value in [
            "SWANYO_" + "MCP_TOKEN" + "=" + "demo" + "_" + "value",
            "u" + "/" + "unit_test_profile",
            json.dumps(
                {"reddit_" + "id": "example_ref", "user" + "name": "example_name"}
            ),
        ]:
            with self.assertRaises(sw.Stop):
                sw.send_review(WITH_MODEL, value, "model", "messages", self.fail)

        def fake(url, body=None, headers=None):
            if not body:
                return {"data": [dict(id="m", kind="chat", protocols=["chat"])]}
            return {
                "model": "different",
                "choices": [{"message": {"content": "demo"}, "finish_reason": "stop"}],
            }

        out = sw.send_review(WITH_MODEL, "text", "m", "chat", fake)
        self.assertFalse(out["model_match"])
        self.assertFalse(out["usable_for_comparison"])
        self.assertEqual(
            (out["requested_model"], out["reported_model"]), ("m", "different")
        )

    def test_http_errors_do_not_disclose_source(self):
        fake_secret = "SYNTHETIC_SERVER_CONTENT"
        with (
            patch.dict(
                os.environ,
                dict.fromkeys(["SWANYO_MODEL_API_KEY"], "synthetic-" + str(1)),
            ),
            patch.object(sw.urllib.request, "build_opener") as new,
        ):
            new.return_value.open.side_effect = sw.http.client.BadStatusLine(
                fake_secret
            )
            with self.assertRaises(sw.Stop) as err:
                sw.call(sw.MODELS)
            self.assertNotIn(fake_secret, str(err.exception))
            self.assertEqual(new.return_value.open.call_count, 1)

    def test_tool_list_next_cursor(self):
        class Pages(Inspector):
            def __call__(self, url, event, headers):
                if event["method"] == "tools/list" and "cursor" not in event["params"]:
                    return dict(
                        jsonrpc="2.0",
                        id=event["id"],
                        result={"tools": [], "nextCursor": "page-2"},
                    )
                return super().__call__(url, event, headers)

        source = WITH_MCP["swanyo"]["candidates"][0]
        self.assertIn("swanyo_describe_capability", sw.MCPClient(Pages(source)).tools)

    def test_events_ignore_other_ids_and_notifications(self):
        msg = (
            b':ping\n\nevent: message\ndata: {"method":"notice"}\n\n'
            b'data: {"id":1,"result":{}}\n\n'
            b'data: {"jsonrpc":"2.0",\n'
            b'data: "id":2,"result":{"done":true}}\n\n'
        )
        self.assertTrue(sw.read_event(io.BytesIO(msg), 2)["result"]["done"])
        with self.assertRaises(sw.Stop):
            sw.read_event(io.BytesIO(msg), 3)

    def test_session_routing_and_credentials(self):
        from email.message import Message

        headers = Message()
        headers["Content-Type"] = "application/json"
        headers["Mcp-Session-Id"] = "session-fixture"

        class WebResponse(io.BytesIO):
            status = 200

        def reply():
            r = WebResponse(b"{}")
            r.headers = headers
            return r

        session = {}
        with (
            patch.dict(
                os.environ,
                dict(
                    zip(
                        ["SWANYO_MCP_TOKEN", "SWANYO_MODEL_API_KEY"],
                        ["demo-a", "demo-b"],
                    )
                ),
            ),
            patch.object(sw.urllib.request, "build_opener") as new,
        ):
            transport = new.return_value.open
            transport.side_effect = lambda *_, **kw: reply()
            sw.call(sw.MCP, {"method": "initialize"}, session=session)
            sw.call(sw.MCP, {"method": "tools/list"}, session=session)
            sw.call(sw.MODELS, session=session)
            requests = [
                dict((k.lower(), v) for k, v in c.args[0].header_items())
                for c in transport.call_args_list
            ]
            self.assertNotIn("mcp-session-id", requests[0])
            self.assertEqual(requests[1]["mcp-session-id"], "session-fixture")
            self.assertNotIn("mcp-session-id", requests[2])
            self.assertNotEqual(
                requests[1]["authorization"], requests[2]["authorization"]
            )
