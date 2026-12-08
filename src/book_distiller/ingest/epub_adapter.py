from __future__ import annotations

from pathlib import Path

from book_distiller.ingest.html_adapter import parse_html
from book_distiller.models import ParsedUnit


class EPUBAdapter:
    def parse(self, path: Path, slug: str) -> list[ParsedUnit]:
        try:
            from ebooklib import ITEM_DOCUMENT, epub
        except ImportError as exc:
            raise RuntimeError("EPUB support requires `uv sync --extra pdf` (ebooklib).") from exc
        book = epub.read_epub(str(path))
        units: list[ParsedUnit] = []
        for item in book.get_items_of_type(ITEM_DOCUMENT):
            units.extend(
                parse_html(
                    item.get_content().decode("utf-8", errors="replace"),
                    slug,
                    chapter=len(units) + 1,
                )
            )
        return units
