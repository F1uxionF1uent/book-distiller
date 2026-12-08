from __future__ import annotations

import re

from book_distiller.distill.verify import verify_fold
from book_distiller.models import FoldedUnit, ParsedUnit


def fold_unit(unit: ParsedUnit) -> tuple[FoldedUnit, list[str]]:
    sentences = unit.sentences or ([unit.full_text] if unit.full_text else [])
    if unit.unit_type == "code_block" or not sentences:
        sentence = unit.full_text or "Code is preserved verbatim as executable source material."
        sentences = [re.sub(r"\s+", " ", sentence).strip()]
    anchor_index = next(
        (
            i
            for i, sentence in enumerate(sentences)
            if re.search(r"[A-Za-z0-9\u0600-\u06ff]{2}", sentence)
        ),
        0,
    )
    first = sentences[anchor_index]
    word_spans = list(re.finditer(r"[\w?-]+", first, flags=re.UNICODE))
    topic = (
        first[word_spans[0].start() : word_spans[min(3, len(word_spans)) - 1].end()]
        if word_spans
        else ""
    )
    selected_indexes = [anchor_index]
    next_index = next(
        (
            i
            for i in range(anchor_index + 1, len(sentences))
            if re.search(r"[A-Za-z0-9\u0600-\u06ff]{2}", sentences[i])
        ),
        None,
    )
    if next_index is not None:
        selected_indexes.append(next_index)
    selected = [sentences[i] for i in selected_indexes]
    mechanism = selected[1] if len(selected) > 1 else f"The source illustrates {topic.lower()}."
    fold = FoldedUnit(
        uri=unit.uri,
        unit_type=unit.unit_type,
        role="exercise"
        if unit.unit_type == "exercise"
        else "example"
        if unit.unit_type == "code_block"
        else "context",
        sentences=sentences,
        evidence=[i + 1 for i in selected_indexes],
        brief=selected,
        key=f"{first} {mechanism}",
        takeaway=first,
        topic=topic,
        code_blocks=unit.code_blocks,
        ai_generated=False,
    )
    ok, errors = verify_fold(fold)
    fold.verified = ok
    return fold, errors
