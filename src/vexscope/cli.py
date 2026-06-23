from pathlib import Path
from vexscope.detect import find_requirement_files
import click
import os
import sys

VERSION = "0.1.1"


@click.command()
@click.version_option(VERSION)
@click.argument(
    "target",
    type=click.Path(exists=False, file_okay=False, dir_okay=True),
    required=False,
)
def main(target: str | None):
    if target is None:
        target = "."

    expanded_path = os.path.expanduser(target)
    full_path = os.path.abspath(expanded_path)

    if not os.path.isdir(full_path):
        click.echo(
            f"Error: Directory {click.format_filename(target)} does not exist.",
            err=True,
        )
        sys.exit(1)

    click.echo(f"Target: {full_path}")
    full_path = Path(full_path)
    find_requirement_files(full_path)


if __name__ == "__main__":
    main()
