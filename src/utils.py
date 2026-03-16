from __future__ import annotations

import re
from pathlib import Path


def safe_read_text(file_path: str | Path, encoding: str = "utf-8") -> str:
    path = Path(file_path)

    try:
        return path.read_text(encoding=encoding)
    except UnicodeDecodeError:
        try:
            return path.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            return ""
    except Exception:
        return ""


def truncate_text(text: str, max_chars: int) -> str:
    if max_chars <= 0:
        return ""

    text = text.strip()
    if len(text) <= max_chars:
        return text

    return text[:max_chars].rstrip()


def normalize_package_name(name: str) -> str:
    value = name.strip().lower()

    if not value:
        return ""

    split_tokens = ["==", ">=", "<=", "~=", ">", "<", "[", ";"]
    for token in split_tokens:
        if token in value:
            value = value.split(token, 1)[0].strip()

    return value


def clean_markdown_output(text: str) -> str:
    cleaned = text.strip()

    if cleaned.startswith("```") and cleaned.endswith("```"):
        lines = cleaned.splitlines()
        if len(lines) >= 3:
            cleaned = "\n".join(lines[1:-1]).strip()

    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned


def deduplicate_preserve_order(items: list[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []

    for item in items:
        normalized = item.strip()
        if not normalized:
            continue
        if normalized in seen:
            continue
        seen.add(normalized)
        result.append(normalized)

    return result


def format_bullet_list(items: list[str], default: str) -> str:
    filtered = [item.strip() for item in items if item.strip()]
    if not filtered:
        return f"- {default}"

    return "\n".join(f"- {item}" for item in filtered)


def format_code_block(commands: list[str], default: str) -> str:
    filtered = [cmd.strip() for cmd in commands if cmd.strip()]
    if not filtered:
        filtered = [default]

    body = "\n".join(filtered)
    return f"```bash\n{body}\n```"


def to_title_from_path_name(name: str) -> str:
    clean = name.strip().replace("_", " ").replace("-", " ")
    clean = re.sub(r"\s+", " ", clean).strip()
    return clean.title() if clean else "Untitled Project"