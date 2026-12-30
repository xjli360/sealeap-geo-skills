#!/usr/bin/env python3
"""Find a SeaLeap skill locally. Copy one exact package only on an explicit request."""

import argparse
import json
import os
import re
import shutil
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COLLECTION = ROOT / "geo-skills"
ALIASES = {
    "wx": "微信",
    "wechat": "微信",
    "xhs": "小红书",
    "rednote": "小红书",
    "小红薯": "小红书",
    "douyin": "抖音",
    "tk": "tiktok",
    "dy": "抖音",
    "ins": "instagram",
    "ig": "instagram",
    "yt": "youtube",
    "twitter": "x",
    "redits": "reddit",
    "redit": "reddit",
    "bilibili": "b 站",
    "b站": "b 站",
    "小破站": "b 站",
    "油管": "youtube",
    "gsc": "search console",
    "公众号": "公众号",
    "手机端": "移动",
    "百度": "百度",
    "谷歌": "google",
    "桌面端": "桌面",
}


# Official web pages for people. API endpoints are not sign-in pages.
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


def setup_services(entry):
    route = entry["swanyo"]
    if route["candidates"] or route["discovery"]:
        yield "mcp"
    if route["model_role"]:
        yield "model"


def setup_steps(entry):
    """Check only CLI variables for relevant services. Never probe another app."""
    for service in setup_services(entry):
        mcp = service == "mcp"
        variable = "SWANYO_MCP_TOKEN" if mcp else "SWANYO_MODEL_API_KEY"
        value = os.environ.get(variable, "").strip()
        state = "present_unverified"
        if not value:
            state = "missing_in_shell"
        elif (
            value.startswith("swy_models_" if mcp else "swy_live_")
            or not value.isascii()
            or not all(32 < ord(c) < 127 for c in value)
        ):
            state = "check_credential_type"
        item = {
            "service": "Swanyo MCP" if mcp else "Swanyo Model",
            "variable": variable,
            "state": state,
            "verify": (
                "在 Agent 里刷新工具并搜索所需能力，核对权限与参数。"
                if mcp
                else "检查当前授权的可用对话模型和协议，不发起推理。"
            ),
        }
        if state != "present_unverified":
            item["url"] = SETUP_PAGES["connect" if mcp else "key"]
            item["action"] = (
                "选择你的 Agent，按官网指引登录授权并刷新工具。"
                if mcp
                else "在令牌管理中选择或新建令牌，授权所需模型并在客户端安全配置。"
            )
        yield item


def installation_notice(entry):
    missing = [s for s in setup_steps(entry) if "url" in s]
    if not missing:
        return
    print("当前终端未见可用的对应配置。若 Agent 已单独授权，可跳过。", file=sys.stderr)
    for s in missing:
        print(f"{s['service']} · {s['action']} {s['url']}", file=sys.stderr)
    print("请勿在聊天中发送密钥。已安装的技能可先处理本地资料。", file=sys.stderr)


def norm(value):
    return unicodedata.normalize("NFKC", value).casefold().strip()


def score(entry, query):
    if not query:
        return 1
    if norm(entry["name"]) == query:
        return 10000
    title = norm(entry["title"])
    body = norm(" ".join([entry["question"], entry["inputs"], *entry["columns"]]))
    slug = entry["name"].split("-", 2)[2]
    points = 0
    for raw in query.split():
        word = ALIASES.get(raw, raw)
        if word == "x":
            points += (
                70 if slug.startswith("x-") else 50 if re.search(r"\bx\b", title) else 0
            )
        elif word in title:
            points += 40
        elif word == slug or word in slug.split("-"):
            points += 30
        elif word in body:
            points += 18
        elif word in slug:
            points += 8
        elif re.search(r"[\u3400-\u9fff]", word) and len(word) > 2:
            pieces = set(word[i : i + 2] for i in range(len(word) - 1))
            points += sum(3 if p in title else int(p in body) for p in pieces)
    return points


def install(entry, to):
    name = entry["name"]
    group = entry["group"]
    if not re.fullmatch(r"sealeap-geo-[a-z0-9-]{1,50}", name) or not re.fullmatch(
        "[a-z-]+", group
    ):
        raise ValueError("Invalid package identity")
    src = COLLECTION / group / name
    if (
        entry["path"] != f"{group}/{name}"
        or src.resolve() != src
        or not (src / "SKILL.md").is_file()
        or any(p.is_symlink() for p in src.rglob("*"))
    ):
        raise ValueError("Invalid or linked package")
    destination = Path(to).expanduser().resolve() / name
    if destination.is_relative_to(ROOT):
        raise ValueError("Choose a destination outside this repository")
    if destination.exists() or destination.is_symlink():
        raise ValueError("Destination exists. No overwrite.")
    destination.parent.mkdir(parents=True, exist_ok=True)
    allowed = {
        "SKILL.md",
        "agents/openai.yaml",
        "references/playbook.md",
        "references/evidence.md",
        "LICENSE",
        "NOTICE",
    }
    if entry["swanyo"]["mode"] != "local":
        allowed.add("references/swanyo.md")
    if entry.get("github"):
        allowed.add("references/github.md")
    if entry["tools"]:
        allowed.update(
            {"assets/example.json", "scripts/analyze.py", "references/calculator.md"}
        )
    if not all((src / item).is_file() for item in allowed):
        raise ValueError("Incomplete package")
    destination.mkdir()
    for item in sorted(allowed):
        target = destination / item
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src / item, target)
    return destination


def main():
    catalog = json.loads(
        (COLLECTION / "assets/catalog.json").read_text(encoding="utf-8")
    )
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="*", help="keywords or exact skill name")
    parser.add_argument("--group", choices=sorted(catalog["groups"]))
    parser.add_argument(
        "--github", metavar="ID_OR_REPO", help="filter by project ID or owner/repo"
    )
    parser.add_argument(
        "--tools", action="store_true", help="only skills with offline tools"
    )
    parser.add_argument(
        "--swanyo",
        choices=("mapped", "discover", "model", "local"),
        help="filter by routing",
    )
    parser.add_argument("--provider", help="filter by exact MCP provider")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--json", action="store_true")
    parser.add_argument(
        "--install",
        metavar="EXACT_NAME",
        help="copy a named package without overwriting",
    )
    parser.add_argument("--to", metavar="SKILLS_DIR")
    args = parser.parse_args()
    items = catalog["skills"]
    if args.install is not None or args.to is not None:
        if (
            not (args.install and args.to)
            or args.query
            or args.group
            or args.tools
            or args.github
            or args.swanyo
            or args.provider
            or args.json
        ):
            parser.error("use only --install EXACT_NAME --to SKILLS_DIR")
        matches = [x for x in items if x["name"] == args.install]
        if len(matches) != 1:
            parser.error("not an exact skill name in this collection")
        try:
            print(install(matches[0], args.to), flush=True)
            installation_notice(matches[0])
        except OSError:
            parser.error("Local copy failed. Check the package and destination.")
        except ValueError as exc:
            parser.error(str(exc))
        return 0
    if args.limit < 1:
        parser.error("--limit must be positive")
    query = norm(" ".join(args.query))
    upstream = None
    if args.github is not None:
        registry = json.loads(
            (COLLECTION / "assets/github-sources.json").read_text(encoding="utf-8")
        )
        ids = [
            row["id"]
            for row in registry["github"]
            if norm(args.github) in (norm(row["project"]), norm(row["id"]))
        ]
        if len(ids) != 1:
            parser.error("Use a registered project id or owner/repo.")
        upstream = ids[0]
    ranked = []
    for row in items:
        if (args.group and row["group"] != args.group) or (
            args.tools and not row["tools"]
        ):
            continue
        if upstream and upstream not in row["github"]:
            continue
        routing = row["swanyo"]
        if args.swanyo == "model":
            if not routing["model_role"]:
                continue
        elif args.swanyo and args.swanyo != routing["mode"]:
            continue
        if args.provider and norm(args.provider) not in {
            s.split("/")[0] for s in routing["candidates"]
        }:
            continue
        value = score(row, query)
        if value:
            ranked.append((value, row))
    output = [
        x for _, x in sorted(ranked, key=lambda pair: (-pair[0], pair[1]["name"]))
    ][: args.limit]
    if args.json:
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        for item in output:
            print(
                f"{item['title']}  {item['name']}\n  {item['question']}\n  {COLLECTION.name}/{item['path']}/SKILL.md"
            )
        if not output:
            print("没有匹配结果。试试平台名或更短的任务词。", file=sys.stderr)
    return 0 if output else 1


if __name__ == "__main__":
    sys.exit(main())
