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
    fields(data, "runs")
    seen, groups = set(), {}
    dims = "engine market device wave bank".split()
    for row in rows(data["runs"]):
        fields(row, "engine market device wave bank id question status mention owned")
        key = tuple(label(row[d]) for d in dims)
        uid = label(row["id"])
        require(uid not in seen, "duplicate attempt id")
        seen.add(uid)
        status = label(row["status"])
        require(status in ("ok", "timeout", "refusal", "error"), "invalid status")
        flags = row["mention"], row["owned"]
        require(all(f is None or type(f) is bool for f in flags), "use boolean or null")
        require(
            status == "ok" or flags == (None, None),
            "no observations for failed attempts",
        )
        label(row["question"])
        groups.setdefault(key, []).append(row)
    result = []
    for key, attempts in sorted(groups.items()):
        valid = [r for r in attempts if r["status"] == "ok"]
        rec = dict(zip(dims, key))
        rec["attempts"] = len(attempts)
        rec["answered"] = len(valid)
        rec["distinct_questions_answered"] = len({r["question"] for r in valid})
        rec["excluded"] = {
            s: sum(r["status"] == s for r in attempts)
            for s in ("timeout", "refusal", "error")
        }
        for key_name in ("mention", "owned", "both"):
            cols = ("mention", "owned") if key_name == "both" else (key_name,)
            observed = [r for r in valid if all(r[c] is not None for c in cols)]
            hits = sum(all(r[c] for c in cols) for r in observed)
            rec[key_name] = {
                "hits": hits,
                "observed": len(observed),
                "unknown": len(valid) - len(observed),
                "rate": ratio(hits, len(observed)),
            }
        result.append(rec)
    return {"unit": "answer", "groups": result}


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
