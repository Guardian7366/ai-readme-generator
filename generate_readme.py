from __future__ import annotations

import argparse
from pathlib import Path

from src.analyzer import analyze_project
from src.extractor import extract_project_metadata
from src.scanner import scan_project
from src.templates import build_fallback_readme
from src.validators import validate_generated_readme
from src.writer import resolve_output_path, write_readme


def parse_cli_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a professional README file from a local Python project in offline mode."
    )
    parser.add_argument(
        "project_path",
        help="Path to the local project folder to analyze.",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Optional custom output path for the generated README.",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite the output file if it already exists.",
    )
    return parser.parse_args()


def validate_project_path(project_path: str) -> Path:
    path = Path(project_path).resolve()

    if not path.exists():
        raise ValueError(f"Project path does not exist: {path}")

    if not path.is_dir():
        raise ValueError(f"Provided path is not a directory: {path}")

    return path


def print_summary(
    project_path: Path,
    output_path: str,
    analysis,
    validation,
    scan_result,
    extraction_result,
) -> None:
    print("AI README Generator")
    print("===================")
    print("Mode: Offline")
    print(f"Analyzed project: {project_path}")
    print(f"Detected project name: {analysis.project_name}")
    print(f"Detected project type: {analysis.project_type}")
    print(f"Relevant files scanned: {len(scan_result.files)}")
    print(f"Dependencies detected: {len(extraction_result.dependencies)}")
    print(f"Entrypoints detected: {len(extraction_result.entrypoints)}")
    print(f"Validation passed: {validation.is_valid}")
    print(f"README written to: {output_path}")

    if validation.warnings:
        print("\nWarnings:")
        for warning in validation.warnings:
            print(f"- {warning}")


def main() -> None:
    args = parse_cli_arguments()

    try:
        project_path = validate_project_path(args.project_path)

        scan_result = scan_project(str(project_path))
        extraction_result = extract_project_metadata(scan_result)
        analysis = analyze_project(scan_result, extraction_result)

        generated_readme = build_fallback_readme(analysis)
        validation = validate_generated_readme(generated_readme)

        output_path = resolve_output_path(str(project_path), args.output)
        write_readme(generated_readme, output_path, overwrite=args.overwrite)

        print_summary(
            project_path=project_path,
            output_path=output_path,
            analysis=analysis,
            validation=validation,
            scan_result=scan_result,
            extraction_result=extraction_result,
        )

    except Exception as exc:
        print("AI README Generator")
        print("===================")
        print(f"Execution failed: {exc}")


if __name__ == "__main__":
    main()