#!/usr/bin/env python3
"""Read-only, offline publication checks. Reports categories only, never matched values."""

import argparse
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import unicodedata
from collections import Counter
from pathlib import Path, PurePosixPath
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent
LOGO = "assets/sealeap-logo.png"
REVIEWED_LOGO = "1b27c85750119f6ebe9f67023106085d137e5a7ba0569b65315ed324cc7caa2d"
PUBLIC_TEXT = {".md", ".yaml", ".json", ".py"}
FIXED_FILES = {"LICENSE", "NOTICE", ".gitignore"}
PATTERNS = {
    "swanyo_token": r"""(?:SWANYO_MCP_TOKEN|SWANYO_MODEL_API_KEY)[\"']?\s*[:=]\s*[\"']?[^\s\"'{},;]{4,}""",
    "social_account": r"""(?:(?<![\w])(?:reddit_id|username|author_name|uniqueid)[\"']?\s*[:=]\s*[\"']?[\w.-]{3,}|(?<![\w/])u/[\w-]{3,}\b)""",
    "email": r"(?<![\w.])[\w.+-]{1,64}@[\w.-]{1,128}\.[a-z]{2,24}\b",
    "home_path": r"(?:/(?:users|home)/[^/\s]+/|[a-z]:[\\/]users[\\/]|/(?:private/)?var/folders/)",
    "mobile_cn": r"(?<![\da-f])(?:\+?86[ -]?)?1[3-9]\d[ -]?\d{4}[ -]?\d{4}(?![\da-f])",
    "id_number": r"(?<!\d)[1-9]\d{5}(?:19|20)\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])\d{3}[\dx](?!\d)",
    "credential": r"""(?:bearer\s+[a-z0-9_.~+/-]{8,}|-----BEGIN (?:\w+ )*PRIVATE KEY-----|(?:swy_(?:models|live)_[a-z0-9_-]{8,})|(?:gh[pousr]_|github_pat_|sk-)[a-z0-9_.-]{18,}|AKIA[A-Z0-9]{16})""",
    "sensitive_field": r"""(?:api[_-]?key|secret[_-]?key|authorization|access[_-]?token|refresh[_-]?token|xsec_token|sessionid|client_secret|password|set-cookie|cookie|private_key|login_token)["']?\s*[:=]\s*["']?[^\s"'{},;]{4,}""",
    "url_token": r"""[?&](?:token|access_token|refresh_token|auth|signature|sig|x-amz-signature|x-goog-signature|secret|auth_token|access_key|xsec_token|api_key|session|password|code)=[^\s&#]+""",
    "url_login": r"""https?://[^/\s"'<>]+@""",
    "personal_source": r"""(?:youtube\.com/(?:watch\?|shorts/|channel/|@)|youtu\.be/|douyin\.com/(?:video|note|user)/|tiktok\.com/@|xiaohongshu\.com/(?:explore|user/profile|discovery/item)/|bilibili\.com/video/|space\.bilibili\.com/|mp\.weixin\.qq\.com/s(?:\?|/)|(?:twitter|x)\.com/[\w.-]{1,64}/status/|instagram\.com/(?:p|reel)/|reddit\.com/(?:user|u|r)/|linkedin\.com/(?:in|posts)/|zhihu\.com/(?:people|p|question)/)""",
    "creator_id": r"""\bBV1[a-zA-Z0-9]{9}\b|(?:aweme_?id|author_?id|user_?id|union_?id|open_?id|sec_?uid|video_?id|note_?id|screen_?name|social_?handle)["']?\s*[:=]\s*["']?[\w.-]{3,}""",
    "private_export": r"(?i)(?:git-lfs\.github\.com/spec/|data:(?:audio|image|video)/[^,]{1,90};base64,)",
}
RULES = {key: re.compile(value, re.I) for key, value in PATTERNS.items()}


def categories(text):
    # Check both supplied text and decoded forms seen in JSON and query strings.
    value = unicodedata.normalize("NFKC", text)
    value = re.sub(r"[\u200b-\u200f\ufeff]", "", value).replace("\\/", "/")
    found = set()
    for _ in range(3):
        found.update(key for key, pat in RULES.items() if pat.search(value))
        decoded = unquote(html.unescape(value))
        if decoded == value:
            break
        value = decoded
    return found


def inspect_file(name, data):
    p = PurePosixPath(name)
    if name == LOGO:
        return (
            set()
            if hashlib.sha256(data).hexdigest() == REVIEWED_LOGO
            else {"unreviewed_logo"}
        )
    problems = categories(name)
    if (
        p.name not in FIXED_FILES
        and p.suffix not in PUBLIC_TEXT
        or any(part.startswith(".") and part != ".gitignore" for part in p.parts)
        or p.name.lower().endswith((".local.json", ".private.json"))
    ):
        problems.add("unexpected_file")
    if b"\0" in data:
        return problems | {"unexpected_binary"}
    try:
        body = data.decode("utf-8-sig")
    except UnicodeError:
        return problems | {"unexpected_binary"}
    problems.update(categories(body))
    if p.suffix == ".json":
        try:
            value = json.loads(body)
        except ValueError:
            problems.add("bad_json")
        else:
            problems.update(categories(json.dumps(value, ensure_ascii=False)))
    return problems


def git(*args, source=None):
    out = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        input=source,
        capture_output=True,
        check=True,
        env={**os.environ, "GIT_NO_REPLACE_OBJECTS": "1"},
    )
    return out.stdout


def blobs(ids):
    if not ids:
        return
    ordered = sorted(ids)
    # No checkout of historical revisions and no evaluation of any repository code.
    for i in range(0, len(ordered), 64):
        batch = ordered[i : i + 64]
        buf = git("cat-file", "--batch", source=("\n".join(batch) + "\n").encode())
        start = 0
        for oid in batch:
            end = buf.index(b"\n", start)
            name, kind, size = buf[start:end].split()
            if name.decode() != oid or kind != b"blob":
                raise ValueError("unreadable blob")
            start = end + 1
            end = start + int(size)
            if len(buf) <= end or buf[end : end + 1] != b"\n":
                raise ValueError("truncated object")
            yield oid, buf[start:end]
            start = end + 1


def history(check):
    if Path(git("rev-parse", "--show-toplevel").decode().strip()).resolve() != ROOT:
        raise ValueError("wrong repository")
    if git("rev-parse", "--is-shallow-repository").strip() == b"true":
        raise ValueError("full history required")
    commits = git("rev-list", "--all").decode().splitlines()
    if not commits:
        raise ValueError("no commits to inspect")
    refs = {}

    def add(mode, oid, name):
        if mode not in (b"100644", b"100755"):
            check({"special_git_entry"})
        else:
            refs.setdefault(oid.decode(), set()).add(os.fsdecode(name))

    for commit in commits:
        raw = git("cat-file", "commit", commit)
        headers, _, body = raw.partition(b"\n\n")
        check(categories(body.decode("utf-8", "replace")))
        for line in headers.splitlines():
            if line.startswith((b"author ", b"committer ")):
                # Public GitHub relay addresses are expected on the published commits.
                who = line.decode("utf-8", "replace")
                who = re.sub(r"<[A-Za-z0-9+_.-]+@users\.noreply\.github\.com>", "", who)
                check(categories(who))
        for row in git("ls-tree", "-r", "-z", commit).split(b"\0"):
            if row:
                fields, name = row.split(b"\t", 1)
                mode, _, oid = fields.split()
                add(mode, oid, name)
    for row in git("ls-files", "-s", "-z").split(b"\0"):
        if row:
            fields, name = row.split(b"\t", 1)
            mode, oid, stage = fields.split()
            if stage != b"0":
                check({"unmerged_index"})
            add(mode, oid, name)
    for oid, data in blobs(refs):
        for name in refs[oid]:
            check(inspect_file(name, data))
    return {"commits": len(commits), "distinct_index_and_history_blobs": len(refs)}


def run(scan_history):
    counts = Counter()
    total = 0
    # Directory scan also works for unpacked release archives.
    for path in ROOT.rglob("*"):
        rel = path.relative_to(ROOT)
        if ".git" in rel.parts:
            continue
        if path.is_symlink():
            counts.update(["symlink"])
            continue
        if not path.is_file() or "__pycache__" in rel.parts or path.name == ".DS_Store":
            continue
        total += 1
        counts.update(inspect_file(rel.as_posix(), path.read_bytes()))
    result = {"working_files": total, "history_requested": scan_history}
    if scan_history:
        result.update(history(counts.update))
    return dict(**result, ok=not counts, flags=dict(counts))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--history",
        action="store_true",
        help="also check index and local reachable commits in a full clone",
    )
    options = parser.parse_args()
    try:
        result = run(options.history)
    except (OSError, ValueError, subprocess.SubprocessError, RecursionError):
        result = {
            "ok": False,
            "error": "Incomplete check. Use a readable full clone for --history.",
        }
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["ok"] else 1)
