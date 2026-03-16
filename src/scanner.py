from __future__ import annotations

from pathlib import Path

from src.config import IGNORED_DIRS, IGNORED_FILES, IMPORTANT_FILES, MAX_FILES_TO_ANALYZE, MAX_TREE_LINES
from src.models import ProjectScanResult, ScannedFile


def scan_project(project_path: str) -> ProjectScanResult:
    root = Path(project_path).resolve()

    if not root.exists():
        raise ValueError(f"Project path does not exist: {root}")

    if not root.is_dir():
        raise ValueError(f"Provided path is not a directory: {root}")

    scanned_files: list[ScannedFile] = []
    important_files: list[str] = []

    for file_path in iter_project_files(root):
        scanned_file = build_scanned_file(file_path, root)
        scanned_files.append(scanned_file)

        if scanned_file.is_important:
            important_files.append(scanned_file.path)

        if len(scanned_files) >= MAX_FILES_TO_ANALYZE:
            break

    directory_tree = build_directory_tree(root)
    project_name = infer_project_name_from_path(root)

    return ProjectScanResult(
        root_path=str(root),
        project_name=project_name,
        files=scanned_files,
        directory_tree=directory_tree,
        important_files=important_files,
    )


def iter_project_files(root: Path):
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if is_ignored_path(path, root):
            continue
        if path.name in IGNORED_FILES:
            continue
        yield path


def is_ignored_path(path: Path, root: Path) -> bool:
    try:
        relative_parts = path.relative_to(root).parts
    except ValueError:
        return True

    for part in relative_parts:
        if part in IGNORED_DIRS:
            return True

    return False


def is_important_file(filename: str) -> bool:
    return filename in IMPORTANT_FILES


def build_scanned_file(file_path: Path, root: Path) -> ScannedFile:
    relative_path = str(file_path.relative_to(root))
    return ScannedFile(
        path=relative_path,
        name=file_path.name,
        extension=file_path.suffix.lower(),
        is_important=is_important_file(file_path.name),
    )


def build_directory_tree(root: Path) -> str:
    lines: list[str] = [f"{root.name}/"]
    line_count = 1

    for path in sorted(root.rglob("*")):
        if is_ignored_path(path, root):
            continue
        if path.name in IGNORED_FILES:
            continue

        try:
            relative = path.relative_to(root)
        except ValueError:
            continue

        depth = len(relative.parts)
        indent = "    " * (depth - 1)
        suffix = "/" if path.is_dir() else ""
        lines.append(f"{indent}- {path.name}{suffix}")
        line_count += 1

        if line_count >= MAX_TREE_LINES:
            lines.append("    ...")
            break

    return "\n".join(lines)


def infer_project_name_from_path(root: Path) -> str:
    return root.name