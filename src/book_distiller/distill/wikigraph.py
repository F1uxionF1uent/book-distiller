from __future__ import annotations

import re

from book_distiller.models import ParsedUnit, Triple


def entity_slug(name: str) -> str:
    value = name.strip().strip("`'\".,:;()[]{}")
    value = re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", value)
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def extract_triples(unit: ParsedUnit) -> list[Triple]:
    text = unit.full_text
    candidates = set(re.findall(r"`([^`]{2,60})`", text))
    candidates.update(re.findall(r"\b[A-Z][A-Za-z0-9-]{2,}(?:\s+[A-Z][A-Za-z0-9-]+){0,2}", text))
    candidates.update(re.findall(r"\b[a-z]+(?:-[a-z]+)+\b", text))
    stopwords = {
        "the",
        "this",
        "that",
        "these",
        "those",
        "chapter",
        "exercise",
        "every",
        "however",
        "first",
        "finally",
        "after",
        "above",
        "below",
        "notice",
        "assume",
        "expressions",
        "evaluating",
        "observe",
        "consider",
        "define",
        "footnotes",
        "for",
        "thus",
        "there",
        "also",
        "because",
        "when",
        "what",
        "with",
        "from",
        "same",
        "such",
        "later",
        "some",
        "each",
        "many",
        "more",
        "most",
        "other",
        "only",
        "into",
        "then",
        "than",
        "which",
        "while",
        "where",
        "will",
        "would",
        "should",
        "could",
        "must",
        "can",
        "all",
        "now",
    }
    terms = sorted(
        (
            x.strip()
            for x in candidates
            if entity_slug(x)
            and entity_slug(x) not in stopwords
            and re.fullmatch(r"[A-Za-z][A-Za-z0-9 -]{2,}", x.strip())
        ),
        key=str.casefold,
    )
    if len(terms) < 2:
        return []
    return [
        Triple(
            subject=terms[0],
            predicate="is discussed with",
            object=terms[1],
            source_uri=unit.uri,
            confidence=0.55,
        )
    ]
