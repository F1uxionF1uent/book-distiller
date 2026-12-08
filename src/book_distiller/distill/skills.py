from __future__ import annotations

import re
from pathlib import Path

import yaml

from book_distiller.models import FoldedUnit, SkillCandidate

REQUIRED_SECTIONS = [
    "R — Source Evidence",
    "I — Mechanism",
    "A1 — Author's Application",
    "A2 — Activation Triggers",
    "E — Executable Steps & Done Criteria",
    "B — Boundaries & Blind Spots",
]


def validate_candidate(
    candidate: SkillCandidate, folds: list[FoldedUnit]
) -> tuple[bool, list[str]]:
    gates = list(candidate.failed_gates)
    uris = {f.uri for f in folds}
    evidence = set(candidate.evidence_uris)
    if len(evidence & uris) < 2:
        gates.append("V1: evidence must span at least two distinct source URIs")
    if not candidate.steps or len(candidate.steps) < 2 or not candidate.triggers:
        gates.append("V2: candidate needs actionable triggers and executable steps")
    if len(candidate.mechanism.strip()) < 50 or re.search(
        r"(?i)be helpful|use good judgment|think carefully", candidate.mechanism
    ):
        gates.append("V3: mechanism is generic or not sufficiently specific")
    return not gates, gates


def render_skill(candidate: SkillCandidate, folds: list[FoldedUnit]) -> str:
    safe_name = re.sub(r"[^a-z0-9-]+", "-", candidate.name.lower()).strip("-")
    evidence_lines = []
    for fold in folds:
        if fold.uri in candidate.evidence_uris:
            for quote in fold.brief[:1]:
                evidence_lines.append(f"> {quote}\n> — `{fold.uri}`")
    body = [f"---\nname: {safe_name[:64]}\ndescription: {candidate.description[:1024]}\n---\n"]
    body += [f"## {REQUIRED_SECTIONS[0]}\n", "\n\n".join(evidence_lines) or "No source evidence.\n"]
    body += [
        f"\n## {REQUIRED_SECTIONS[1]}\n\n{candidate.mechanism}\n",
        f"\n## {REQUIRED_SECTIONS[2]}\n\n{candidate.author_application}\n",
        f"\n## {REQUIRED_SECTIONS[3]}\n\n" + "\n".join(f"- {x}" for x in candidate.triggers) + "\n",
        f"\n## {REQUIRED_SECTIONS[4]}\n\n"
        + "\n".join(f"{i}. {x}" for i, x in enumerate(candidate.steps, 1))
        + "\n\nDone when: each step's output can be checked against the stated source evidence.\n",
        f"\n## {REQUIRED_SECTIONS[5]}\n\n"
        + "\n".join(f"- {x}" for x in candidate.boundaries)
        + "\n",
    ]
    return "".join(body)


def frontmatter_valid(text: str) -> bool:
    if not text.startswith("---\n"):
        return False
    try:
        _, raw, body = text.split("---", 2)
        meta = yaml.safe_load(raw)
    except (ValueError, yaml.YAMLError):
        return False
    name = meta.get("name", "") if isinstance(meta, dict) else ""
    return (
        bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name))
        and len(name) <= 64
        and len(meta.get("description", "")) <= 1024
        and all(f"## {s}" in body for s in REQUIRED_SECTIONS)
        and len(body.splitlines()) < 500
    )


def write_candidate(
    candidate: SkillCandidate, folds: list[FoldedUnit], out: Path
) -> tuple[bool, Path, list[str]]:
    passed, failures = validate_candidate(candidate, folds)
    if passed:
        content = render_skill(candidate, folds)
        name = yaml.safe_load(content.split("---", 2)[1]).get("name", "skill")
        path = out / "02_Skills" / name / "SKILL.md"
    else:
        name = re.sub(r"[^a-z0-9-]+", "-", candidate.name.lower()).strip("-") or "rejected-skill"
        path = out / "02_Skills" / "rejected" / f"{name}.md"
        content = f"# Rejected candidate: {candidate.name}\n\n**failed_gates:** {', '.join(failures)}\n\n**reason:** {candidate.rejection_reason or '; '.join(failures)}\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return passed, path, failures
