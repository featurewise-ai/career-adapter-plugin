import json
import re
import unittest
from urllib.parse import urlparse

from plugin_tools.constants import (
    CLAUDE_MANIFEST_PATH,
    CLAUDE_MCP_CONFIG_PATH,
    CLAUDE_MCP_URL,
    OPENAI_LIMITS,
    OPENAI_MANIFEST_PATH,
    OPENAI_MCP_CONFIG_PATH,
    OPENAI_MCP_URL,
    PRIVACY_POLICY_URL,
    README_MIN_WORDS,
    REPO_ROOT,
)


def read_json(path):
    return json.loads(path.read_text())


class ClaudeManifestTests(unittest.TestCase):
    def test_manifest_has_identity_fields(self):
        manifest = read_json(CLAUDE_MANIFEST_PATH)

        self.assertRegex(manifest["name"], r"^[a-z0-9]+(-[a-z0-9]+)*$")
        self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")
        for field in ("displayName", "description", "license"):
            self.assertTrue(manifest[field])
        self.assertTrue(manifest["author"]["name"])
        self.assertEqual(manifest["privacyPolicyUrl"], PRIVACY_POLICY_URL)

    def test_mcp_config_points_at_the_approved_claude_connector(self):
        servers = read_json(CLAUDE_MCP_CONFIG_PATH)["mcpServers"]

        self.assertEqual(len(servers), 1)
        server = next(iter(servers.values()))
        self.assertEqual(server, {"type": "http", "url": CLAUDE_MCP_URL})


class OpenAiManifestTests(unittest.TestCase):
    def setUp(self):
        self.manifest = read_json(OPENAI_MANIFEST_PATH)
        self.interface = self.manifest["extensions"]["com.openai"]["interface"]

    def test_identity_matches_the_claude_manifest(self):
        claude = read_json(CLAUDE_MANIFEST_PATH)

        for field in ("name", "version", "description", "license"):
            self.assertEqual(self.manifest[field], claude[field])
        self.assertTrue(self.manifest["$schema"].startswith("https://agent-plugins.org/schemas/"))

    def test_interface_fields_meet_the_published_limits(self):
        for field in ("displayName", "shortDescription"):
            self.assertLessEqual(len(self.interface[field]), OPENAI_LIMITS[field])
        self.assertLessEqual(len(self.interface["capabilities"]), OPENAI_LIMITS["capabilities"])
        for capability in self.interface["capabilities"]:
            self.assertLessEqual(len(capability), OPENAI_LIMITS["capability_length"])
        self.assertLessEqual(len(self.interface["defaultPrompt"]), OPENAI_LIMITS["default_prompts"])
        for prompt in self.interface["defaultPrompt"]:
            self.assertLessEqual(len(prompt), OPENAI_LIMITS["default_prompt_length"])

    def test_interface_urls_are_https_and_assets_exist(self):
        for field in ("websiteURL", "privacyPolicyURL", "termsOfServiceURL"):
            self.assertEqual(urlparse(self.interface[field]).scheme, "https")
        for field in ("logo", "composerIcon"):
            self.assertTrue((REPO_ROOT / self.interface[field]).is_file(), field)

    def test_no_pricing_claims_in_listing_text(self):
        listing = " ".join([self.manifest["description"], self.interface["shortDescription"],
                            self.interface["longDescription"], *self.interface["capabilities"]]).lower()
        for word in ("price", "pricing", "free", "trial", "discount", "subscription", "upgrade"):
            self.assertIsNone(re.search(rf"\b{word}\b", listing), word)

    def test_mcp_config_uses_streamable_http_with_dynamic_registration(self):
        config = read_json(OPENAI_MCP_CONFIG_PATH)
        servers = config["mcpServers"]

        self.assertEqual(len(servers), 1)
        server = next(iter(servers.values()))
        self.assertEqual(server["type"], "streamable-http")
        self.assertEqual(server["url"], OPENAI_MCP_URL)
        auth = server["extensions"]["com.openai"]["auth"]
        self.assertEqual((auth["type"], auth["client"]["mode"]), ("oauth", "dcr"))
        for field in ("authorizationUrl", "tokenUrl", "registrationUrl"):
            self.assertEqual(urlparse(auth[field]).scheme, "https")
        self.assertNotIn("headers", server)


class ReadmeTests(unittest.TestCase):
    def test_readme_has_enough_prose_and_a_license_exists(self):
        text = re.sub(r"```.*?```", "", (REPO_ROOT / "README.md").read_text(), flags=re.S)

        self.assertGreaterEqual(len(text.split()), README_MIN_WORDS)
        self.assertTrue((REPO_ROOT / "LICENSE").is_file())


if __name__ == "__main__":
    unittest.main()
