from pathlib import Path

from pydantic import BaseModel

from plugin_tools.constants import SKILL_FILE_NAME

FRONTMATTER_DELIMITER = "---"


class SkillFormatError(ValueError):
    pass


class Skill(BaseModel):
    name: str
    description: str
    body: str
    path: Path | None = None


def parse_skill_text(text: str) -> Skill:
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != FRONTMATTER_DELIMITER:
        raise SkillFormatError("SKILL.md must start with --- frontmatter")
    try:
        end = next(index for index, line in enumerate(lines[1:], 1) if line.strip() == FRONTMATTER_DELIMITER)
    except StopIteration as error:
        raise SkillFormatError("SKILL.md frontmatter is not closed") from error
    fields = _frontmatter_fields(lines[1:end])
    if not fields.get("name") or not fields.get("description"):
        raise SkillFormatError("SKILL.md frontmatter needs name and description")
    return Skill(name=fields["name"], description=fields["description"], body="".join(lines[end + 1 :]))


def load_skill(path: Path) -> Skill:
    try:
        skill = parse_skill_text(path.read_text())
    except SkillFormatError as error:
        raise SkillFormatError(f"{path}: {error}") from error
    return skill.model_copy(update={"path": path})


def load_skills(skills_dir: Path) -> list[Skill]:
    return [load_skill(path) for path in sorted(skills_dir.glob(f"*/{SKILL_FILE_NAME}"))]


def _frontmatter_fields(lines: list[str]) -> dict[str, str]:
    fields = {}
    for line in lines:
        key, separator, value = line.partition(":")
        if separator:
            fields[key.strip()] = value.strip()
    return fields
