"""Copy the stylesheet and link script the diagram buttons need into a site's docs directory."""

import argparse
import shutil
from importlib.resources import files
from pathlib import Path

ASSETS = ("likec4-links.js", "likec4.css")


def main() -> None:
    parser = argparse.ArgumentParser(prog="zensical-likec4", description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    assets = commands.add_parser("assets", help="copy likec4-links.js and likec4.css into a directory")
    assets.add_argument("directory", type=Path, help="target directory, for example docs/assets/likec4")
    args = parser.parse_args()

    args.directory.mkdir(parents=True, exist_ok=True)
    for name in ASSETS:
        shutil.copyfile(str(files("zensical_likec4") / "assets" / name), args.directory / name)
        print(args.directory / name)


if __name__ == "__main__":
    main()
