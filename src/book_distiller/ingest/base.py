from __future__ import annotations

import re
from pathlib import Path

from book_distiller.models import ParsedUnit

_SENTENCE_END = re.compile(r"(?<=[.!?])\s+(?=(?:[\"'“‘(\[])?[A-Z0-9])")


def split_sentences(text: str) -> list[str]:
    """Split prose at sentence boundaries without splitting inline code or math."""
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return []
    protected: list[str] = []

    def hold(match: re.Match[str]) -> str:
        protected.append(match.group(0))
        return f"\x00{len(protected) - 1}\x00"

    text = re.sub(r"`[^`]*`|\$[^$]+\$", hold, text)
    parts = [part.strip() for part in _SENTENCE_END.split(text) if part.strip()]
    for i, part in enumerate(parts):
        for n, value in enumerate(protected):
            part = part.replace(f"\x00{n}\x00", value)
        parts[i] = part
    return parts


def book_uri(slug: str, chapter: int, section: str, index: int) -> str:
    section = section.strip(".") or str(chapter)
    return f"book://{slug}/ch{chapter}/sec{section}/p{index}"


class Adapter:
    def parse(self, path: Path, slug: str) -> list[ParsedUnit]:
        raise NotImplementedError
