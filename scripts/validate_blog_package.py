#!/usr/bin/env python3
"""Validate a bilingual technical blog package."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")


def collect_images(markdown: str) -> list[str]:
    return [match.group(1).split()[0].strip("<>") for match in IMAGE_RE.finditer(markdown)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", help="Package directory containing zh.md and en.md")
    args = parser.parse_args()

    package = Path(args.package)
    errors: list[str] = []

    for name in ["zh.md", "en.md"]:
        path = package / name
        if not path.exists():
            errors.append(f"Missing {name}")
            continue
        text = path.read_text(encoding="utf-8")
        if not re.search(r"^#\s+\S+", text, re.MULTILINE):
            errors.append(f"{name}: missing H1 title")
        if len(re.findall(r"^##\s+", text, re.MULTILINE)) < 3:
            errors.append(f"{name}: expected at least 3 H2 sections")
        for image in collect_images(text):
            if image.startswith(("http://", "https://")):
                continue
            image_path = package / image
            if not image_path.exists():
                errors.append(f"{name}: missing image asset {image}")

    if not (package / "visual-manifest.json").exists():
        errors.append("Missing visual-manifest.json")

    if errors:
        for error in errors:
            print(f"[ERROR] {error}")
        return 1

    print(f"[OK] Blog package looks valid: {package.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
