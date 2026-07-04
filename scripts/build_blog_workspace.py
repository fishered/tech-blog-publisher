#!/usr/bin/env python3
"""Create a bilingual technical blog package workspace."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    return slug or "technical-blog"


def write_if_missing(path: Path, text: str) -> None:
    if not path.exists():
        path.write_text(text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("title", help="Topic title or slug")
    parser.add_argument("--root", default="output", help="Root output directory")
    parser.add_argument("--slug", help="Override generated slug")
    parser.add_argument("--with-templates", action="store_true", help="Create starter zh.md and en.md files")
    args = parser.parse_args()

    slug = args.slug or slugify(args.title)
    package = Path(args.root) / slug
    for subdir in [
        package,
        package / "assets" / "screenshots",
        package / "assets" / "diagrams",
        package / "assets" / "icons",
    ]:
        subdir.mkdir(parents=True, exist_ok=True)

    manifest = package / "visual-manifest.json"
    write_if_missing(
        manifest,
        json.dumps({"topic": args.title, "slug": slug, "visuals": []}, ensure_ascii=False, indent=2) + "\n",
    )

    if args.with_templates:
        template = """# {title}

> Summary: TODO

Tags: TODO

## Why This Matters

TODO

## Core Idea

TODO

## How It Works

TODO

## Implementation Walkthrough

TODO

## Pitfalls and Tradeoffs

TODO

## Conclusion

TODO
"""
        write_if_missing(package / "zh.md", template.format(title=args.title))
        write_if_missing(package / "en.md", template.format(title=args.title))

    print(package.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
