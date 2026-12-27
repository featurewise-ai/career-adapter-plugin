import unittest
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory

from plugin_tools.build_openai_package import build_openai_package, package_members
from plugin_tools.constants import REPO_ROOT


class OpenAiPackageTests(unittest.TestCase):
    def test_members_include_only_what_the_openai_package_needs(self):
        members = package_members(REPO_ROOT)

        self.assertIn("plugin.json", members)
        self.assertIn("mcp.json", members)
        self.assertTrue(any(name.startswith("skills/") and name.endswith("/SKILL.md") for name in members))
        self.assertTrue(any(name.startswith("assets/") for name in members))
        for name in members:
            self.assertFalse(name.startswith((".claude-plugin/", "tests/", "plugin_tools/", ".git/")), name)
            self.assertNotIn("__pycache__", name)
            self.assertFalse(name.startswith("."), name)

    def test_zip_puts_plugin_json_at_the_root(self):
        with TemporaryDirectory() as directory:
            output = build_openai_package(REPO_ROOT, Path(directory) / "plugin.zip")
            with zipfile.ZipFile(output) as archive:
                names = archive.namelist()

        self.assertIn("plugin.json", names)
        self.assertEqual(sorted(names), sorted(package_members(REPO_ROOT)))


if __name__ == "__main__":
    unittest.main()
