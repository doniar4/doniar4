"""Checks to run before pushing the profile.

    python3 tools/check.py

1. Every generated card matches facts.py (same as build.py --check).
2. Every SVG in assets/ is well-formed XML with a title and a description.
3. Every image the README points at exists, and every SVG is used.
"""

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import build

ROOT = Path(__file__).resolve().parent.parent
NS = "{http://www.w3.org/2000/svg}"


def main():
    problems = []
    if build.main(check=True):
        problems.append("generated cards are out of date")

    for svg in sorted((ROOT / "assets").glob("*.svg")):
        try:
            tree = ET.parse(svg).getroot()
        except ET.ParseError as error:
            problems.append(f"{svg.name}: not valid XML ({error})")
            continue
        for tag in ("title", "desc"):
            if not (tree.findtext(NS + tag) or "").strip():
                problems.append(f"{svg.name}: missing <{tag}> for screen readers")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    linked = set(re.findall(r"assets/[\w.-]+\.svg", readme))
    for path in sorted(linked):
        if not (ROOT / path).exists():
            problems.append(f"README links to {path}, which does not exist")
    for svg in sorted((ROOT / "assets").glob("*.svg")):
        if f"assets/{svg.name}" not in linked:
            problems.append(f"{svg.name} is not used by the README")

    for problem in problems:
        print("✗", problem)
    print("Profile checks passed." if not problems else f"{len(problems)} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
