import pytest

from uv_studio.core.validation import (
    validate_project_config,
    validate_project_name,
    validate_python_version,
)
from uv_studio.models.project import ProjectConfig


def test_rejects_empty_project_name() -> None:
    with pytest.raises(ValueError):
        validate_project_name("")


def test_rejects_whitespace_only_project_name() -> None:
    with pytest.raises(ValueError):
        validate_project_name(" \t ")


def test_accepts_non_empty_project_name() -> None:
    validate_project_name("demo-project")


@pytest.mark.parametrize("version", ["3", "3.", "3.x", "3.١", "3.14.1"])
def test_rejects_invalid_python_version(version: str) -> None:
    with pytest.raises(ValueError):
        validate_python_version(version)


def test_accepts_python_major_minor_version() -> None:
    validate_python_version("3.14")


def test_accepts_valid_project_config() -> None:
    config = ProjectConfig(name="demo-project", python_version="3.14")
    validate_project_config(config)


def test_rejects_project_config_with_empty_name() -> None:
    config = ProjectConfig(name="", python_version="3.14")
    with pytest.raises(ValueError):
        validate_project_config(config)


def test_rejects_project_config_with_invalid_python_version() -> None:
    config = ProjectConfig(name="demo-project", python_version="3.x")
    with pytest.raises(ValueError):
        validate_project_config(config)
