#!/usr/bin/env python3
"""Validate structural conventions for this llm-wiki repository."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


WIKILINK_RE = re.compile(r"\[\[([^\]\|#]+)(?:#[^\]\|]+)?(?:\|[^\]]+)?\]\]")
LOG_HEADING_RE = re.compile(r"^## \[\d{4}-\d{2}-\d{2}\] [a-z][a-z0-9_-]* \| .+")
IGNORED_INDEX_PAGES = {"index.md", "log.md"}


def page_name(path: Path, wiki_dir: Path) -> str:
    return path.relative_to(wiki_dir).with_suffix("").as_posix()


def wiki_pages(wiki_dir: Path) -> dict[str, Path]:
    return {
        page_name(path, wiki_dir): path
        for path in wiki_dir.rglob("*.md")
        if path.relative_to(wiki_dir).as_posix() not in IGNORED_INDEX_PAGES
    }


def extract_wikilinks(text: str) -> list[str]:
    return [match.strip() for match in WIKILINK_RE.findall(text)]


def validate(root: Path | str = ".") -> list[str]:
    root = Path(root)
    wiki_dir = root / "wiki"
    index_path = wiki_dir / "index.md"
    log_path = wiki_dir / "log.md"
    errors: list[str] = []

    if not wiki_dir.is_dir():
        return ["wiki/ directory is missing"]

    if not index_path.is_file():
        errors.append("wiki/index.md is missing")
    if not log_path.is_file():
        errors.append("wiki/log.md is missing")
    if errors:
        return errors

    pages = wiki_pages(wiki_dir)

    for path in sorted(wiki_dir.rglob("*.md")):
        rel_path = path.relative_to(root).as_posix()
        for link in extract_wikilinks(path.read_text(encoding="utf-8")):
            if link not in pages:
                errors.append(f"{rel_path} links to missing page [[{link}]]")

    indexed_pages = set(extract_wikilinks(index_path.read_text(encoding="utf-8")))
    for name, path in sorted(pages.items()):
        if name not in indexed_pages:
            rel_path = path.relative_to(root).as_posix()
            errors.append(f"{rel_path} is not listed in wiki/index.md")

    log_text = log_path.read_text(encoding="utf-8")
    log_headings = [line for line in log_text.splitlines() if line.startswith("## ")]
    if not log_headings:
        errors.append("wiki/log.md must contain at least one level-2 log entry")
    for heading in log_headings:
        if not LOG_HEADING_RE.match(heading):
            errors.append("wiki/log.md heading must match: ## [YYYY-MM-DD] type | Title")
            break

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate llm-wiki structure")
    parser.add_argument("root", nargs="?", default=".", help="Repository root to validate")
    args = parser.parse_args(argv)

    errors = validate(Path(args.root))
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print("wiki_check: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
