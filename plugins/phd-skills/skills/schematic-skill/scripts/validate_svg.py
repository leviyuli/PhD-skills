#!/usr/bin/env python3
"""Validate a schematic-skill SVG using only the Python standard library."""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse
import xml.etree.ElementTree as ET


SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"
DISALLOWED_ELEMENTS = {"image", "script", "foreignObject", "iframe", "audio", "video"}
PLACEHOLDER_RE = re.compile(r"\b(?:TODO|placeholder|replace with)\b", re.IGNORECASE)
URL_FUNCTION_RE = re.compile(r"url\(([^)]+)\)", re.IGNORECASE)
FONT_SIZE_RE = re.compile(r"(?:^|;)\s*font-size\s*:\s*([0-9]+(?:\.[0-9]+)?)px", re.IGNORECASE)


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def parse_viewbox(raw: str | None) -> tuple[float, float, float, float] | None:
    if not raw:
        return None
    parts = re.split(r"[\s,]+", raw.strip())
    if len(parts) != 4:
        return None
    try:
        values = tuple(float(part) for part in parts)
    except ValueError:
        return None
    if values[2] <= 0 or values[3] <= 0:
        return None
    return values  # type: ignore[return-value]


def is_external_reference(value: str) -> bool:
    value = value.strip().strip("'\"")
    if not value or value.startswith("#"):
        return False
    parsed = urlparse(value)
    if parsed.scheme or parsed.netloc:
        return True
    return not value.startswith("#")


def validate(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    if path.suffix.lower() != ".svg":
        errors.append("The output filename must end in .svg.")
    if not path.is_file():
        return [f"File not found: {path}"], warnings

    try:
        source = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return ["SVG must be UTF-8 encoded."], warnings

    if PLACEHOLDER_RE.search(source):
        errors.append("SVG contains TODO/template placeholder text.")
    if "data:" in source.lower():
        errors.append("Data URLs are not allowed in a standalone vector schematic.")
    if re.search(r"@import|@font-face", source, re.IGNORECASE):
        errors.append("External imports and embedded font declarations are not allowed.")

    try:
        root = ET.fromstring(source)
    except ET.ParseError as exc:
        return [f"Invalid XML: {exc}"], warnings

    if root.tag != f"{{{SVG_NS}}}svg":
        errors.append("Root element must be an SVG in the SVG namespace.")

    children = list(root)
    if not children or local_name(children[0].tag) != "title":
        errors.append("The first child of the root SVG must be <title>.")
    if len(children) < 2 or local_name(children[1].tag) != "desc":
        errors.append("The second child of the root SVG must be <desc>.")

    if root.get("role") != "img":
        errors.append('Root SVG must include role="img".')
    viewbox = parse_viewbox(root.get("viewBox"))
    if viewbox is None:
        errors.append("Root SVG must include a valid positive four-number viewBox.")

    ids = [element.get("id") for element in root.iter() if element.get("id")]
    duplicates = sorted(identifier for identifier, count in Counter(ids).items() if count > 1)
    if duplicates:
        errors.append(f"Duplicate id values: {', '.join(duplicates)}")

    aria_ids = (root.get("aria-labelledby") or "").split()
    if len(aria_ids) < 2:
        errors.append("aria-labelledby must reference both the title and description IDs.")
    missing_aria_ids = [identifier for identifier in aria_ids if identifier not in ids]
    if missing_aria_ids:
        errors.append(f"aria-labelledby references missing IDs: {', '.join(missing_aria_ids)}")

    title_elements = [element for element in root.iter() if local_name(element.tag) == "title"]
    desc_elements = [element for element in root.iter() if local_name(element.tag) == "desc"]
    if not title_elements or not "".join(title_elements[0].itertext()).strip():
        errors.append("Accessible title must not be empty.")
    if not desc_elements or not "".join(desc_elements[0].itertext()).strip():
        errors.append("Accessible description must not be empty.")

    for element in root.iter():
        name = local_name(element.tag)
        if name in DISALLOWED_ELEMENTS:
            errors.append(f"Disallowed <{name}> element found.")

        for key, value in element.attrib.items():
            attr_name = local_name(key)
            if attr_name == "href" and is_external_reference(value):
                errors.append(f"External href is not allowed: {value}")
            for match in URL_FUNCTION_RE.finditer(value):
                reference = match.group(1).strip().strip("'\"")
                if not reference.startswith("#"):
                    errors.append(f"External CSS/SVG url() reference is not allowed: {reference}")

        if name == "style":
            css = "".join(element.itertext())
            for match in URL_FUNCTION_RE.finditer(css):
                reference = match.group(1).strip().strip("'\"")
                if not reference.startswith("#"):
                    errors.append(f"External CSS url() reference is not allowed: {reference}")
            for match in FONT_SIZE_RE.finditer(css):
                if float(match.group(1)) < 20:
                    warnings.append(f"CSS font size {match.group(1)}px is below the 20-unit minimum.")

        if name == "text":
            text_value = "".join(element.itertext()).strip()
            raw_size = element.get("font-size")
            if raw_size:
                match = re.match(r"([0-9]+(?:\.[0-9]+)?)", raw_size)
                if match and float(match.group(1)) < 20:
                    warnings.append(f'Text "{text_value[:40]}" uses a font size below 20 units.')

    # Deduplicate messages without hiding distinct problems.
    errors = list(dict.fromkeys(errors))
    warnings = list(dict.fromkeys(warnings))
    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path, help="Path to the SVG schematic to validate")
    args = parser.parse_args()

    errors, warnings = validate(args.svg)
    for warning in warnings:
        print(f"WARNING: {warning}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"Validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1

    print(f"SVG is valid: {args.svg}")
    if warnings:
        print(f"Validation completed with {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
