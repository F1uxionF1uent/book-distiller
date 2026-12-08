from __future__ import annotations

import re

from book_distiller.models import FoldedUnit


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def verify_fold(fold: FoldedUnit) -> tuple[bool, list[str]]:
    errors: list[str] = []
    if any(i < 1 or i > len(fold.sentences) for i in fold.evidence):
        errors.append("evidence index is outside the 1-based sentence range")
    else:
        expected = [fold.sentences[i - 1] for i in fold.evidence]
        if [normalize(x) for x in fold.brief] != [normalize(x) for x in expected]:
            errors.append("brief must exactly match the sentences selected by evidence")
    if not fold.topic or fold.topic.casefold() not in fold.takeaway.casefold():
        errors.append("topic must occur as a case-insensitive substring of takeaway")
    if len(fold.takeaway.split()) == 0:
        errors.append("takeaway cannot be empty")
    return not errors, errors
