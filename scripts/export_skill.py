#!/usr/bin/env python3
"""Export the electronic engineering tutor for desktop agents and web import."""

import argparse
import re
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit, urlunsplit
from zipfile import ZIP_DEFLATED, ZipFile

NAME = "electronic-engineering-tutor"
ROOT = Path(__file__).resolve().parents[1] / "skills" / NAME
WEB_TYPES = {".md", ".txt", ".csv", ".svg", ".html", ".py"}
WEB_SOURCE_TYPES = {".cir", ".circ", ".sv"}
LINK_TARGET = re.compile(r"(?<=\]\()([^)\s]+)(?=\))")


def web_names(files):
    names = {}
    for path in files:
        suffix = PurePosixPath(path).suffix
        if suffix in WEB_TYPES:
            names[path] = path
        elif suffix in WEB_SOURCE_TYPES:
            names[path] = f"{path}.txt"
        else:
            raise ValueError(f"Choose a Gemini-compatible extension for {path}.")
    if len(set(names.values())) != len(names):
        raise ValueError("Two files would have the same path in the web archive.")
    return names


def translate_links(source, path, names):
    def translate(match):
        target = urlsplit(match[1])
        if target.scheme or target.netloc or not target.path:
            return match[0]
        directory = (ROOT / path).parent
        linked_path = (directory / target.path).resolve()
        if not linked_path.is_relative_to(ROOT):
            return match[0]
        relative = linked_path.relative_to(ROOT).as_posix()
        if relative in names and relative != names[relative]:
            return urlunsplit(target._replace(path=f"{target.path}.txt"))
        return match[0]

    return LINK_TARGET.sub(translate, source)


def write_archive(output, files, names, web):
    with ZipFile(output, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            content = (ROOT / path).read_bytes()
            if web and path.endswith(".md"):
                content = translate_links(content.decode("utf-8"), path, names).encode("utf-8")
            archive.writestr(names[path], content)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path.cwd(), help="directory for created ZIP files")
    parser.add_argument("--format", choices=["all", "full", "web"], default="all")
    args = parser.parse_args()

    files = sorted(
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*")
        if path.is_file() and not path.is_symlink()
        and not any(part.startswith(".") or part == "__pycache__" for part in path.relative_to(ROOT).parts)
        and path.suffix != ".pyc"
    )
    if "SKILL.md" not in files:
        parser.error("Expected SKILL.md under the checked-in skill directory.")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    if args.format in {"all", "full"}:
        output = args.output_dir / f"{NAME}.zip"
        write_archive(output, files, {path: f"{NAME}/{path}" for path in files}, web=False)
        print(output)
    if args.format in {"all", "web"}:
        if len(files) > 100:
            parser.error("The Gemini web package allows at most 100 files.")
        try:
            names = web_names(files)
        except ValueError as error:
            parser.error(str(error))
        output = args.output_dir / f"{NAME}-web.zip"
        write_archive(output, files, names, web=True)
        print(output)


if __name__ == "__main__":
    main()
