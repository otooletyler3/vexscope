from pathlib import Path
from vexscope.ansi import ANSI
from typing import Any
from vexscope.parsers.python_parser import parse_python_file
from vexscope.parsers.rust_parser import parse_rust_file
import os

dependency_file_eco = {
    "requirements.txt": "py",
    "poetry.lock": "py",
    "pdm.lock": "py",
    "Cargo.lock": "rs",
    "Cargo.toml": "rs",
}

EXCLUDED_DIRS = {
    ".venv",
    "venv",
    "env",
    "__pycache__",
    ".git",
    "node_modules",
    "target",
    "dist",
    "build",
    "site-packages",
}

parsers: dict[str, Any] = {"py": parse_python_file, "rs": parse_rust_file}


def find_requirement_files(absolute_path: Path):
    print(f"Scanning directory {absolute_path} for requirements...")

    priority_hierarchy: dict[Path, int] = {}

    found: list[Path] = []
    for root, dirs, files in os.walk(absolute_path):
        dirs[:] = [
            d for d in dirs if d not in EXCLUDED_DIRS and not d.endswith(".egg-info")
        ]

        for filename in files:
            if filename in dependency_file_eco:
                found.append(Path(root) / filename)

    for requirement in found:
        print(
            f"{ANSI.BOLD}Found:{ANSI.RESET} {requirement} under {dependency_file_eco[str(requirement.name)]}"
        )

    for requirement in found:
        file_type = dependency_file_eco[str(requirement.name)]
        handler = parsers[file_type]
        priority = handler(requirement)
        priority_hierarchy[requirement] = priority

    print(priority_hierarchy)

    if not found:
        print("Found no requirement files.")
