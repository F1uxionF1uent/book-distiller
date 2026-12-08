from __future__ import annotations

import re
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag

from book_distiller.ingest.base import Adapter, book_uri, split_sentences
from book_distiller.ingest.security import strip_hidden_html
from book_distiller.models import ParsedUnit


class HTMLAdapter(Adapter):
    def parse(self, path: Path, slug: str) -> list[ParsedUnit]:
        return parse_html(path.read_text(encoding="utf-8-sig"), slug)


def parse_html(source: str, slug: str, chapter: int = 1) -> list[ParsedUnit]:
    cleaned = strip_hidden_html(source)
    parser = "xml" if cleaned.lstrip().startswith("<?xml") else "lxml"
    soup = BeautifulSoup(cleaned, parser)
    for node in soup.find_all(["nav", "header", "footer"]):
        node.decompose()
    units: list[ParsedUnit] = []
    section = str(chapter)
    p = 0
    root = soup.body or soup
    for node in root.find_all(
        ["h1", "h2", "h3", "h4", "h5", "h6", "p", "pre", "li", "blockquote", "div"], recursive=True
    ):
        if node.name.startswith("h"):
            text = node.get_text(" ", strip=True)
            m = re.search(r"\b(\d+(?:\.\d+)+)\b", text)
            if m:
                section = m.group(1)
                chapter = int(section.split(".", maxsplit=1)[0])
            elif re.match(r"(?i)chapter\s+(\d+)", text):
                chapter = int(re.search(r"(?i)chapter\s+(\d+)", text).group(1))
                section = str(chapter)
            continue
        if node.find_parent(["pre", "li", "p", "blockquote"]):
            continue
        class_values = node.get("class", [])
        if isinstance(class_values, str):
            class_values = [class_values]
        classes = " ".join(class_values).lower()
        if node.name != "div" and node.find_parent(
            "div", class_=re.compile(r"footnote|exercise", re.I)
        ):
            continue
        if node.name == "div" and not ("footnote" in classes or "exercise" in classes):
            continue
        if node.name == "pre" or (node.name == "div" and node.find("pre")):
            pre = node if node.name == "pre" else node.find("pre")
            code = pre.find("code") if pre else None
            content_node = code or pre
            code_text = content_node.get_text("", strip=False).strip("\n") if content_node else ""
            if not code_text:
                continue
            language = None
            if content_node:
                language_values = content_node.get("class", [])
                if isinstance(language_values, str):
                    language_values = [language_values]
                lang_class = next((c for c in language_values if c.startswith("language-")), None)
                language = lang_class.removeprefix("language-") if lang_class else None
            p += 1
            units.append(
                ParsedUnit(
                    uri=book_uri(slug, chapter, section, p),
                    chapter=chapter,
                    section=section,
                    unit_type="code_block",
                    full_text=code_text,
                    code_blocks=[code_text],
                    language=language or "scheme",
                )
            )
            continue
        code_text = "".join(
            "\n" if isinstance(child, Tag) and child.name == "br" else str(child)
            for child in node.descendants
            if isinstance(child, NavigableString) or isinstance(child, Tag) and child.name == "br"
        ).replace("\xa0", " ")
        looks_like_scheme = bool(
            re.match(
                r"\s*\(\s*(?:define|if|cond|lambda|let|[+*/=<->]|[A-Za-z][\w?!-]*\s)", code_text
            )
        )
        if node.name == "p" and len(node.find_all("br")) >= 2 and looks_like_scheme:
            code_text = "\n".join(line.rstrip() for line in code_text.splitlines()).strip()
            if code_text:
                p += 1
                units.append(
                    ParsedUnit(
                        uri=book_uri(slug, chapter, section, p),
                        chapter=chapter,
                        section=section,
                        unit_type="code_block",
                        full_text=code_text,
                        code_blocks=[code_text],
                        language="scheme",
                    )
                )
            continue
        content = node.get_text(" ", strip=True)
        if not content:
            continue
        p += 1
        low = f"{classes} {node.get('id', '')}".lower()
        unit_type = (
            "footnote"
            if "footnote" in low or "foot" in low
            else "exercise"
            if re.match(r"(?i)\s*(?:exercise|problem)\s+\d", content) or "exercise" in low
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
