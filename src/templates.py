from __future__ import annotations

from src.models import ProjectAnalysis
from src.utils import format_bullet_list, format_code_block


def build_fallback_readme(analysis: ProjectAnalysis) -> str:
    markdown = f"""# {analysis.project_name}

## Overview
{analysis.description_hint}

## Features
{format_bullet_list(
    analysis.features_hint,
    default="Core project functionality was inferred from the repository structure.",
)}

## Installation
{format_code_block(
    analysis.install_commands,
    default="pip install -r requirements.txt",
)}

## Usage
{format_code_block(
    analysis.usage_commands,
    default="python <entrypoint>.py",
)}

## Project Structure
{format_bullet_list(
    analysis.structure_summary,
    default="The project structure was analyzed automatically.",
)}

## Technologies Used
{format_bullet_list(
    analysis.technologies,
    default="Python",
)}

## Notes
{format_bullet_list(
    analysis.limitations,
    default="This README was generated automatically and may require minor manual refinement.",
)}
"""
    return markdown.strip()