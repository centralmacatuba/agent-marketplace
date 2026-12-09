#!/usr/bin/env python3
"""Report marketplace package pins that no longer match their source branches."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "apm.yml"

# Add every new catalog package and its canonical development branch here.
SOURCE_BRANCHES = {
    "centralmacatuba-mcp": "feat/mcp-server",
    "centralmacatuba-api-lsp": "feat/openapi-lsp-foundation",
}
SHA_RE = re.compile(r"^[0-9a-f]{40}$")


def github_json(url: str) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "centralmacatuba-agent-marketplace-pin-check",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urlopen(Request(url, headers=headers), timeout=20) as response:
        return json.load(response)


def inspect_pin(package: dict) -> tuple[str, str, int, int]:
    name = package["name"]
    source = package["source"]
    pin = package["ref"]
    if not isinstance(source, str) or "/" not in source:
        raise ValueError(f"{name}: source must be owner/repository")
    if not isinstance(pin, str) or not SHA_RE.fullmatch(pin):
        raise ValueError(f"{name}: ref must be a full 40-character commit SHA")
    branch = SOURCE_BRANCHES.get(name)
    if not branch:
        raise ValueError(f"{name}: add its source development branch to SOURCE_BRANCHES")

    owner, repository = source.split("/", 1)
    branch_url = (
        f"https://api.github.com/repos/{owner}/{repository}/branches/"
        f"{quote(branch, safe='')}"
    )
    head = github_json(branch_url)["commit"]["sha"]
    comparison = github_json(
        f"https://api.github.com/repos/{owner}/{repository}/compare/{pin}...{head}"
    )
    return head, comparison["status"], comparison["ahead_by"], comparison["behind_by"]


def main() -> int:
    try:
        config = yaml.safe_load(CONFIG.read_text(encoding="utf-8")) or {}
        packages = config.get("marketplace", {}).get("packages")
        if not isinstance(packages, list) or not packages:
            raise ValueError("apm.yml must declare marketplace.packages")

        failures = []
        names = set()
        for package in packages:
            if not isinstance(package, dict):
                raise ValueError("each marketplace package must be a mapping")
            name = package.get("name", "<unnamed>")
            if name in names:
                raise ValueError(f"duplicate marketplace package: {name}")
            names.add(name)
            head, status, ahead, behind = inspect_pin(package)
            pin = package["ref"]
            if status == "identical":
                print(f"OK {name}: pin matches branch HEAD ({pin})")
            elif status == "ahead" and behind == 0:
                message = (
                    f"STALE {name}: pin {pin[:12]} is {ahead} commit(s) behind "
                    f"{SOURCE_BRANCHES[name]} HEAD {head}"
                )
                print(message)
                failures.append(message)
            else:
                message = (
                    f"REVIEW {name}: pin {pin} vs branch HEAD {head}; "
                    f"status={status}, ahead_by={ahead}, behind_by={behind}"
                )
                print(message)
                failures.append(message)

        summary = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary:
            with open(summary, "a", encoding="utf-8") as output:
                output.write("## Marketplace source pin check\n\n")
                output.write("\n".join(f"- {item}" for item in failures) or "- All pins are current.")
                output.write("\n")
        if failures:
            print("One or more source pins need review.", file=sys.stderr)
            return 1
        print("All marketplace source pins match their configured development branches.")
        return 0
    except (OSError, KeyError, TypeError, ValueError, HTTPError, URLError) as error:
        print(f"Source pin check failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
