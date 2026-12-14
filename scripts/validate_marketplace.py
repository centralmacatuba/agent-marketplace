#!/usr/bin/env python3
"""Validate freshly generated APM marketplace artifacts against their source config."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import jsonschema
import yaml
from jsonschema import FormatChecker

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "apm.yml"
SCHEMA_PATH = ROOT / "marketplace.schema.json"
DEFAULT_OUTPUTS = {
    "claude": ".claude-plugin/marketplace.json",
    "codex": ".agents/plugins/marketplace.json",
    "copilot": ".github/plugin/marketplace.json",
}


def load_config() -> tuple[dict, dict[str, str], list[str]]:
    config = yaml.safe_load(CONFIG_PATH.read_text(encoding="utf-8")) or {}
    marketplace = config.get("marketplace")
    if not isinstance(marketplace, dict):
        raise ValueError("apm.yml must contain a marketplace mapping")

    outputs = marketplace.get("outputs")
    if not isinstance(outputs, dict) or not outputs:
        raise ValueError("marketplace.outputs must enable at least one output format")

    paths: dict[str, str] = {}
    for output_format, settings in outputs.items():
        if output_format not in DEFAULT_OUTPUTS:
            raise ValueError(f"unsupported marketplace output format: {output_format}")
        if settings is not None and not isinstance(settings, dict):
            raise ValueError(f"marketplace.outputs.{output_format} must be a mapping")
        settings = settings or {}
        format_config = marketplace.get(output_format) or {}
        if not isinstance(format_config, dict):
            raise ValueError(f"marketplace.{output_format} must be a mapping")
        output_path = (
            format_config.get("output")
            or settings.get("path")
            or DEFAULT_OUTPUTS[output_format]
        )
        if not isinstance(output_path, str) or not output_path.strip():
            raise ValueError(f"invalid output path for {output_format}")
        candidate = Path(output_path)
        if candidate.is_absolute() or ".." in candidate.parts:
            raise ValueError(f"output path must stay inside the repository: {output_path}")
        paths[output_format] = output_path

    packages = marketplace.get("packages") or []
    if not isinstance(packages, list):
        raise ValueError("marketplace.packages must be a list")
    names = []
    for index, package in enumerate(packages):
        if not isinstance(package, dict) or not isinstance(package.get("name"), str):
            raise ValueError(f"marketplace.packages[{index}] must have a name")
        names.append(package["name"])
    if len(names) != len(set(names)):
        raise ValueError("marketplace.packages contains duplicate package names")
    return marketplace, paths, names


def prepare(paths: dict[str, str]) -> None:
    """Require committed outputs, then remove them so pack must recreate each one."""
    for output_path in paths.values():
        tracked = subprocess.run(
            ["git", "ls-files", "--error-unmatch", "--", output_path],
            cwd=ROOT,
            text=True,
            capture_output=True,
        )
        if tracked.returncode != 0:
            raise ValueError(
                f"generated output is not tracked in the checked-out commit: {output_path}"
            )
        target = ROOT / output_path
        if target.exists():
            target.unlink()
        else:
            raise ValueError(f"expected tracked generated output is missing: {output_path}")
    print("Prepared tracked marketplace outputs for a clean regeneration.")


def validate(paths: dict[str, str], expected_names: list[str]) -> None:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    jsonschema.Draft202012Validator.check_schema(schema)
    validator = jsonschema.Draft202012Validator(schema, format_checker=FormatChecker())

    for output_format, output_path in paths.items():
        target = ROOT / output_path
        if not target.is_file():
            raise ValueError(f"APM did not recreate configured output: {output_path}")
        document = json.loads(target.read_text(encoding="utf-8"))
        errors = sorted(validator.iter_errors(document), key=lambda error: list(error.path))
        if errors:
            details = "; ".join(
                f"{'/'.join(map(str, error.absolute_path)) or '<root>'}: {error.message}"
                for error in errors[:5]
            )
            raise ValueError(f"{output_path} does not match marketplace.schema.json: {details}")

        actual_names = [plugin["name"] for plugin in document["plugins"]]
        if actual_names != expected_names:
            raise ValueError(
                f"{output_path} package list {actual_names!r} does not match "
                f"marketplace.packages {expected_names!r}"
            )
        print(f"Valid {output_format} marketplace: {output_path} ({len(actual_names)} packages)")

    diff = subprocess.run(
        ["git", "diff", "--exit-code", "--", *paths.values()],
        cwd=ROOT,
    )
    if diff.returncode != 0:
        raise ValueError(
            "Generated marketplace artifacts differ from the committed files. "
            "Run apm pack and commit the resulting artifacts."
        )
    print("Generated marketplace artifacts are synchronized with apm.yml.")


def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare", action="store_true")
    mode.add_argument("--validate", action="store_true")
    args = parser.parse_args()

    try:
        _, paths, expected_names = load_config()
        if args.prepare:
            prepare(paths)
        else:
            validate(paths, expected_names)
    except (OSError, ValueError, json.JSONDecodeError, jsonschema.SchemaError) as error:
        print(f"Marketplace validation failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
