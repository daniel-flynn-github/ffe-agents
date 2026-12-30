from pathlib import Path


def get_project_root() -> Path:
    """Search upwards from the working directory for the project root."""
    cwd = Path.cwd()
    for path in (cwd, *cwd.parents):
        if (path / ".git").exists() or (path / "pyproject.toml").exists():
            return path
    return cwd


PROJECT_ROOT = get_project_root()
WORKSPACE_ROOT = PROJECT_ROOT / "workspace"
