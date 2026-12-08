from __future__ import annotations

import re
from pathlib import Path

from book_distiller.ingest.epub_adapter import EPUBAdapter
from book_distiller.ingest.html_adapter import HTMLAdapter
from book_distiller.ingest.md_adapter import MarkdownAdapter
from book_distiller.ingest.pdf_adapter import PDFAdapter
from book_distiller.models import ParsedUnit


def ingest_path(path: Path, slug: str, rtl_ocr: bool = False) -> list[ParsedUnit]:
    if path.is_dir():
        files = sorted(
            p
            for p in path.rglob("*")
            if p.is_file()
            and not p.name.lower().startswith(("license", "readme"))
            and p.suffix.lower() in {".html", ".xhtml", ".md", ".txt", ".pdf", ".epub"}
        )
        files.sort(
            key=lambda item: [
                int(part) if part.isdigit() else part.lower()
                for part in re.split(r"(\d+)", item.name)
            ]
        )
        units: list[ParsedUnit] = []
        for file in files:
            units.extend(ingest_file(file, slug, rtl_ocr))
        counters: dict[tuple[int, str], int] = {}
        for unit in units:
            key = (unit.chapter, unit.section)
            counters[key] = counters.get(key, 0) + 1
            unit.uri = f"book://{slug}/ch{unit.chapter}/sec{unit.section}/p{counters[key]}"
        return units
    return ingest_file(path, slug, rtl_ocr)


def ingest_file(path: Path, slug: str, rtl_ocr: bool = False) -> list[ParsedUnit]:
    ext = path.suffix.lower()
    if ext in {".html", ".xhtml"}:
        return HTMLAdapter().parse(path, slug)
    if ext in {".md", ".txt"}:
        return MarkdownAdapter().parse(path, slug)
    if ext == ".pdf":
        return PDFAdapter().parse(path, slug, rtl_ocr=rtl_ocr)
    if ext == ".epub":
        return EPUBAdapter().parse(path, slug)
    raise ValueError(f"Unsupported input type: {path.suffix}")
