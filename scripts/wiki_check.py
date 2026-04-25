#!/usr/bin/env python3
"""校验本 LLM Wiki 仓库的结构约定。"""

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
        return ["缺少 wiki/ 目录"]

    if not index_path.is_file():
        errors.append("缺少 wiki/index.md")
    if not log_path.is_file():
        errors.append("缺少 wiki/log.md")
    if errors:
        return errors

    pages = wiki_pages(wiki_dir)

    for path in sorted(wiki_dir.rglob("*.md")):
        rel_path = path.relative_to(root).as_posix()
        for link in extract_wikilinks(path.read_text(encoding="utf-8")):
            if link not in pages:
                errors.append(f"{rel_path} 链接到不存在的页面 [[{link}]]")

    indexed_pages = set(extract_wikilinks(index_path.read_text(encoding="utf-8")))
    for name, path in sorted(pages.items()):
        if name not in indexed_pages:
            rel_path = path.relative_to(root).as_posix()
            errors.append(f"{rel_path} 未列入 wiki/index.md")

    log_text = log_path.read_text(encoding="utf-8")
    log_headings = [line for line in log_text.splitlines() if line.startswith("## ")]
    if not log_headings:
        errors.append("wiki/log.md 必须至少包含一条二级日志记录")
    for heading in log_headings:
        if not LOG_HEADING_RE.match(heading):
            errors.append(
                "wiki/log.md 标题必须匹配格式：## [YYYY-MM-DD] type | Title"
            )
            break

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="校验 LLM Wiki 结构")
    parser.add_argument("root", nargs="?", default=".", help="要校验的仓库根目录")
    args = parser.parse_args(argv)

    errors = validate(Path(args.root))
    if errors:
        for error in errors:
            print(f"错误：{error}", file=sys.stderr)
        return 1

    print("wiki_check：通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
