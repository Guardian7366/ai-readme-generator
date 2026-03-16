from __future__ import annotations

from pathlib import Path

from src.config import ENTRYPOINT_CANDIDATES, MAX_TEXT_CHARS_PER_FILE
from src.models import ExtractionResult, ProjectScanResult, ScannedFile
from src.utils import deduplicate_preserve_order, normalize_package_name, safe_read_text, truncate_text


def extract_project_metadata(scan_result: ProjectScanResult) -> ExtractionResult:
    root = Path(scan_result.root_path)

    dependencies: list[str] = []
    detected_frameworks: list[str] = []
    entrypoints: list[str] = []
    config_files: list[str] = []
    readable_snippets: dict[str, str] = {}

    for scanned_file in scan_result.files:
        full_path = root / scanned_file.path

        if scanned_file.name == "requirements.txt":
            dependencies.extend(extract_dependencies_from_requirements(full_path))
            config_files.append(scanned_file.path)

        elif scanned_file.name == "pyproject.toml":
            dependencies.extend(extract_dependencies_from_pyproject(full_path))
            config_files.append(scanned_file.path)

        elif scanned_file.name == "setup.py":
            config_files.append(scanned_file.path)
            snippet = read_small_snippet(full_path, MAX_TEXT_CHARS_PER_FILE)
            if snippet:
                readable_snippets[scanned_file.path] = snippet

    entrypoints = detect_entrypoints(scan_result.files)
    detected_frameworks = detect_frameworks(dependencies, [f.name for f in scan_result.files])

    for scanned_file in scan_result.files:
        if scanned_file.name in ENTRYPOINT_CANDIDATES:
            full_path = root / scanned_file.path
            snippet = read_small_snippet(full_path, MAX_TEXT_CHARS_PER_FILE)
            if snippet:
                readable_snippets[scanned_file.path] = snippet

    return ExtractionResult(
        dependencies=deduplicate_preserve_order(dependencies),
        detected_frameworks=deduplicate_preserve_order(detected_frameworks),
        entrypoints=entrypoints,
        config_files=deduplicate_preserve_order(config_files),
        readable_snippets=readable_snippets,
    )


def extract_dependencies_from_requirements(file_path: str | Path) -> list[str]:
    text = safe_read_text(file_path)
    dependencies: list[str] = []

    for raw_line in text.splitlines():
        line = raw_line.strip()

        if not line:
            continue
        if line.startswith("#"):
            continue
        if line.startswith("-r "):
            continue
        if line.startswith("--"):
            continue

        package_name = normalize_package_name(line)
        if package_name:
            dependencies.append(package_name)

    return dependencies


def extract_dependencies_from_pyproject(file_path: str | Path) -> list[str]:
    text = safe_read_text(file_path)
    dependencies: list[str] = []

    for raw_line in text.splitlines():
        line = raw_line.strip()

        if not line:
            continue
        if line.startswith("#"):
            continue

        if '"' in line and any(op in line for op in [">=", "==", "~=", "<=", ">", "<"]):
            extracted = extract_package_name_from_quoted_line(line)
            if extracted:
                dependencies.append(extracted)

    return dependencies


def extract_package_name_from_quoted_line(line: str) -> str:
    parts = line.split('"')
    if len(parts) < 2:
        return ""

    candidate = parts[1].strip()
    return normalize_package_name(candidate)


def detect_entrypoints(files: list[ScannedFile]) -> list[str]:
    prioritized_paths: list[str] = []

    for candidate_name in ENTRYPOINT_CANDIDATES:
        for scanned_file in files:
            if scanned_file.name == candidate_name:
                prioritized_paths.append(scanned_file.path)

    return deduplicate_preserve_order(prioritized_paths)


def detect_frameworks(dependencies: list[str], file_names: list[str]) -> list[str]:
    dep_set = {dep.lower() for dep in dependencies}
    file_set = {name.lower() for name in file_names}

    frameworks: list[str] = []

    if "fastapi" in dep_set:
        frameworks.append("FastAPI")
    if "flask" in dep_set:
        frameworks.append("Flask")
    if "streamlit" in dep_set:
        frameworks.append("Streamlit")
    if "pygame" in dep_set:
        frameworks.append("Pygame")
    if "gradio" in dep_set:
        frameworks.append("Gradio")
    if "django" in dep_set:
        frameworks.append("Django")
    if "typer" in dep_set:
        frameworks.append("Typer")
    if "click" in dep_set:
        frameworks.append("Click")

    if "requirements.txt" in file_set and not frameworks:
        frameworks.append("Python")

    return frameworks


def read_small_snippet(file_path: str | Path, max_chars: int) -> str:
    text = safe_read_text(file_path)
    return truncate_text(text, max_chars)