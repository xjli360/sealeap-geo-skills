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


def integer(value):
    require(type(value) is int and value >= 0, "expected a non-negative integer")
    return value


def unique(pairs):
    out = {}
    for key, value in pairs:
        require(key not in out, "duplicate JSON key")
        out[key] = value
    return out


def reject(_):
    raise InputError("invalid JSON number")


def analyze(data):
    fields(data, "complete bins")
    require(type(data["complete"]) is bool, "complete must be boolean")
    bins = rows(data["bins"])
    a, b = [], []
    for pair in bins:
        fields(pair, "before after")
        a.append(None if pair["before"] is None else integer(pair["before"]))
        b.append(None if pair["after"] is None else integer(pair["after"]))
    missing = [a.count(None), b.count(None)]
    require(not data["complete"] or not any(missing), "nulls require complete=false")
    n, m = sum(x for x in a if x is not None), sum(x for x in b if x is not None)
    result = dict(before_total=n, after_total=m, distance=None, delta_pp=None)
    if not data["complete"]:
        return {
            "before_known": n,
            "after_known": m,
            "missing_by_period": missing,
            "status": "incomplete",
            "distance": None,
            "delta_pp": None,
        }
    if n == 0 or m == 0:
        return {**result, "status": "no_denominator"}
    changes = [y / m - x / n for x, y in zip(a, b)]
    return {
        **result,
        "status": "compared",
        "distance": round(sum(map(abs, changes)) / 2, 8),
        "delta_pp": [round(v * 100, 8) for v in changes],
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
