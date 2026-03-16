from __future__ import annotations

from src.models import ProjectAnalysis


def build_readme_prompt(analysis: ProjectAnalysis) -> str:
    required_sections = build_section_requirements()
    safety_rules = build_safety_rules()

    prompt = f"""
You are an expert technical writer specialized in GitHub documentation.

Your task is to generate a professional README in English for a Python project.

Use only the information provided below.
Do not invent features, integrations, commands, files, or capabilities that are not supported by the project analysis.

PROJECT INFORMATION

Project Name:
{analysis.project_name}

Project Type:
{analysis.project_type}

Description Hint:
{analysis.description_hint}

Feature Hints:
{format_list_for_prompt(analysis.features_hint, default="No explicit feature hints were detected.")}

Technologies:
{format_list_for_prompt(analysis.technologies, default="Python")}

Installation Commands:
{format_list_for_prompt(analysis.install_commands, default="pip install -r requirements.txt")}

Usage Commands:
{format_list_for_prompt(analysis.usage_commands, default="python <entrypoint>.py")}

Project Structure Summary:
{format_list_for_prompt(analysis.structure_summary, default="The project structure was analyzed automatically.")}

Known Limitations:
{format_list_for_prompt(analysis.limitations, default="This README is based on automatic repository analysis.")}

README REQUIREMENTS
{required_sections}

SAFETY RULES
{safety_rules}

OUTPUT RULES
- Return only valid Markdown.
- Do not include explanations outside the README.
- Do not wrap the full answer in triple backticks.
- Keep the tone professional, clear, and concise.
- If information is uncertain, use conservative wording.

Now generate the README.
"""
    return prompt.strip()


def build_section_requirements() -> str:
    return """
- Title
- Overview
- Features
- Installation
- Usage
- Project Structure
- Technologies Used
- Notes
""".strip()


def build_safety_rules() -> str:
    return """
- Do not invent unsupported functionality.
- Do not mention frameworks or tools that were not detected.
- Do not claim production readiness unless it is clearly supported.
- Do not create fake setup steps.
- Do not assume a web interface, API, or CLI unless the analysis supports it.
- Keep statements factual and repository-grounded.
""".strip()


def format_list_for_prompt(items: list[str], default: str) -> str:
    cleaned_items = [item.strip() for item in items if item.strip()]
    if not cleaned_items:
        cleaned_items = [default]

    return "\n".join(f"- {item}" for item in cleaned_items)