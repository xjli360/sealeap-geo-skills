"""Offline behavior checks for geo. All examples are synthetic."""

import copy
import json
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "geo-skills"
TOOLS = {
    p.name.removeprefix("sealeap-geo-"): p
    for p in (s.parents[1] for s in ROOT.glob("*/*/scripts/analyze.py"))
}
RUN = {
    k: runpy.run_path(str(p / "scripts/analyze.py"))["analyze"]
    for k, p in TOOLS.items()
}


def example(name):
    return json.loads((TOOLS[name] / "assets/example.json").read_text(encoding="utf-8"))


class Workflows(unittest.TestCase):
    def test_invalid_inputs(self):
        for k, fn in RUN.items():
            for bad in (None, [], 0, {}, {"wrong": 0}):
                with self.subTest(k=k, bad=bad), self.assertRaises(ValueError):
                    fn(bad)

    def test_determinism(self):
        for k, fn in RUN.items():
            value = example(k)
            backup = copy.deepcopy(value)
            self.assertEqual(fn(value), fn(backup))
            self.assertEqual(value, example(k))

    def test_separate_denominators(self):
        data = example("visibility")
        result = RUN["visibility"](data)["groups"][0]
        self.assertEqual(result["attempts"], 5)
        self.assertEqual(result["answered"], 3)
        self.assertEqual(result["excluded"], dict(timeout=1, refusal=1, error=0))
        self.assertAlmostEqual(result["mention"]["rate"], 2 / 3)
        self.assertEqual(result["owned"]["rate"], 0.5)
        self.assertEqual(result["both"]["observed"], 2)

    def test_no_data_is_not_zero(self):
        data = example("visibility")
        rows = data["runs"]
        rows[3]["device"] = "tablet"
        by_device = {g["device"]: g for g in RUN["visibility"](data)["groups"]}
        self.assertIsNone(by_device["tablet"]["owned"]["rate"])
        self.assertEqual(by_device["mobile"]["attempts"], 4)
        for r in rows:
            r["owned"] = None
        for g in RUN["visibility"](data)["groups"]:
            self.assertIsNone(g["both"]["rate"])

    def test_attempt_integrity(self):
        for edit in (
            {"id": "a"},
            {"mention": 1},
            {"status": "bad"},
            {"status": "error"},
            {"question": " "},
        ):
            data = example("visibility")
            data["runs"][1].update(edit)
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                RUN["visibility"](data)

    def test_stability_sets(self):
        data = example("citation-drift")
        data["pairs"].append({"question": "q4", "old": [], "new": ["z", "z"]})
        result = RUN["citation-drift"](data)
        self.assertEqual(result["scored"], 2)
        self.assertAlmostEqual(result["mean_jaccard"], 1 / 3)
        self.assertEqual(result["pairs"][0]["kept"], ["a", "b"])
        self.assertEqual(result["pairs"][1]["status"], "both_empty")
        self.assertEqual(result["pairs"][2]["status"], "missing")
        self.assertEqual(result["pairs"][3]["jaccard"], 0)
        data["pairs"] = data["pairs"][1:3]
        self.assertIsNone(RUN["citation-drift"](data)["mean_jaccard"])

    def test_non_comparable_waves(self):
        data = example("citation-drift")
        data["after"] = data["before"]
        with self.assertRaises(ValueError):
            RUN["citation-drift"](data)

    def test_joint_and_conflict(self):
        data = example("claim-support")
        result = RUN["claim-support"](data)
        self.assertEqual(result["claim_coverage"], 0.5)
        self.assertEqual(result["direct_rate"], 0.25)
        self.assertEqual(result["unread_links"], 1)
        data["claims"][0]["links"].append({"source": "another", "verdict": "conflict"})
        result = RUN["claim-support"](data)
        self.assertEqual(result["claim_coverage"], 0.25)
        self.assertEqual(result["direct_rate"], 0.2)
        self.assertEqual(result["conflicts"], ["a", "d"])
        data["claims"][1]["joint_basis"] = None
        self.assertEqual(RUN["claim-support"](data)["claim_coverage"], 0)

    def test_no_citations(self):
        claim = {"id": "A", "links": [], "joint_basis": None}
        result = RUN["claim-support"]({"claims": [claim]})
        self.assertIsNone(result["direct_rate"])
        self.assertEqual(result["claim_coverage"], 0)
        claim["joint_basis"] = "no sources"
        with self.assertRaises(ValueError):
            RUN["claim-support"]({"claims": [claim]})

    def test_offer_comparability(self):
        data = example("offer-parity")
        result = RUN["offer-parity"](data)["comparisons"]
        self.assertEqual(result[0]["page_to_card"]["price_delta_minor"], -1000)
        self.assertEqual(result[1]["feed_to_page"]["check"], ["basis"])
        self.assertEqual(result[1]["page_to_card"]["status"], "missing")
        for attr, value in [
            ("variant", "red-39"),
            ("sku", "002"),
            ("basis", None),
            ("market", "GB"),
            ("seller", "B"),
            ("currency", "CAD"),
            ("window", "W2"),
        ]:
            obj = copy.deepcopy(data)
            obj["comparisons"][0]["card"][attr] = value
            check = RUN["offer-parity"](obj)["comparisons"][0]["page_to_card"]
            self.assertEqual(check, {"status": "not_comparable", "check": [attr]})

    def test_two_unknown_options(self):
        obj = example("offer-parity")
        case = obj["comparisons"][0]
        for label in ("page", "card"):
            case[label]["variant"] = None
        result = RUN["offer-parity"](obj)["comparisons"][0]["page_to_card"]
        self.assertEqual(result["status"], "not_comparable")

    def test_offer_incomplete_and_different(self):
        obj = example("offer-parity")
        card = obj["comparisons"][0]["card"]
        card["price_minor"] = None

        def check():
            return RUN["offer-parity"](obj)["comparisons"][0]["page_to_card"]

        self.assertEqual(check()["status"], "incomplete")
        card["stock"] = "out_of_stock"
        self.assertEqual(check()["status"], "different")
        self.assertIsNone(check()["price_delta_minor"])
        for x in (-1, 1.1, False):
            card["price_minor"] = x
            with self.assertRaises(ValueError):
                check()

    def test_known_and_missing_strata(self):
        obj = example("prompt-weights")
        self.assertEqual(RUN["prompt-weights"](obj)["weighted"], 0.26)
        obj["strata"][1].update(hits=0, observed=0)
        result = RUN["prompt-weights"](obj)
        self.assertIsNone(result["weighted"])
        self.assertEqual(result["bounds"], [0.18, 0.98])
        for x in obj["strata"]:
            x.update(hits=0, observed=0)
        result = RUN["prompt-weights"](obj)
        self.assertIsNone(result["unweighted"])
        self.assertEqual(result["bounds"], [0, 1])

    def test_invalid_stratum(self):
        for edit in ({"hits": 11}, {"weight_bp": 3001}, {"hits": -1}, {"hits": True}):
            data = example("prompt-weights")
            data["strata"][0].update(edit)
            with self.assertRaises(ValueError):
                RUN["prompt-weights"](data)
