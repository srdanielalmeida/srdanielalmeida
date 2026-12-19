#!/usr/bin/env python3
"""Refresh the 'Open Source Activity' table in README.md.

Uses only the GitHub REST API and the built-in GITHUB_TOKEN (read access to public data).
Standard library only; no third-party services.
"""
from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

OWNER = "srdanielalmeida"
FEATURED = [
    "music-ai",
    "geoai",
    "sumula-backend",
    "prototipo-sumula",
    "nexora-n8n-blueprints",
    "nexora-geo-worker",
    "danielalmeida.org",
]
README = Path(__file__).resolve().parent.parent / "README.md"
START, END = "<!-- OSS:START -->", "<!-- OSS:END -->"


def api(path: str):
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": f"{OWNER}-profile-updater",
            **({"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.environ.get("GITHUB_TOKEN") else {}),
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise


def row(name: str) -> str:
    repo = api(f"/repos/{OWNER}/{name}")
    if not repo or repo.get("private"):
        return f"| {name} | — | — | — |"
    release = api(f"/repos/{OWNER}/{name}/releases/latest")
    rel = f"[{release['tag_name']}]({release['html_url']})" if release else "—"
    return f"| [{name}]({repo['html_url']}) | {rel} | {repo['stargazers_count']} | {repo['pushed_at'][:10]} |"


def main() -> None:
    lines = ["| Repository | Latest release | Stars | Last push |", "|---|---|---:|---|"]
    lines += [row(n) for n in FEATURED]
    block = f"{START}\n" + "\n".join(lines) + f"\n{END}"
    text = README.read_text(encoding="utf-8")
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if new != text:
        README.write_text(new, encoding="utf-8")
        print("README updated")
    else:
        print("No changes")


if __name__ == "__main__":
    main()
