#!/usr/bin/env python3
"""Check the tutor skill as an unpacked directory and optionally as a ZIP."""

import argparse
from itertools import product
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree
from zipfile import ZipFile

SKILL_NAME = "electronic-engineering-tutor"
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^)\s]+)\)|!\[[^\]\n]*\]\(([^)\s]+)\)")
FRONTMATTER = re.compile(
    r'^---\nname: (?P<name>[a-z0-9]+(?:-[a-z0-9]+)*)\n'
    r'description: (?P<description>[^\n]+)\n'
    r'metadata:\n  version: "[0-9]+\.[0-9]+\.[0-9]+"\n---\n(?P<body>[\s\S]+)$'
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def local_links(markdown):
    for match in LINK.finditer(markdown):
        location = urlsplit(match.group(1) or match.group(2))
        if not location.scheme and not location.netloc and location.path:
            yield unquote(location.path)


def check_manifest(root):
    require(root.name == SKILL_NAME, f"Expected directory {SKILL_NAME}.")
    require(list(root.rglob("SKILL.md")) == [root / "SKILL.md"], "Expected one root SKILL.md.")
    content = (root / "SKILL.md").read_text(encoding="utf-8")
    match = FRONTMATTER.fullmatch(content)
    require(match is not None, "Unexpected frontmatter format for this bundle.")
    require(match["name"] == root.name and len(match["name"]) <= 64, "Invalid skill name.")
    description = match["description"]
    require(0 < len(description) <= 200 and ": " not in description and " #" not in description,
            "Expected a plain YAML description within the Claude web limit of 200 characters.")
    module_paths = sorted((root / "references").glob("[0-9][0-9]-*.md"))
    require([int(path.name[:2]) for path in module_paths] == list(range(1, 16)),
            "Expected the numbered modules 01 to 15.")
    required = {path.relative_to(root).as_posix() for path in module_paths}
    required.update(f"references/{name}.md" for name in ("engineering-math", "dsp", "communications"))
    require(required <= set(local_links(match["body"])), "One or more subjects are missing from the router.")
    return len(module_paths)


def check_links(root):
    count = 0
    for markdown in sorted(root.rglob("*.md")):
        for link in local_links(markdown.read_text(encoding="utf-8")):
            destination = (markdown.parent / link).resolve()
            require(destination.is_relative_to(root) and destination.is_file(),
                    f"{markdown.relative_to(root)} has an invalid local link: {link}")
            count += 1
    return count


def check_fixtures(root):
    vectors = root / "examples/logisim/full-adder-vectors.txt"
    lines = [line.split("#", 1)[0].split() for line in vectors.read_text(encoding="utf-8").splitlines()]
    lines = [fields for fields in lines if fields]
    require(lines[0] == ["A", "B", "Cin", "Sum", "Cout"], "Unexpected full-adder pin names.")
    truth_table = [
        [a, b, cin, (a + b + cin) % 2, (a + b + cin) // 2]
        for a, b, cin in product(range(2), repeat=3)
    ]
    require(sorted([int(value) for value in row] for row in lines[1:]) == truth_table,
            "Full-adder test vectors differ from binary addition.")
    project_file = root / "examples/logisim/full-adder.circ"
    if not project_file.is_file():
        project_file = project_file.with_suffix(".circ.txt")
    project = ElementTree.parse(project_file)
    require(project.find("./circuit[@name='full_adder']") is not None,
            "The Logisim project lacks the full_adder circuit.")
    for name in ("rc-schematic.svg", "nmos-pinch-off.svg"):
        diagram = ElementTree.parse(root / "examples/visuals" / name).getroot()
        require(diagram.get("viewBox") and diagram.get("aria-labelledby"), f"Incomplete SVG metadata: {name}.")
    attachments = sorted((root / "portable").glob("knowledge-*.txt"))
    modules = []
    for attachment in attachments:
        modules.extend(re.findall(r"^# ([0-9]{2}) ", attachment.read_text(encoding="utf-8"), re.MULTILINE))
    require(sorted(modules) == [f"{index:02d}" for index in range(1, 16)],
            "Expected all 15 modules once in the portable knowledge files.")


def check_zip(root, archive):
    expected = {
        f"{root.name}/{path.relative_to(root).as_posix()}": path
        for path in root.rglob("*") if path.is_file()
    }
    with ZipFile(archive) as bundle:
        names = [entry.filename for entry in bundle.infolist() if not entry.is_dir()]
        require(len(set(names)) == len(names), "Duplicate ZIP members.")
        require(set(names) == set(expected), "ZIP and unpacked tree contain different files.")
        require(bundle.testzip() is None, "ZIP checksum failure.")
        for name, path in expected.items():
            require(bundle.read(name) == path.read_bytes(), f"ZIP content differs: {name}")
    return len(expected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--zip", type=Path, help="compare the archive to the unpacked skill")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        modules = check_manifest(root)
        links = check_links(root)
        check_fixtures(root)
        print(f"PASS: one manifest, {modules} subject modules, {links} relative links, static fixtures.")
        if args.zip:
            print(f"PASS: {check_zip(root, args.zip)} ZIP files match the unpacked skill.")
    except (ValueError, OSError, KeyError, ElementTree.ParseError) as error:
        parser.exit(1, f"FAIL: {error}\n")


if __name__ == "__main__":
    main()
