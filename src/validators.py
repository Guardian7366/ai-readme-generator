from __future__ import annotations

from src.config import MIN_README_LENGTH
from src.models import ReadmeValidationResult


def validate_generated_readme(markdown: str) -> ReadmeValidationResult:
    content = markdown.strip()

    if not content:
        return ReadmeValidationResult(
            is_valid=False,
            missing_sections=["Overview", "Installation", "Usage", "Technologies Used"],
            warnings=["Generated README is empty."],
        )

    warnings: list[str] = []

    if is_too_short(content):
        warnings.append("README appears shorter than expected.")

    missing_sections = has_required_sections(
        content,
        required_sections=[
            "Overview",
            "Installation",
            "Usage",
            "Technologies Used",
        ],
    )

    warnings.extend(find_placeholder_warnings(content))

    is_valid = len(missing_sections) == 0 and not content.isspace()

    return ReadmeValidationResult(
        is_valid=is_valid,
        missing_sections=missing_sections,
        warnings=warnings,
    )


def is_too_short(markdown: str) -> bool:
    compact = "".join(markdown.split())
    return len(compact) < MIN_README_LENGTH


def has_required_sections(markdown: str, required_sections: list[str]) -> list[str]:
    lowered = markdown.lower()
    missing: list[str] = []

    for section in required_sections:
        if section.lower() not in lowered:
            missing.append(section)

    return missing


def find_placeholder_warnings(markdown: str) -> list[str]:
    lowered = markdown.lower()
    warnings: list[str] = []

    placeholders = [
        "tbd",
        "lorem ipsum",
        "coming soon",
        "your project name",
        "<entrypoint>",
        "<dependencies>",
    ]

    for token in placeholders:
        if token in lowered:
            warnings.append(f"Placeholder detected: {token}")

    return warnings