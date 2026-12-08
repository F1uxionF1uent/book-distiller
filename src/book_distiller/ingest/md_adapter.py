from __future__ import annotations

import re
from pathlib import Path

from book_distiller.ingest.base import Adapter, book_uri, split_sentences
from book_distiller.ingest.security import strip_hidden_markup
from book_distiller.models import ParsedUnit

_HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")


class MarkdownAdapter(Adapter):
    def parse(self, path: Path, slug: str) -> list[ParsedUnit]:
        text = path.read_text(encoding="utf-8-sig")
        return parse_markdown(text, slug)


def parse_markdown(text: str, slug: str, chapter: int = 1) -> list[ParsedUnit]:
    text = strip_hidden_markup(text)
    units: list[ParsedUnit] = []
    section = str(chapter)
    p = 0
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        heading = _HEADING.match(line)
        if heading:
            title = heading.group(2)
            number = re.match(r"(\d+(?:\.\d+)*)", title)
            if number:
                section = number.group(1)
                chapter = int(section.split(".", maxsplit=1)[0])
            i += 1
            continue
        if line.startswith("```") or line.startswith("~~~"):
            fence = line[:3]
            language = line[3:].strip() or None
            block: list[str] = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith(fence):
                block.append(lines[i])
                i += 1
            i += 1
            p += 1
            code = "\n".join(block).rstrip()
            units.append(
                ParsedUnit(
                    uri=book_uri(slug, chapter, section, p),
                    chapter=chapter,
                    section=section,
                    unit_type="code_block",
                    full_text=code,
                    code_blocks=[code],
                    language=language,
                )
            )
            continue
        block = [line]
        i += 1
        while (
            i < len(lines)
            and lines[i].strip()
            and not _HEADING.match(lines[i].strip())
            and not lines[i].strip().startswith(("```", "~~~"))
        ):
            block.append(lines[i].strip())
            i += 1
        content = " ".join(block)
        p += 1
        unit_type = (
            "exercise"
            if re.match(r"(?i)^(?:exercise|problem)\s+\d", content)
            else "footnote"
            if content.startswith("[^")
            else "paragraph"
        )
        units.append(
            ParsedUnit(
                uri=book_uri(slug, chapter, section, p),
                chapter=chapter,
                section=section,
                unit_type=unit_type,
                full_text=content,
                sentences=split_sentences(content),
            )
        )
    return units
