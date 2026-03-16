from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

DEFAULT_OUTPUT_FILENAME = "README.generated.md"

IGNORED_DIRS = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    "dist",
    "build",
    ".mypy_cache",
    ".pytest_cache",
    ".idea",
    ".vscode",
}

IGNORED_FILES = {
    ".DS_Store",
    "Thumbs.db",
}

IMPORTANT_FILES = {
    "requirements.txt",
    "pyproject.toml",
    "setup.py",
    "main.py",
    "app.py",
    "run.py",
    "cli.py",
    "generate_readme.py",
}

ENTRYPOINT_CANDIDATES = [
    "main.py",
    "app.py",
    "run.py",
    "cli.py",
    "generate_readme.py",
]

SUPPORTED_TEXT_EXTENSIONS = {
    ".py",
    ".txt",
    ".md",
    ".toml",
    ".json",
    ".yaml",
    ".yml",
    ".ini",
    ".cfg",
}

MAX_FILES_TO_ANALYZE = 200
MAX_TREE_LINES = 120
MAX_TEXT_CHARS_PER_FILE = 2000
MIN_README_LENGTH = 200

LLM_MODEL_NAME = "gpt-5-mini"

ENV_API_KEY_NAME = "OPENAI_API_KEY"