from __future__ import annotations

from pathlib import Path

from src.models import ExtractionResult, ProjectAnalysis, ProjectScanResult
from src.utils import deduplicate_preserve_order, to_title_from_path_name


def analyze_project(
    scan_result: ProjectScanResult,
    extraction_result: ExtractionResult,
) -> ProjectAnalysis:
    project_name = infer_best_project_name(scan_result)
    project_type = infer_project_type(
        dependencies=extraction_result.dependencies,
        frameworks=extraction_result.detected_frameworks,
        entrypoints=extraction_result.entrypoints,
    )
    description_hint = infer_description_hint(
        project_name=project_name,
        project_type=project_type,
        extraction_result=extraction_result,
    )
    features_hint = infer_features_hint(
        extraction_result=extraction_result,
        project_type=project_type,
    )
    technologies = infer_technologies(
        dependencies=extraction_result.dependencies,
        frameworks=extraction_result.detected_frameworks,
    )
    install_commands = infer_install_commands(scan_result, extraction_result)
    usage_commands = infer_usage_commands(extraction_result)
    structure_summary = summarize_structure(scan_result)
    limitations = infer_limitations(scan_result, extraction_result)

    return ProjectAnalysis(
        project_name=project_name,
        project_type=project_type,
        description_hint=description_hint,
        features_hint=features_hint,
        technologies=technologies,
        install_commands=install_commands,
        usage_commands=usage_commands,
        structure_summary=structure_summary,
        limitations=limitations,
    )


def infer_best_project_name(scan_result: ProjectScanResult) -> str:
    return to_title_from_path_name(scan_result.project_name)


def infer_project_type(
    dependencies: list[str],
    frameworks: list[str],
    entrypoints: list[str],
) -> str:
    framework_set = {framework.lower() for framework in frameworks}
    dependency_set = {dependency.lower() for dependency in dependencies}

    if "fastapi" in framework_set or "fastapi" in dependency_set:
        return "Python web API"
    if "flask" in framework_set or "flask" in dependency_set:
        return "Python web application"
    if "streamlit" in framework_set or "streamlit" in dependency_set:
        return "Python interactive web app"
    if "pygame" in framework_set or "pygame" in dependency_set:
        return "Python desktop visualization app"
    if "django" in framework_set or "django" in dependency_set:
        return "Python web platform"
    if "typer" in framework_set or "click" in framework_set:
        return "Python CLI application"
    if entrypoints:
        return "Python application"

    return "Python project"


def infer_description_hint(
    project_name: str,
    project_type: str,
    extraction_result: ExtractionResult,
) -> str:
    if project_type == "Python web API":
        return f"{project_name} is a Python-based web API project."
    if project_type == "Python web application":
        return f"{project_name} is a Python web application project."
    if project_type == "Python interactive web app":
        return f"{project_name} is a Python interactive application."
    if project_type == "Python desktop visualization app":
        return f"{project_name} is a Python desktop or visualization-oriented application."
    if project_type == "Python CLI application":
        return f"{project_name} is a Python command-line application."
    if extraction_result.dependencies:
        return (
            f"{project_name} is a Python project with a structured dependency setup "
            f"and repository-based execution workflow."
        )

    return f"{project_name} is a Python project analyzed from its local repository structure."


def infer_features_hint(
    extraction_result: ExtractionResult,
    project_type: str,
) -> list[str]:
    features: list[str] = []

    if extraction_result.config_files:
        features.append("Dependency or configuration file detection")
    if extraction_result.dependencies:
        features.append("Python dependency-based project setup")
    if extraction_result.entrypoints:
        features.append("Entrypoint-driven project execution")
    if extraction_result.readable_snippets:
        features.append("Lightweight source snippet inspection")

    if project_type == "Python CLI application":
        features.append("Command-line oriented workflow")
    elif project_type == "Python web API":
        features.append("API-oriented backend structure")
    elif project_type == "Python interactive web app":
        features.append("Interactive application flow")

    return deduplicate_preserve_order(features)


def infer_technologies(
    dependencies: list[str],
    frameworks: list[str],
) -> list[str]:
    technologies: list[str] = ["Python"]
    technologies.extend(frameworks)

    highlighted_dependencies = {
        "numpy",
        "pandas",
        "matplotlib",
        "scikit-learn",
        "openai",
        "python-dotenv",
        "requests",
        "beautifulsoup4",
    }

    for dependency in dependencies:
        if dependency.lower() in highlighted_dependencies:
            technologies.append(dependency)

    return deduplicate_preserve_order(technologies)


def infer_install_commands(
    scan_result: ProjectScanResult,
    extraction_result: ExtractionResult,
) -> list[str]:
    project_files = {Path(file.path).name for file in scan_result.files}

    if "requirements.txt" in project_files:
        return ["pip install -r requirements.txt"]
    if "pyproject.toml" in project_files:
        return ["pip install ."]
    if extraction_result.dependencies:
        return ["pip install <dependencies>"]

    return ["pip install -r requirements.txt"]


def infer_usage_commands(extraction_result: ExtractionResult) -> list[str]:
    if extraction_result.entrypoints:
        best_entrypoint = Path(extraction_result.entrypoints[0]).name
        return [f"python {best_entrypoint}"]

    return ["python <entrypoint>.py"]


def summarize_structure(scan_result: ProjectScanResult) -> list[str]:
    summary: list[str] = []

    summary.append("The repository was analyzed from its local folder structure.")

    if scan_result.important_files:
        summary.append("Key project files were detected for configuration or execution.")

    if scan_result.files:
        summary.append(f"The scan identified {len(scan_result.files)} relevant files.")

    return summary


def infer_limitations(
    scan_result: ProjectScanResult,
    extraction_result: ExtractionResult,
) -> list[str]:
    limitations: list[str] = []

    if not extraction_result.entrypoints:
        limitations.append("No clear Python entrypoint file was detected automatically.")

    if not extraction_result.readable_snippets:
        limitations.append("No prioritized source snippets were captured during extraction.")

    if not extraction_result.dependencies:
        limitations.append("No dependency definitions were detected from supported files.")

    if not scan_result.important_files:
        limitations.append("No predefined important project files were found during scanning.")

    if not limitations:
        limitations.append("This analysis is based on repository heuristics and may require manual refinement.")

    return limitations