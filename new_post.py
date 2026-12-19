#!/usr/bin/env python3
"""Create a new Markdown article in docs/<category>/ from templates/article.md."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
import re
import sys

PROJECT_ROOT = Path(__file__).resolve().parent
TEMPLATE_PATH = PROJECT_ROOT / "templates" / "article.md"
DOCS_DIR = PROJECT_ROOT / "docs"
DEFAULT_AUTHOR = "Ed Rantanen"
CATEGORIES = ("prompts", "models", "workflows", "archive")
CATEGORY_DIRS = {
    "prompts": DOCS_DIR / "llm" / "prompts",
    "models": DOCS_DIR / "llm" / "models",
    "workflows": DOCS_DIR / "workflows",
    "archive": DOCS_DIR / "archive",
}


def slugify(text: str) -> str:
    """Convert a title into a lowercase hyphenated filename slug."""
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "untitled"


def create_article(
    title: str,
    category: str,
    slug: str | None = None,
    tags: str = "",
    author: str = DEFAULT_AUTHOR,
    force: bool = False,
) -> Path:
    """Render templates/article.md into docs/<category>/<slug>.md and return the path."""
    if not TEMPLATE_PATH.is_file():
        raise FileNotFoundError(f"Template not found: {TEMPLATE_PATH}")

    clean_slug = slugify(slug or title)
    target_dir = CATEGORY_DIRS.get(category, DOCS_DIR / category)
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / f"{clean_slug}.md"

    if target_file.exists() and not force:
        raise FileExistsError(
            f"Article already exists: {target_file} (use --force to overwrite)"
        )

    rendered = TEMPLATE_PATH.read_text(encoding="utf-8")
    replacements = {
        "{{TITLE}}": title,
        "{{DATE}}": date.today().isoformat(),
        "{{AUTHOR}}": author,
        "{{CATEGORY}}": category,
        "{{TAGS}}": tags,
    }
    for placeholder, value in replacements.items():
        rendered = rendered.replace(placeholder, value)

    target_file.write_text(rendered, encoding="utf-8")
    return target_file


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create a new MkDocs wiki article from templates/article.md."
    )
    parser.add_argument("title", help="Article title (e.g. 'Prompt Caching Notes')")
    parser.add_argument(
        "-c",
        "--category",
        default="prompts",
        choices=CATEGORIES,
        help="Target docs/ category folder (default: prompts)",
    )
    parser.add_argument(
        "-s",
        "--slug",
        default=None,
        help="Optional filename slug (defaults to slugified title)",
    )
    parser.add_argument(
        "-t",
        "--tags",
        default="",
        help="Comma-separated tags (e.g. 'llm, rag')",
    )
    parser.add_argument(
        "-a",
        "--author",
        default=DEFAULT_AUTHOR,
        help=f"Author name (default: '{DEFAULT_AUTHOR}')",
    )
    parser.add_argument(
        "-f",
        "--force",
        action="store_true",
        help="Overwrite the target file if it already exists",
    )

    args = parser.parse_args()
    try:
        created = create_article(
            title=args.title,
            category=args.category,
            slug=args.slug,
            tags=args.tags,
            author=args.author,
            force=args.force,
        )
    except (FileExistsError, FileNotFoundError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Created: {created.relative_to(PROJECT_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
