#!/usr/bin/env python3
"""Minimal, zero-dependency validator for this single-skill repository."""
from __future__ import annotations

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        fail("SKILL.md must start with YAML front matter delimited by ---")
    end = text.find("\n---\n", 4)
    if end == -1:
        fail("SKILL.md front matter is not closed with ---")
    block = text[4:end]
    fields: dict[str, str] = {}
    for raw in block.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("metadata:"):
            continue
        if raw.startswith((" ", "\t")):
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"').strip("'")
    return fields


def main() -> None:
    if not SKILL.exists():
        fail("root SKILL.md is missing")

    text = SKILL.read_text(encoding="utf-8")
    fields = parse_frontmatter(text)

    name = fields.get("name", "")
    description = fields.get("description", "")

    if not name:
        fail("front matter requires non-empty 'name'")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        fail("'name' must be lowercase kebab-case")
    if not description:
        fail("front matter requires non-empty 'description'")
    if len(description) < 20:
        fail("'description' is suspiciously short")

    for required in [
        ROOT / "references" / "STYLE_ANALYSIS.md",
        ROOT / "templates" / "PAPER_SKELETON.md",
        ROOT / "README.md",
        ROOT / "LICENSE",
    ]:
        if not required.exists():
            fail(f"required repository file missing: {required.relative_to(ROOT)}")

    print(f"OK: {name}")


if __name__ == "__main__":
    main()
