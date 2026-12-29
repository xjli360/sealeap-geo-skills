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
    fields(data, "facts")
    counts = dict(both=0, retrieved_only=0, answered_only=0, neither=0, unknown=0)
    seen = set()
    for fact in rows(data["facts"]):
        fields(fact, "index retrieved answered")
        index = integer(fact["index"])
        require(index not in seen, "duplicate fact index")
        seen.add(index)
        r, a = fact["retrieved"], fact["answered"]
        for v in (r, a):
            require(v is None or type(v) is bool, "use boolean or null")
        if None in (r, a):
            counts["unknown"] += 1
        elif r and a:
            counts["both"] += 1
        elif r:
            counts["retrieved_only"] += 1
        elif a:
            counts["answered_only"] += 1
        else:
            counts["neither"] += 1
    known = len(seen) - counts["unknown"]
    return {
        "total": len(seen),
        "jointly_observed": known,
        "counts": counts,
        "retrieval_rate_on_paired": ratio(
            counts["both"] + counts["retrieved_only"], known
        ),
        "answer_rate_on_paired": ratio(counts["both"] + counts["answered_only"], known),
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
