import copy
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "marketplace.schema.json").read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


class MarketplaceSchemaTests(unittest.TestCase):
    def assert_valid(self, document):
        errors = list(VALIDATOR.iter_errors(document))
        self.assertEqual([], errors, "; ".join(error.message for error in errors))

    def assert_invalid(self, document):
        self.assertTrue(list(VALIDATOR.iter_errors(document)))

    def test_claude_accepts_local_source(self):
        self.assert_valid({
            "name": "example-marketplace",
            "owner": {"name": "Example"},
            "plugins": [{"name": "local-plugin", "source": "./plugins/local-plugin"}],
        })

    def test_claude_accepts_git_subdirectory_source(self):
        self.assert_valid({
            "name": "example-marketplace",
            "owner": {"name": "Example"},
            "plugins": [{
                "name": "remote-plugin",
                "source": {
                    "source": "git-subdir",
                    "url": "https://github.com/example/monorepo",
                    "path": "packages/plugin",
                    "ref": "v1.2.3",
                },
            }],
        })

    def test_codex_accepts_local_and_git_subdirectory_sources(self):
        base = {
            "name": "example-marketplace",
            "interface": {"displayName": "Example Marketplace"},
            "plugins": [],
        }
        local = copy.deepcopy(base)
        local["plugins"] = [{
            "name": "local-plugin",
            "source": {"source": "local", "path": "./plugins/local-plugin"},
            "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
            "category": "developer-tools",
        }]
        self.assert_valid(local)

        subdir = copy.deepcopy(base)
        subdir["plugins"] = [{
            "name": "remote-plugin",
            "source": {
                "source": "git-subdir",
                "url": "https://github.com/example/monorepo",
                "path": "packages/plugin",
                "sha": "a" * 40,
            },
            "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
            "category": "developer-tools",
        }]
        self.assert_valid(subdir)

    def test_copilot_accepts_local_source_and_optional_description(self):
        self.assert_valid({
            "name": "example-marketplace",
            "owner": {"name": "Example"},
            "plugins": [{"name": "local-plugin", "source": "./plugins/local-plugin"}],
        })

    def test_copilot_accepts_github_and_url_sources(self):
        for source in (
            {"source": "github", "repo": "example/plugin", "sha": "b" * 40},
            {"source": "url", "url": "https://git.example.com/example/plugin.git", "ref": "v1.0.0"},
        ):
            with self.subTest(source=source):
                self.assert_valid({
                    "name": "example-marketplace",
                    "owner": {"name": "Example"},
                    "plugins": [{"name": "remote-plugin", "source": source}],
                })

    def test_codex_requires_complete_policy(self):
        document = {
            "name": "example-marketplace",
            "interface": {"displayName": "Example Marketplace"},
            "plugins": [{
                "name": "plugin",
                "source": {"source": "local", "path": "./plugin"},
                "policy": {"installation": "AVAILABLE"},
                "category": "developer-tools",
            }],
        }
        self.assert_invalid(document)

    def test_unknown_generated_plugin_fields_are_rejected(self):
        document = {
            "name": "example-marketplace",
            "owner": {"name": "Example"},
            "plugins": [{
                "name": "plugin",
                "source": "./plugin",
                "unexpected": True,
            }],
        }
        self.assert_invalid(document)


if __name__ == "__main__":
    unittest.main()
