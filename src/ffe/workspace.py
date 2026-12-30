"""Where a run's human-readable output files are written."""

import re
from pathlib import Path

from metagpt.const import WORKSPACE_ROOT


def slug(name: str) -> str:
    """Turn an LLM-supplied name into a safe file name."""
    return re.sub(r"[^\w-]+", "_", name.strip()).strip("_").lower() or "unnamed"


def project_dir(project_name: str, *parts: str) -> Path:
    path = WORKSPACE_ROOT.joinpath(slug(project_name), *parts)
    path.mkdir(parents=True, exist_ok=True)
    return path


def write(path: Path, text: str, append: bool = False) -> None:
    with path.open("a" if append else "w", encoding="utf-8") as file:
        file.write(text)
