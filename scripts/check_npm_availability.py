#!/usr/bin/env python3
"""Check runtime package versions required by the catalog's published skills."""

from __future__ import annotations

import json
import os
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

# These are runtime dependencies declared by the source SKILL.md files.
REQUIRED_PACKAGES = {
    "@centralmacatuba/api": "0.1.0",
    "@centralmacatuba/mcp": "0.1.2",
    "@centralmacatuba/api-lsp": "0.1.2",
}


def main() -> int:
    results = []
    for package, version in REQUIRED_PACKAGES.items():
        url = (
            f"https://registry.npmjs.org/{quote(package, safe='@')}/"
            f"{quote(version, safe='')}"
        )
        request = Request(url, headers={"Accept": "application/json"})
        try:
            with urlopen(request, timeout=20) as response:
                metadata = json.load(response)
            if metadata.get("name") != package or metadata.get("version") != version:
                raise ValueError(f"registry returned unexpected metadata for {package}@{version}")
            results.append((package, version, True))
            print(f"AVAILABLE {package}@{version}")
        except HTTPError as error:
            if error.code != 404:
                raise
            results.append((package, version, False))
            print(f"NOT YET PUBLISHED {package}@{version}")
        except (URLError, TimeoutError) as error:
            raise RuntimeError(f"could not query npm for {package}@{version}: {error}") from error

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as output:
            output.write("## Runtime npm package availability\n\n")
            for package, version, available in results:
                state = "available" if available else "not yet published"
                output.write(f"- {package}@{version}: {state}\n")
            output.write("\n")
    missing = [(package, version) for package, version, available in results if not available]
    if missing:
        print(
            "Some runtime versions are not published yet. Git-based APM installation "
            "can still succeed, but the corresponding local runtime commands will not work."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
