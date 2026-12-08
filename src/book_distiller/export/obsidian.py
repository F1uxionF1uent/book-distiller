from __future__ import annotations

import json
import re
from pathlib import Path

from book_distiller.distill.wikigraph import entity_slug
from book_distiller.models import FoldedUnit, ParsedUnit, Triple


def _entity_pattern(entities: list[str]) -> re.Pattern[str] | None:
    terms = sorted({entity for entity in entities if len(entity) > 2}, key=len, reverse=True)
    if not terms:
        return None
    choices = "|".join(re.escape(term) for term in terms)
    return re.compile(rf"(?<!\w)({choices})(?!\w)", flags=re.IGNORECASE)


def _linkify(text: str, pattern: re.Pattern[str] | None) -> str:
    if pattern is None:
        return text
    return pattern.sub(lambda match: f"[[{match.group(1)}]]", text)


def export_vault(
    out: Path,
    slug: str,
    title: str,
    author: str,
    units: list[ParsedUnit],
    folds: list[FoldedUnit],
    triples: list[Triple],
    skill_index: list[str],
) -> Path:
    root = out / slug
    chapters_dir = root / "01_Chapters"
    chapters_dir.mkdir(parents=True, exist_ok=True)
    terms = sorted({t.subject for t in triples} | {t.object for t in triples})
    link_pattern = _entity_pattern(terms)
    toc: dict[int, list[str]] = {}
    for unit in units:
        if unit.section not in toc.setdefault(unit.chapter, []):
            toc[unit.chapter].append(unit.section)
    blueprint = [
        f"# {title}\n\n- **Author:** {author}\n- **Slug:** `{slug}`\n- **Units:** {len(units)}\n- **Verified folds:** {sum(f.verified for f in folds)} / {len(folds)}\n\n## Topic map\n"
    ]
    blueprint.extend(
        f"- [[ch{ch}]] — sections: {', '.join(sections)}\n" for ch, sections in sorted(toc.items())
    )
    blueprint += ["\n## Skills\n"] + [
        f"- [[02_Skills/{name}/SKILL|{name}]]\n" for name in skill_index
    ]
    (root / "00_Blueprint.md").write_text("".join(blueprint), encoding="utf-8")
    by_uri = {f.uri: f for f in folds}
    for chapter in sorted({u.chapter for u in units}):
        md = [f"# Chapter {chapter}\n"]
        for unit in (u for u in units if u.chapter == chapter):
            fold = by_uri[unit.uri]
            md += [
                f"\n<!-- uri: {unit.uri} -->\n",
                f"\n## {unit.section} · {fold.topic}\n",
                f"\n> [!summary] Takeaway\n> {fold.takeaway}\n",
                f"\n**Key:** {fold.key}\n",
                "\n<details><summary>Brief (verbatim)</summary>\n\n",
            ]
            md.extend(f"- {sentence}\n" for sentence in fold.brief)
            md += [
                "\n</details>\n\n<details><summary>Full source</summary>\n\n",
                f"{_linkify(unit.full_text, link_pattern)}\n",
                "\n</details>\n",
            ]
            for code in fold.code_blocks:
                lang = "scheme" if "(" in code else ""
                md += [f"\n```{lang}\n{code}\n```\n"]
        (chapters_dir / f"ch{chapter}.md").write_text("".join(md), encoding="utf-8")
    graph = {
        "entities": sorted({entity_slug(x) for t in triples for x in (t.subject, t.object)}),
        "edges": [t.model_dump() for t in triples],
    }
    (root / "03_Graph.json").write_text(
        json.dumps(graph, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return root
