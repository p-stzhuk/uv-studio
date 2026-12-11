from dataclasses import dataclass


@dataclass
class ProjectConfig:
    name: str
    python_version: str
