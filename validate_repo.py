#!/usr/bin/env python3
"""Offline integrity check for the SeaLeap geo collection. Does not import skill scripts."""

import ast
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
KIND = "geo"
COLLECTION = ROOT / f"{KIND}-skills"
REGISTERS = {
    "rule_checks": "official-source-register",
    "sources": "source-register",
    "studies": "studies",
    "leads": "leads",
}
ALLOWED_HOSTS = {
    "about.fb.com",
    "ahrefs.com",
    "api-docs.deepseek.com",
    "arxiv.org",
    "blogs.bing.com",
    "brave.com",
    "cloud.baidu.com",
    "developer.android.com",
    "developer.apple.com",
    "developer.cloud.tencent.com",
    "developer.open-douyin.com",
    "developers.google.com",
    "developers.openai.com",
    "docs.perplexity.ai",
    "docs.volcengine.com",
    "fe.xiaohongshu.com",
    "github.com",
    "help.aliyun.com",
    "help.openai.com",
    "help.pinterest.com",
    "help.shopify.com",
    "help.x.com",
    "img.shields.io",
    "newsroom.tiktok.com",
    "podcasters.apple.com",
    "privacy.claude.com",
    "sealeap.cn",
    "shop.example",
    "support.claude.com",
    "support.google.com",
    "support.microsoft.com",
    "support.reddithelp.com",
    "www.aboutamazon.com",
    "www.bilibili.com",
    "www.indexnow.org",
    "www.kimi.com",
    "www.linkedin.com",
    "www.oceanengine.com",
    "www.pewresearch.org",
    "www.shanghai.gov.cn",
    "www.tencent.com",
    "www2.bing.com",
    "ziyuan.baidu.com",
}
PROJECTS = {
    "sealeap-geo-skills",
    "sealeap-seo-skills",
    "sealeap-amazon-skills",
    "sealeap-ecommerce-skills",
    "awesome-design-md-ecommerce",
}
CHECKS = {
    "local path": r"/(?:Users|home)/[\w.-]+/|/(?:private/)?(?:tmp|var/folders)/\S+",
    "email": r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}",
    "phone": r"(?<!\d)1[3-9]\d{9}(?!\d)",
    "auth material": r"(?i)(?:api[_-]?key|access_token|xsec_token|client_secret|cookie|authorization)\s*[:=]\s*[\w-]{6,}",
    "secret": r"(?:gh[pousr]_|github_pat_|sk-[a-zA-Z0-9_-]{5})[a-zA-Z0-9_-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "social identifier": r"\bBV1[0-9A-Za-z]{9}\b|(?:aweme_id|sec_uid|video_id)\s*[:=]\s*\S+",
    "unfinished": r"\b(?:TO[D]O|FIX[M]E|PLACEHOLD[E]R)\b",
}
SKILL_FILES = {
    "SKILL.md",
    "references/playbook.md",
    "references/evidence.md",
    "agents/openai.yaml",
    "LICENSE",
    "NOTICE",
}
EXTRAS = {"scripts/analyze.py", "assets/example.json", "references/calculator.md"}


def read(path):
    return path.read_text(encoding="utf-8")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Repeated JSON key")
        result[key] = value
    return result


def reject_number(_):
    raise ValueError("Non-finite JSON number")


def parse(path):
    return json.loads(
        read(path), object_pairs_hook=unique_object, parse_constant=reject_number
    )


def validate_url(url, known):
    parts = urlsplit(url.replace("&amp;", "&"))
    host = parts.hostname
    if (
        host not in ALLOWED_HOSTS
        or parts.username
        or parts.password
        or parts.scheme != "https"
    ):
        return False
    if host == "github.com":
        path = parts.path.split("/")
        return (
            len(path) >= 3
            and path[1] == "xjli360"
            and path[2].removesuffix(".git") in PROJECTS
        )
    if host in {"img.shields.io", "sealeap.cn", "shop.example"}:
        return True
    if host == "www.linkedin.com" and not parts.path.startswith("/help/"):
        return False
    if host == "www.bilibili.com" and parts.path != "/opus/1208869908996161576":
        return False
    return url in known


def validate():
    errors = []

    def check(ok, msg):
        if not ok:
            errors.append(msg)

    assets = COLLECTION / "assets"
    catalog = parse(assets / "catalog.json")
    data = catalog["skills"]
    check(catalog["collection"] == f"sealeap-{KIND}-skills", "wrong collection")
    check(len(data) >= 100, "incomplete collection")
    names = {r["name"] for r in data}
    check(len(names) == len(data), "repeated name")
    counts = Counter(r["group"] for r in data)
    check(set(counts) == set(catalog["groups"]), "group catalog mismatch")
    check(all(n >= 20 for n in counts.values()), "incomplete group")
    check(len({item["question"] for item in data}) == len(data), "duplicate task")
    files = []
    for path in ROOT.rglob("*"):
        rel = path.relative_to(ROOT)
        if ".git" in rel.parts:
            continue
        check(not path.is_symlink(), "symlink: " + str(rel))
        if "__pycache__" in rel.parts or rel.name == ".DS_Store" or not path.is_file():
            continue
        files.append(path)
    if errors:
        return {"ok": False, "errors": errors}
    registers, reverse, known = {}, {}, set()
    sources_text = read(COLLECTION / "SOURCES.md")
    for field, fn in REGISTERS.items():
        reg = parse(assets / (fn + ".json"))
        check(reg["edition"] == catalog["edition"], fn + " edition mismatch")
        entries = reg[field]
        registers[field] = {r["id"]: r for r in entries}
        check(len(registers[field]) == len(entries), fn + " duplicate record")
        for r in entries:
            ident = r["id"]
            check(
                ident not in reverse and ident in sources_text,
                "id conflict or missing in sources: " + ident,
            )
            reverse[ident] = []
            if field in ("sources", "leads"):
                check(
                    not {
                        "url",
                        "author",
                        "handle",
                        "metrics",
                        "origin",
                        "user_id",
                        "video_id",
                    }
                    & set(r),
                    "private mapping: " + ident,
                )
                check(
                    r["content_coverage"] and r["limitations"],
                    "missing coverage: " + ident,
                )
                if field == "sources":
                    check(
                        r["engagement_bands"]
                        and r["metric_verification"]
                        in {
                            "search_index",
                            "public_page",
                            "live_public_api",
                            "authenticated_browser",
                        },
                        "bad public evidence: " + ident,
                    )
            else:
                check(
                    r["url"] in sources_text and r["scope"],
                    "missing scope or link: " + ident,
                )
                known.add(r["url"])
    header = read(ROOT / "README.md")
    overview = read(COLLECTION / "README.md")
    check(
        f"Skills-{len(data)}-" in header and f"{len(data)} 个可独立安装" in header,
        "README count mismatch",
    )
    check(
        "assets/sealeap-logo.png" in header and "https://sealeap.cn/" in header,
        "missing branding",
    )
    logo = ROOT / "assets/sealeap-logo.png"
    check(logo.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), "invalid logo")
    license_text = read(ROOT / "LICENSE")
    check(
        "Permission is hereby granted" in license_text
        and "Copyright (c) 2026 SeaLeap" in license_text,
        "MIT license",
    )
    check(
        {
            p.parent.relative_to(COLLECTION).as_posix()
            for p in COLLECTION.rglob("SKILL.md")
        }
        == {r["path"] for r in data},
        "catalog paths differ from package tree",
    )
    instructions, package_roots = set(), {}
    for r in data:
        name = r["name"]
        check(
            re.fullmatch("sealeap-" + KIND + r"-[a-z0-9]+(?:-[a-z0-9]+)*", name)
            and len(name) <= 64,
            "name: " + name,
        )
        folder = COLLECTION / r["path"]
        check(
            r["path"] == r["group"] + "/" + name
            and folder.resolve().is_relative_to(COLLECTION),
            "path: " + name,
        )
        if errors and not folder.resolve().is_relative_to(COLLECTION):
            continue
        package_roots[folder] = name
        check(
            r["path"] + "/SKILL.md" in overview
            and name + "/SKILL.md" in read(folder.parent / "README.md"),
            "index: " + name,
        )
        expected = SKILL_FILES.union(EXTRAS if r["tools"] else set())
        check(
            {
                p.relative_to(folder).as_posix()
                for p in folder.rglob("*")
                if p.is_file()
                and "__pycache__" not in p.parts
                and p.name != ".DS_Store"
            }
            == expected,
            "portable files: " + name,
        )
        for f in ("LICENSE", "NOTICE"):
            check(
                read(folder / f) == read(ROOT / f),
                "license or notice mismatch: " + name,
            )
        body = read(folder / "SKILL.md")
        first = body.splitlines()
        check(
            first[:2] == ["---", "name: " + name] and first[5] == "---",
            "frontmatter: " + name,
        )
        check(
            20 <= len(json.loads(first[2].removeprefix("description: "))) <= 1024,
            "description: " + name,
        )
        check(
            r["question"] in body
            and r["inputs"] in body
            and "／".join(r["columns"]) in body,
            "task contract: " + name,
        )
        steps = tuple(re.findall(r"^\d+\. (.+)$", body, re.M))
        check(
            len(steps) >= 3 and len(body) > 400 and steps not in instructions,
            "duplicate or short procedure: " + name,
        )
        instructions.add(steps)
        for f in expected - {"SKILL.md", "NOTICE", "LICENSE", "agents/openai.yaml"}:
            check(f in body, "unlinked resource: " + name + "/" + f)
        play = read(folder / "references/playbook.md")
        check(
            "合成演练" in play and all(col in play for col in r["columns"]),
            "playbook: " + name,
        )
        ui = read(folder / "agents/openai.yaml")
        pairs = {k: json.loads(v) for k, v in re.findall(r"^  (\w+): (.*)$", ui, re.M)}
        check(
            ui.startswith("interface:\n")
            and pairs["display_name"] == r["title"]
            and 25 <= len(pairs["short_description"]) <= 64
            and "$" + name in pairs["default_prompt"],
            "UI: " + name,
        )
        proof = read(folder / "references/evidence.md")
        check(r["rule_checks"], "missing rule: " + name)
        for field, reg in registers.items():
            for code in r[field]:
                check(
                    code in reg
                    and re.search(r"(?<![\w-])" + re.escape(code) + r"(?![\w-])", proof)
                    and reg[code].get("url", "") in proof,
                    "missing reference: " + name + "/" + code,
                )
                if code in reverse:
                    reverse[code].append(name)
    for registry in registers.values():
        for code, r in registry.items():
            check(
                reverse[code]
                and sorted(reverse[code]) == sorted(r["used_by"])
                and len(set(reverse[code])) == len(reverse[code]),
                "reverse index: " + code,
            )
    links = 0
    for path in files:
        rel = path.relative_to(ROOT)
        if path == logo:
            continue
        check(
            path.suffix in {".py", ".json", ".md", ".yaml"}
            or path.name in {"LICENSE", "NOTICE", ".gitignore"},
            "unexpected artifact: " + str(rel),
        )
        text = read(path)
        if path.suffix == ".py":
            ast.parse(text)
        if path.suffix == ".json":
            parse(path)
        for label, pattern in CHECKS.items():
            check(not re.search(pattern, text), label + ": " + str(rel))
        for url in re.findall(r"""https?://[^\s<>)"']+""", text):
            check(validate_url(url, known), "unregistered URL in " + str(rel))
        if path.suffix != ".md":
            continue
        scope = next((p for p in path.parents if p in package_roots), ROOT)
        targets = re.findall(r"\[[^\]]+\]\(([^)]+)\)", text) + re.findall(
            r'(?:src|href)="([^"]+)"', text
        )
        for dest in targets:
            if dest.startswith("https://"):
                continue
            value, _, anchor = dest.partition("#")
            target = (path.parent / unquote(value)).resolve() if value else path
            check(
                target.is_relative_to(scope) and target.is_file(),
                "broken local link: " + str(rel) + " -> " + dest,
            )
            if anchor and not value:
                headings = {
                    x.lower().replace(" ", "-")
                    for x in re.findall(r"^#+ (.*)$", text, re.M)
                }
                check(
                    anchor in headings or f'id="{anchor}"' in text,
                    "invalid fragment: " + dest,
                )
            links += 1
    return dict(
        ok=not errors,
        skills=len(names),
        groups=dict(counts),
        registers={k: len(v) for k, v in registers.items()},
        files=len(files),
        local_links=links,
        calculators=sum(bool(s["tools"]) for s in data),
        errors=errors,
    )


if __name__ == "__main__":
    try:
        result = validate()
    except (
        OSError,
        KeyError,
        IndexError,
        ValueError,
        TypeError,
        AttributeError,
        SyntaxError,
    ) as error:
        result = {"ok": False, "errors": [str(error)]}
    print(json.dumps(result, indent=2, ensure_ascii=False))
    sys.exit(0 if result["ok"] else 1)
