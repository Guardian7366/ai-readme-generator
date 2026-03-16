from dataclasses import dataclass, field
from typing import Dict, List


@dataclass(slots=True)
class ScannedFile:
    path: str
    name: str
    extension: str
    is_important: bool = False


@dataclass(slots=True)
class ProjectScanResult:
    root_path: str
    project_name: str
    files: List[ScannedFile] = field(default_factory=list)
    directory_tree: str = ""
    important_files: List[str] = field(default_factory=list)


@dataclass(slots=True)
class ExtractionResult:
    dependencies: List[str] = field(default_factory=list)
    detected_frameworks: List[str] = field(default_factory=list)
    entrypoints: List[str] = field(default_factory=list)
    config_files: List[str] = field(default_factory=list)
    readable_snippets: Dict[str, str] = field(default_factory=dict)


@dataclass(slots=True)
class ProjectAnalysis:
    project_name: str
    project_type: str
    description_hint: str
    features_hint: List[str] = field(default_factory=list)
    technologies: List[str] = field(default_factory=list)
    install_commands: List[str] = field(default_factory=list)
    usage_commands: List[str] = field(default_factory=list)
    structure_summary: List[str] = field(default_factory=list)
    limitations: List[str] = field(default_factory=list)


@dataclass(slots=True)
class ReadmeValidationResult:
    is_valid: bool
    missing_sections: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)