import sys
import zipfile
from pathlib import Path

from plugin_tools.constants import OPENAI_PACKAGE_DIRS, OPENAI_PACKAGE_FILES, OPENAI_PACKAGE_OUTPUT, REPO_ROOT


def package_members(root: Path) -> list[str]:
    members = [name for name in OPENAI_PACKAGE_FILES if (root / name).is_file()]
    for directory in OPENAI_PACKAGE_DIRS:
        members += [
            path.relative_to(root).as_posix()
            for path in sorted((root / directory).rglob("*"))
            if path.is_file() and not _is_hidden_or_cache(path.relative_to(root))
        ]
    return members


def build_openai_package(root: Path, output: Path) -> Path:
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in package_members(root):
            archive.write(root / name, name)
    return output


def _is_hidden_or_cache(relative: Path) -> bool:
    return any(part.startswith(".") or part == "__pycache__" for part in relative.parts)


if __name__ == "__main__":
    print(build_openai_package(REPO_ROOT, Path(sys.argv[1]) if len(sys.argv) > 1 else OPENAI_PACKAGE_OUTPUT))
