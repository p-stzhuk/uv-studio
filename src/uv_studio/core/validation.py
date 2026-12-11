from uv_studio.models.project import ProjectConfig


def validate_project_name(name: str) -> None:
    if not name.strip():
        raise ValueError("Project name must not be empty.")


def validate_python_version(version: str) -> None:
    version_parts = version.split(".")
    if len(version_parts) != 2:
        raise ValueError("Python version must use the major.minor format.")
    for part in version_parts:
        if not part.isdecimal() or not part.isascii():
            raise ValueError("Python version must use the major.minor format.")


def validate_project_config(config: ProjectConfig) -> None:
    validate_project_name(config.name)
    validate_python_version(config.python_version)
