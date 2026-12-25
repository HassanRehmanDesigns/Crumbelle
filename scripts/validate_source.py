"""Validate the published Shopify source and documentation without dependencies."""

import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def validate():
    errors = []
    sections = sorted((ROOT / "design-source/sections").glob("*.liquid"))
    if not sections:
        errors.append("No published Liquid sections found.")
    for path in sections:
        text = path.read_text(encoding="utf-8-sig")
        schemas = re.findall(r"{%-?\s*schema\s*-?%}(.*?){%-?\s*endschema\s*-?%}", text, re.S)
        if len(schemas) != 1:
            errors.append(f"{path.relative_to(ROOT)}: expected one section schema.")
            continue
        try:
            schema = json.loads(schemas[0])
            if not isinstance(schema, dict) or not schema.get("name"):
                errors.append(f"{path.relative_to(ROOT)}: missing section name.")
        except json.JSONDecodeError as error:
            errors.append(f"{path.relative_to(ROOT)}: invalid schema JSON: {error}")

    for path in (ROOT / "docs").glob("*.svg"):
        try:
            root = ET.parse(path).getroot()
            if root.tag != "{http://www.w3.org/2000/svg}svg":
                errors.append(f"{path.relative_to(ROOT)}: expected an SVG root.")
            if not root.get("viewBox"):
                errors.append(f"{path.relative_to(ROOT)}: missing viewBox.")
        except ET.ParseError as error:
            errors.append(f"{path.relative_to(ROOT)}: invalid SVG: {error}")

    for path in ROOT.rglob("*.md"):
        if ".git" in path.relative_to(ROOT).parts:
            continue
        text = path.read_text(encoding="utf-8-sig")
        links = re.findall(r'(?:href|src)="([^"]+)"', text)
        links += re.findall(r"\]\(([^\s)]+)\)", text)
        for link in links:
            if not link.startswith(("./", "../")):
                continue
            target = unquote(link.split("#", 1)[0].split("?", 1)[0])
            if not (path.parent / target).exists():
                errors.append(f"{path.relative_to(ROOT)}: missing local target {link}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validated {len(sections)} Liquid schemas, SVG assets, and local Markdown links.")
    return 0


if __name__ == "__main__":
    sys.exit(validate())
