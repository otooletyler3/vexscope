from pathlib import Path
from vexscope.ansi import ANSI
import click
import os
import sys

VERSION = "0.1.0"

dependency_file_eco = {
    "requirements.txt": "py",
    "poetry.lock": "py",
    "pdm.lock": "py",
    "Cargo.lock": "rs",
    "Cargo.toml": "rs",
}


def find_requirement_files(absolute_path: Path):
    print(f"Scanning directory {absolute_path} for requirements...")

    found: list[Path] = []
    for file_path in absolute_path.rglob("*"):
        if file_path.name in dependency_file_eco:
            found.append(file_path)


    for requirement in found:
        print(f"{ANSI.BOLD}Found:{ANSI.RESET} {requirement} under {dependency_file_eco[str(requirement.name)]}")



@click.command()
@click.version_option(VERSION)
@click.argument("target", type=click.Path(exists=False, file_okay=False, dir_okay=True))
def main(target: str):
    expanded_path = os.path.expanduser(target)
    full_path = os.path.abspath(expanded_path)

    if not os.path.isdir(full_path):
        click.echo(
            f"Error: Directory {click.format_filename(target)} does not exist.",
            err=True,
        )
        sys.exit(1)

    print(f"Target: {full_path}")
    final_path = Path(full_path)

    find_requirement_files(final_path)


if __name__ == "__main__":
    main()
