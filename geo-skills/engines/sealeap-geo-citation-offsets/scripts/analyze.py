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
    fields(data, "parts annotations")
    parts = rows(data["parts"])
    require(all(isinstance(p, str) for p in parts), "parts must contain strings")
    boundaries = {}
    results = []
    require(isinstance(data["annotations"], list), "expected an annotation list")
    for n, row in enumerate(data["annotations"], 1):
        fields(row, "unit part start end sources links")
        unit = row["unit"]
        require(unit in ("codepoint", "utf8"), "choose codepoint or utf8")
        result = {"row": n, "unit": unit, "span": None, "links": None, "issues": []}
        results.append(result)
        issues = result["issues"]
        for key in ("part", "start", "end", "sources"):
            if row[key] is not None:
                integer(row[key])
        result["part"] = row["part"]
        count, links = row["sources"], row["links"]
        if links is not None:
            require(isinstance(links, list), "links must be an array of source indexes")
            for index in links:
                integer(index)
        if count is None or links is None:
            issues.append("source_mapping_unknown")
        elif not links:
            issues.append("no_mapped_source")
        elif any(i >= count for i in links):
            issues.append("source_out_of_range")
        else:
            result["links"] = len(set(links))
            if len(links) != len(set(links)):
                issues.append("duplicate_index")
        number, start, end = (row[k] for k in ("part", "start", "end"))
        if None in (number, start, end):
            issues.append("missing_span")
            continue
        if number >= len(parts):
            issues.append("missing_part")
            continue
        if end <= start:
            issues.append("empty_or_reversed")
            continue
        text = parts[number]
        if unit == "utf8":
            if number not in boundaries:
                offset = 0
                indexes = {0: 0}
                for pos, char in enumerate(text, 1):
                    offset += len(char.encode("utf-8"))
                    indexes[offset] = pos
                boundaries[number] = (indexes, offset)
            mapping, size = boundaries[number]
            if end > size:
                issues.append("past_end")
                continue
            if start not in mapping or end not in mapping:
                issues.append("inside_codepoint")
                continue
            start, end = mapping[start], mapping[end]
        elif end > len(text):
            issues.append("past_end")
            continue
        result["span"] = [start, end]
    return {"annotations": results, "no_issues": sum(not r["issues"] for r in results)}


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
