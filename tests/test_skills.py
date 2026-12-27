import re
import unittest

from plugin_tools.constants import (
    EXPECTED_SKILLS,
    FORBIDDEN_COMMERCE_WORDS,
    KNOWN_TOOL_FIELDS,
    KNOWN_TOOL_NAMES,
    RESERVED_NAME_WORDS,
    SKILL_BODY_MAX_LINES,
    SKILL_DESCRIPTION_MAX_LENGTH,
    SKILL_NAME_PATTERN,
    SKILLS_DIR,
)
from plugin_tools.skill_files import SkillFormatError, load_skill, load_skills, parse_skill_text


class ParseSkillTextTests(unittest.TestCase):
    def test_reads_name_description_and_body(self):
        skill = parse_skill_text("---\nname: demo\ndescription: Does a thing.\n---\n# Demo\nBody\n")

        self.assertEqual((skill.name, skill.description), ("demo", "Does a thing."))
        self.assertEqual(skill.body, "# Demo\nBody\n")

    def test_rejects_missing_or_unclosed_frontmatter_and_missing_fields(self):
        for text in ("# no frontmatter", "---\nname: a\n", "---\nname: a\n---\nbody", "---\ndescription: b\n---\nbody"):
            with self.subTest(text=text), self.assertRaises(SkillFormatError):
                parse_skill_text(text)


class SkillPackageTests(unittest.TestCase):
    def setUp(self):
        self.skills = load_skills(SKILLS_DIR)

    def test_expected_skills_exist_and_folder_matches_name(self):
        self.assertEqual({skill.name for skill in self.skills}, EXPECTED_SKILLS)
        for skill in self.skills:
            self.assertEqual(skill.path.parent.name, skill.name)

    def test_names_and_descriptions_meet_the_published_limits(self):
        for skill in self.skills:
            with self.subTest(skill=skill.name):
                self.assertRegex(skill.name, SKILL_NAME_PATTERN)
                for word in RESERVED_NAME_WORDS:
                    self.assertNotIn(word, skill.name)
                self.assertTrue(0 < len(skill.description) <= SKILL_DESCRIPTION_MAX_LENGTH)
                self.assertNotRegex(skill.description, r"[<>]")
                self.assertLess(len(skill.body.splitlines()), SKILL_BODY_MAX_LINES)

    def test_skills_only_name_real_career_adapter_tools(self):
        for skill in self.skills:
            named = set(re.findall(r"`([a-z_]+)`", skill.body))
            tools = {name for name in named if "_" in name and not name.isupper()}
            with self.subTest(skill=skill.name):
                self.assertLessEqual(tools, KNOWN_TOOL_NAMES | KNOWN_TOOL_FIELDS)

    def test_skills_have_no_commerce_wording(self):
        for skill in self.skills:
            text = f"{skill.description}\n{skill.body}".lower()
            for word in FORBIDDEN_COMMERCE_WORDS:
                with self.subTest(skill=skill.name, word=word):
                    self.assertIsNone(re.search(rf"\b{word}\b", text))

    def test_load_skill_reports_the_file_on_format_errors(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory

        with TemporaryDirectory() as directory:
            path = Path(directory, "broken", "SKILL.md")
            path.parent.mkdir()
            path.write_text("no frontmatter")
            with self.assertRaisesRegex(SkillFormatError, "broken"):
                load_skill(path)


if __name__ == "__main__":
    unittest.main()
