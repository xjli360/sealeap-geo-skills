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
    fields(data, "strata")
    known_weight = total_weight = hits = n = 0
    subtotal = 0.0
    seen, missing = set(), []
    for obj in rows(data["strata"]):
        fields(obj, "name weight_bp hits observed")
        name = label(obj["name"])
        require(name not in seen, "duplicate stratum")
        seen.add(name)
        weight = integer(obj["weight_bp"])
        total_weight += weight
        h, count = integer(obj["hits"]), integer(obj["observed"])
        require(h <= count, "hits exceed observed")
        n += count
        hits += h
        if count:
            known_weight += weight
            subtotal += weight * (h / count)
        elif weight:
            missing.append(name)
    require(total_weight == 10000, "weights must add to 10000 basis points")
    return {
        "unweighted": ratio(hits, n),
        "missing": missing,
        "weighted": None if missing else ratio(subtotal, 10000),
        "bounds": [
            ratio(subtotal, 10000),
            ratio(subtotal + 10000 - known_weight, 10000),
        ],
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
