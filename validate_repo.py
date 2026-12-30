#!/usr/bin/env python3
"""Offline integrity check for the SeaLeap geo collection. Does not import skill scripts."""

import ast
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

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


# Only the reviewed files at the exact revisions registered below are valid
# outbound GitHub references, alongside the linked SeaLeap project roots.
UPSTREAMS = {
    "G01": ["GEO-optim/GEO", "c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888", "Apache-2.0"],
    "G02": ["elmohq/elmo", "42997d3b338192f3d2ca101f13e74fdaa8438d8c", "MIT"],
    "G03": [
        "limelit-co/open",
        "f2eebc925f11fbfabe4123f6052cb58b823ce155",
        "Apache-2.0",
    ],
    "G04": ["ansvisor/ansvisor", "559c583f676bf84cd3e97d087829a2eb59016ad7", "MIT"],
    "G05": [
        "vibrantlabsai/ragas",
        "8c63f10d500c44efbf24fdb9e2920de2104c321c",
        "Apache-2.0",
    ],
    "G06": [
        "confident-ai/deepeval",
        "faddf9fdd909f3aa79c564ca24955739570ff8f1",
        "Apache-2.0",
    ],
    "G07": ["microsoft/promptflow", "33a68c9d3cf349d7fdfad1f41969af27543c0406", "MIT"],
    "G08": [
        "openai/openai-python",
        "bf69c6d0b4cd2891da381c2caff3f16048f998b3",
        "Apache-2.0",
    ],
    "G09": [
        "googleapis/python-genai",
        "5a43de52539bab3b6538cc8fcfe3eb1ffe691923",
        "Apache-2.0",
    ],
    "G10": [
        "geo-team-red/geo-optimizer",
        "fd99d4d9334d06906af1a1346aa60a0259119be8",
        "MIT",
    ],
    "G11": ["oneglanse/oneglanse", "fceb458c31e765f7ab1850151596bc0e80563956", "MIT"],
    "G12": ["crawlseo/crawlseo", "7f06948973c995cd59e330885d15be12fb500bee", "MIT"],
    "G13": [
        "everyinfra/seo-skills",
        "4bd8646ccef21e8f7c782635a8d47c9015c3bc0e",
        "Apache-2.0",
    ],
    "G14": ["seranking/seo-skills", "a681ed55113e92449fc9328337c8e1ce13509cfa", "MIT"],
    "G15": [
        "Ryze-AI-Adgent/open-seo-mcp-claude-skills",
        "8a417253da24e8378b609f71fd68411e42d7da7f",
        "MIT",
    ],
    "G16": [
        "google/robotstxt",
        "22b355ff855419e6a3ff8ff09c0ad7fdb17116f9",
        "Apache-2.0",
    ],
}
PUBLIC_GUIDANCE = {
    "https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm",
    "https://www.ncac.gov.cn/xxfb/flfg/flfg_532/202103/t20210309_50530.html",
    "https://www.cnipa.gov.cn/art/2026/5/20/art_104_206437.html",
    "https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository",
    "https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository",
    "https://www.apache.org/licenses/LICENSE-2.0",
    "https://opensource.org/license/mit",
}


def review_sources(check, data, known):
    register = parse(COLLECTION / "assets/github-sources.json")
    review = read(ROOT / "UPSTREAM_REVIEW.md")
    rights = read(ROOT / "THIRD_PARTY_NOTICES.md")
    by_id = {}
    hashes = r"[a-f0-9]{40}"
    for record in register["github"]:
        gid, project, sha = (record[k] for k in ("id", "project", "commit"))
        check(
            gid not in by_id and re.fullmatch(r"G[0-9]{2,}", gid),
            "invalid public project ID",
        )
        check(
            [project, sha, record["license"]] == UPSTREAMS.get(gid),
            "unreviewed revision: " + gid,
        )
        check(
            record["usage"] == "independent_method_and_links"
            and record["scope"]
            and record["method"]
            and record["limitations"],
            "missing boundary: " + gid,
        )
        url = "https:" + "//github.com/" + project
        pin = url + "/tree/" + sha
        check(
            re.fullmatch(hashes, sha) and record["repository"] == url,
            "invalid project: " + gid,
        )
        check(
            pin in review and pin in rights and record["license"] in rights,
            "missing notice: " + gid,
        )
        legal = record["legal_files"]
        refs = record["reviewed_files"]
        check(
            any(f["path"].lower().startswith("license") for f in legal) and refs,
            "missing license: " + gid,
        )
        links = {pin}
        for f in legal + refs:
            name = f["path"]
            check(
                re.fullmatch(r"[\w./()\-]+", name)
                and not name.startswith("/")
                and ".." not in name.split("/"),
                "invalid upstream path: " + gid,
            )
            expected = f"{url}/blob/{sha}/" + quote(name, safe="/._-")
            check(
                f["url"] == expected and re.fullmatch(hashes, f["blob"]),
                "invalid permalink: " + gid,
            )
            check(
                expected in (rights if f in legal else review),
                "unlisted material: " + gid,
            )
            links.add(expected)
        expected_users = sorted(r["name"] for r in data if gid in r["github"])
        check(
            expected_users and expected_users == record["used_by"],
            "reverse project mapping: " + gid,
        )
        by_id[gid] = links
        known.update(links | {url})
    check(set(by_id) == set(UPSTREAMS), "incomplete upstream register")
    return by_id


SETUP_PAGES = {
    "connect": "https://mcp.swanyo.com/connect-agents",
    "access": "https://mcp.swanyo.com/access",
    "tools": "https://mcp.swanyo.com/tools",
    "stores": "https://mcp.swanyo.com/authorizations",
    "contracts": "https://mcp.swanyo.com/call-docs",
    "usage": "https://mcp.swanyo.com/usage",
    "key": "https://model.swanyo.com/key",
    "catalog": "https://model.swanyo.com/model_list",
    "docs": "https://model.swanyo.com/docs",
    "account": "https://model.swanyo.com/console",
}

SWANYO_LINKS = {
    *SETUP_PAGES.values(),
    "https://mcp.swanyo.com",
    "https://mcp.swanyo.com/mcp",
    "https://mcp.swanyo.com/api/client/install-guide",
    "https://model.swanyo.com",
    "https://model.swanyo.com/v1/models",
    "https://model.swanyo.com/docs",
}


def swanyo_checks(check, data, assets):
    directory = parse(assets / "swanyo.json")
    check(
        directory["mcp"] == "https://mcp.swanyo.com/mcp"
        and directory["models"] == "https://model.swanyo.com/v1/models",
        "Swanyo host changed",
    )
    check(
        (ROOT / "SWANYO.md").is_file() and (ROOT / "swanyo_tools.py").is_file(),
        "missing Swanyo guide or helper",
    )
    sources = {r["id"]: r for r in directory["sources"]}
    check(len(sources) == len(directory["sources"]), "duplicate candidate")
    mapping = {k: [] for k in sources}
    dashboard = read(ROOT / "SWANYO.md")
    for url in SETUP_PAGES.values():
        check(url in dashboard, "missing setup page in SWANYO.md")
    for key, s in sources.items():
        check(
            key == s["provider"] + "/" + s["capability"] and key in dashboard,
            "source mapping: " + key,
        )
        check(
            s["schema_status"]
            in {"verified_catalog", "adapter_contract", "configured_contract"}
            and set(s["required"]) <= set(s["fields"]),
            "check live schema: " + key,
        )
        check(
            s["status"] in {"candidate", "store", "needs_contract"}
            and s["verified_at"] == directory["checked_at"],
            "missing verification date",
        )
        check(
            s["requires_store"]
            == (
                s["provider"] in {"amazon-sp-api", "amazon-ads"}
                and s["capability"] != "listStores"
            ),
            "store boundary: " + key,
        )
        check(
            set(s)
            == {
                "id",
                "provider",
                "capability",
                "purpose",
                "fields",
                "required",
                "status",
                "verified_at",
                "schema_status",
                "requires_store",
                "used_by",
            },
            "unexpected fields: " + key,
        )
    for entry in data:
        r = entry["swanyo"]
        name = entry["name"]
        check(
            set(r)
            == {
                "candidates",
                "discovery",
                "store_scoped",
                "mode",
                "model_role",
                "purpose",
            },
            "invalid service profile: " + name,
        )
        ids = r["candidates"]
        expected = (
            "mapped"
            if ids
            else "discover"
            if r["discovery"]
            else "model"
            if r["model_role"]
            else "local"
        )
        check(
            expected == r["mode"] and len(ids) == len(set(ids)),
            "mode or duplicate: " + name,
        )
        check(
            not r["model_role"] or r["model_role"] in directory["model_roles"],
            "unknown role: " + name,
        )
        check(set(ids) <= sources.keys(), "unregistered source: " + name)
        store = any(sources[k]["requires_store"] for k in ids if k in sources)
        check(r["store_scoped"] == store, "store scope: " + name)
        if store:
            mapping["amazon-sp-api/listStores"].append(name)
        base = COLLECTION / entry["path"]
        doc = base / "references/swanyo.md"
        check(r["purpose"] in read(base / "SKILL.md"), "missing task boundary: " + name)
        entrypoint = read(base / "SKILL.md")
        if expected == "local":
            check(not doc.exists(), "local task must stay offline: " + name)
            check(
                not any(u in entrypoint for u in SETUP_PAGES.values()),
                "unexpected setup: " + name,
            )
            continue
        content = read(doc)
        required = set()
        if ids or r["discovery"]:
            required.update(["connect", "tools", "access", "usage", "contracts"])
        if store:
            required.add("stores")
        if r["model_role"]:
            required.update(["key", "docs", "catalog", "account"])
        for key, url in SETUP_PAGES.items():
            check(
                (url in content) == (key in required),
                "incorrect setup route: " + name + "/" + key,
            )
            if key in ("connect", "key", "stores"):
                check(
                    (url in entrypoint) == (key in required),
                    "incorrect first-use link: " + name + "/" + key,
                )
        check(
            r["purpose"] in content
            and "references/swanyo.md" in read(base / "SKILL.md"),
            "lost routing: " + name,
        )
        if ids or r["discovery"]:
            for marker in (
                "swanyo_search_capabilities",
                "swanyo_describe_capability",
                "swanyo_query_data",
                "swanyo_read_result",
                "coverage.next_unread",
                "read_id",
                "coverage.result_complete",
                directory["mcp"],
            ):
                check(marker in content, "missing data contract: " + name)
        if store:
            check(
                all(x in content for x in ("store_target.store", "listStores", "整店")),
                "missing scope: " + name,
            )
        if r["model_role"]:
            check(
                directory["models"] in content and "protocols" in content,
                "missing model contract: " + name,
            )
        for k in ids:
            if k in sources:
                mapping[k].append(name)
                check(
                    k in content and sources[k]["purpose"] in content,
                    "source mismatch: " + name,
                )
    for key, users in mapping.items():
        check(
            users and sorted(users) == sources[key]["used_by"],
            "reverse source mapping: " + key,
        )
    return {
        "sources": len(sources),
        "mapped": sum(bool(x["swanyo"]["candidates"]) for x in data),
        "discovery_only": sum(x["swanyo"]["mode"] == "discover" for x in data),
        "model_assist": sum(bool(x["swanyo"]["model_role"]) for x in data),
        "local_only": sum(x["swanyo"]["mode"] == "local" for x in data),
    }


def validate_url(url, known):
    if url in PUBLIC_GUIDANCE or url in SWANYO_LINKS:
        return True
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
        if url in known:
            return True
        return any(
            url == "https:" + "//github.com/xjli360/" + name + suffix
            for name in PROJECTS
            for suffix in ("", ".git", "/stargazers")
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
                public_fields = {
                    "id",
                    "channel",
                    "observed_at",
                    "used_by",
                    "content_coverage",
                    "limitations",
                }
                if field == "sources":
                    public_fields.update(
                        {"engagement_bands", "metric_verification", "support"}
                    )
                else:
                    public_fields.add("read_scope")
                check(set(r) == public_fields, "unreviewed social metadata: " + ident)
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
    swanyo = swanyo_checks(check, data, assets)
    methods = review_sources(check, data, known)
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
        if r["swanyo"]["mode"] != "local":
            expected = expected | {"references/swanyo.md"}
        if r["github"]:
            expected = expected | {"references/github.md"}
            gh = read(folder / "references/github.md")
            check(
                len(r["github"]) == len(set(r["github"])), "duplicate project: " + name
            )
            for gid in r["github"]:
                check(
                    gid in methods
                    and all(u in gh for u in methods[gid])
                    and gid in read(folder / "references/evidence.md"),
                    "missing portable source: " + name + "/" + gid,
                )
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
        github_projects=len(methods),
        github_skills=sum(bool(s["github"]) for s in data),
        swanyo=swanyo,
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
