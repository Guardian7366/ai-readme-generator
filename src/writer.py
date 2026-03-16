from __future__ import annotations

from pathlib import Path

from src.config import DEFAULT_OUTPUT_FILENAME


def resolve_output_path(project_root: str, custom_output: str | None = None) -> str:
    root = Path(project_root).resolve()

    if custom_output:
        return str(Path(custom_output).resolve())

    return str((root / DEFAULT_OUTPUT_FILENAME).resolve())


def write_readme(markdown: str, output_path: str, overwrite: bool = False) -> None:
    target = Path(output_path).resolve()

    if target.exists() and not overwrite:
        raise FileExistsError(
            f"Output file already exists and overwrite is disabled: {target}"
        )

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(markdown, encoding="utf-8")