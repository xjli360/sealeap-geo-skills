#!/usr/bin/env python3
"""SeaLeap offline analysis. See references/calculator.md for the input contract."""

import argparse
import json
import sys
from pathlib import Path


class InputError(ValueError):
    """Only pass messages built from public field names, counts or row numbers."""


def require(condition, message):
    if not condition:
        raise InputError(message)


def fields(item, keys):
    require(isinstance(item, dict), "expected an object")
    required = set(keys.split())
    require(set(item) == required, "required fields: " + ", ".join(sorted(required)))


def rows(value):
    require(isinstance(value, list) and value, "expected a non-empty array")
    return value


def label(value):
    require(
        isinstance(value, str) and value.strip() == value and value,
        "missing or untrimmed label",
    )
    return value


def ratio(a, b):
    return round(a / b, 8) if b else None


def unique(pairs):
    out = {}
    for key, value in pairs:
        require(key not in out, "duplicate JSON key")
        out[key] = value
    return out


def reject(_):
    raise InputError("invalid JSON number")


def analyze(data):
    fields(data, "before after pairs")
    require(label(data["before"]) != label(data["after"]), "waves must differ")
    seen, results, scores = set(), [], []
    for row in rows(data["pairs"]):
        fields(row, "question old new")
        question = label(row["question"])
        require(question not in seen, "duplicate pair")
        seen.add(question)
        sets = []
        for sample in (row["old"], row["new"]):
            require(
                sample is None or isinstance(sample, list), "expected an array or null"
            )
            sets.append(None if sample is None else set(map(label, sample)))
        a, b = sets
        rec = {"question": question, "jaccard": None}
        if a is None or b is None:
            rec["status"] = "missing"
        else:
            rec.update(
                status="paired" if a or b else "both_empty",
                kept=sorted(a & b),
                lost=sorted(a - b),
                added=sorted(b - a),
            )
            if a or b:
                scores.append(len(a & b) / len(a | b))
                rec["jaccard"] = round(scores[-1], 8)
        results.append(rec)
    return {
        "before": data["before"],
        "after": data["after"],
        "pairs": results,
        "scored": len(scores),
        "mean_jaccard": ratio(sum(scores), len(scores)),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON file")
    args = parser.parse_args()
    try:
        source = args.input.read_text(encoding="utf-8-sig")
        data = json.loads(source, object_pairs_hook=unique, parse_constant=reject)
        result = analyze(data)
        print(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False))
        return 0
    except InputError as exc:
        print(f"Invalid input: {exc}", file=sys.stderr)
    except OSError:
        print(
            "Cannot read input or write output. Check local permissions.",
            file=sys.stderr,
        )
    except json.JSONDecodeError as exc:
        print(f"Invalid JSON at line {exc.lineno}, column {exc.colno}", file=sys.stderr)
    except (ValueError, TypeError, OverflowError, RecursionError):
        print("Invalid document, encoding or number.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
