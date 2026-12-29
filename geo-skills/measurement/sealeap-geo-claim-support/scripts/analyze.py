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
    fields(data, "claims")
    seen, contradictions, pending = set(), [], []
    supported = reviewed = direct = blocked = 0
    for row in rows(data["claims"]):
        fields(row, "id links joint_basis")
        cid = label(row["id"])
        require(cid not in seen, "duplicate claim")
        seen.add(cid)
        require(isinstance(row["links"], list), "links must be a list")
        links = {}
        for link in row["links"]:
            fields(link, "source verdict")
            src = label(link["source"])
            require(src not in links, "duplicate source within a claim")
            verdict = label(link["verdict"])
            require(
                verdict in ("full", "partial", "conflict", "unrelated", "unread"),
                "invalid verdict",
            )
            links[src] = verdict
            if verdict == "unread":
                blocked += 1
            else:
                reviewed += 1
                direct += int(verdict == "full")
        joint = row["joint_basis"]
        if joint is not None:
            label(joint)
            require(
                list(links.values()).count("partial") >= 2,
                "joint support requires multiple partial sources",
            )
        if "conflict" in links.values():
            contradictions.append(cid)
        elif "full" in links.values() or joint is not None:
            supported += 1
        else:
            pending.append(cid)
    return {
        "total_claims": len(seen),
        "supported_without_conflict": supported,
        "claim_coverage": ratio(supported, len(seen)),
        "conflicts": contradictions,
        "unresolved": pending,
        "unread_links": blocked,
        "reviewed_links": reviewed,
        "direct_links": direct,
        "direct_rate": ratio(direct, reviewed),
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
