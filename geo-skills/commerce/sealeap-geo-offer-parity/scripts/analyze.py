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


def unique(pairs):
    out = {}
    for key, value in pairs:
        require(key not in out, "duplicate JSON key")
        out[key] = value
    return out


def reject(_):
    raise InputError("invalid JSON number")


def analyze(data):
    fields(data, "comparisons")
    identity = ("sku", "variant", "market", "seller", "currency", "basis", "window")
    names = ("feed", "page", "card")
    result, seen = [], set()
    for item in rows(data["comparisons"]):
        fields(item, "id feed page card")
        uid = label(item["id"])
        require(uid not in seen, "duplicate id")
        seen.add(uid)
        parts = [item[key] for key in names]
        for p in parts:
            if p is None:
                continue
            fields(p, " ".join(identity) + " price_minor stock")
            for attr in identity:
                if p[attr] is not None:
                    label(p[attr])
            currency = p["currency"]
            if currency is not None:
                require(
                    len(currency) == 3
                    and currency.isascii()
                    and currency.isalpha()
                    and currency.isupper(),
                    "currency must be three uppercase letters",
                )
            if p["price_minor"] is not None:
                integer(p["price_minor"])
            require(
                p["stock"]
                in (None, "in_stock", "out_of_stock", "preorder", "backorder"),
                "unknown stock code",
            )
        rec = {"id": uid}
        for i, j in ((0, 1), (1, 2), (0, 2)):
            key = names[i] + "_to_" + names[j]
            left, right = parts[i], parts[j]
            if left is None or right is None:
                rec[key] = {"status": "missing"}
                continue
            reasons = [k for k in identity if left[k] is None or left[k] != right[k]]
            if reasons:
                rec[key] = {"status": "not_comparable", "check": reasons}
                continue
            a, b = left["price_minor"], right["price_minor"]
            delta = None if a is None or b is None else b - a
            stock = (
                None
                if None in (left["stock"], right["stock"])
                else left["stock"] == right["stock"]
            )
            state = (
                "different"
                if delta not in (0, None) or stock is False
                else "incomplete"
                if delta is None or stock is None
                else "match"
            )
            rec[key] = {
                "status": state,
                "currency": left["currency"],
                "price_delta_minor": delta,
                "stock_match": stock,
            }
        result.append(rec)
    return {"comparisons": result}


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
