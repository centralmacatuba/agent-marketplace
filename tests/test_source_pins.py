import unittest

from scripts.check_source_pins import SHA_RE, SOURCE_BRANCHES


class SourcePinConfigurationTests(unittest.TestCase):
    def test_every_current_package_has_a_tracked_development_branch(self):
        self.assertEqual(
            {
                "centralmacatuba-mcp": "feat/mcp-server",
                "centralmacatuba-api-lsp": "feat/openapi-lsp-foundation",
            },
            SOURCE_BRANCHES,
        )

    def test_only_full_commit_shas_are_accepted(self):
        self.assertTrue(SHA_RE.fullmatch("a" * 40))
        self.assertFalse(SHA_RE.fullmatch("a" * 39))
        self.assertFalse(SHA_RE.fullmatch("g" * 40))
        self.assertFalse(SHA_RE.fullmatch("a" * 41))


if __name__ == "__main__":
    unittest.main()
