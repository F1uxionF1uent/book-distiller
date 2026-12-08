from __future__ import annotations

import asyncio
import json
import shutil
from pathlib import Path

from book_distiller.distill.skills import write_candidate
from book_distiller.distill.verify import verify_fold
from book_distiller.export.obsidian import export_vault
from book_distiller.ingest import ingest_path
from book_distiller.llm.provider import MockLLMProvider, OpenAICompatibleProvider
from book_distiller.models import FoldedUnit, ParsedUnit, SkillCandidate
from book_distiller.storage.db import Database


def _live_candidates(
    provider: OpenAICompatibleProvider, units: list[ParsedUnit], slug: str
) -> list[SkillCandidate]:
    async def run() -> list[SkillCandidate]:
        schema = {
            "type": "object",
            "properties": {
                "skills": {"type": "array", "items": SkillCandidate.model_json_schema()}
            },
            "required": ["skills"],
        }
        excerpts = "\n".join(f"{u.uri}: {u.full_text[:900]}" for u in units if u.full_text)[:18000]
        response = await provider.complete(f"book://{slug}/skills", excerpts, schema)
        return [SkillCandidate.model_validate(item) for item in response.get("skills", [])]

    return asyncio.run(run())


async def _live_folds(
    provider: OpenAICompatibleProvider, units: list[ParsedUnit]
) -> list[tuple[FoldedUnit, list[str]]]:
    async def process_one(unit: ParsedUnit) -> tuple[FoldedUnit, list[str]]:
        fold = await provider.fold(unit)
        valid, errors = verify_fold(fold)
        if not valid:
            retry = await provider.complete(
                unit.uri,
                json.dumps(
                    {
                        "sentences": unit.sentences,
                        "full_text": unit.full_text,
                        "feedback": "Fix these verifier errors: " + "; ".join(errors),
                    }
                ),
                FoldedUnit.model_json_schema(),
            )
            retry.setdefault("uri", unit.uri)
            retry.setdefault("unit_type", unit.unit_type)
            retry.setdefault("sentences", unit.sentences)
            retry.setdefault("code_blocks", unit.code_blocks)
            fold = FoldedUnit.model_validate(retry)
            valid, errors = verify_fold(fold)
        fold.verified = valid
        return fold, errors

    return await asyncio.gather(*(process_one(unit) for unit in units))


def process_book(
    path: Path,
    slug: str,
    out: Path,
    db_path: Path,
    mock: bool = True,
    rtl_ocr: bool = False,
    concurrency: int = 5,
    title: str | None = None,
    author: str = "",
) -> tuple[Path, list[ParsedUnit], list[FoldedUnit]]:
    units = ingest_path(path, slug, rtl_ocr=rtl_ocr)
    if not units:
        raise ValueError(f"No supported book content found under {path}")
    mock_provider = MockLLMProvider()
    live_provider = OpenAICompatibleProvider(concurrency=concurrency) if not mock else None
    live_results = (
        asyncio.run(_live_folds(live_provider, units)) if live_provider is not None else None
    )
    folds: list[FoldedUnit] = []
    triples = []
    db = Database(db_path)
    db.add_book(slug, title or path.stem.replace("_", " ").title(), author, str(path.resolve()))
    for index, unit in enumerate(units):
        if mock:
            fold = mock_provider.fold(unit)
            valid, errors = verify_fold(fold)
            if not valid:
                fold, errors = mock_provider.retry_fold(unit, errors)
                fold.verified = not errors
        else:
            assert live_results is not None
            fold, errors = live_results[index]
        if errors:
            db.record_failure(unit.uri, errors)
        folds.append(fold)
        db.add_unit(slug, unit, fold)
        triples.extend(mock_provider.triples(unit))
    db.add_triples(slug, triples)
    (out / slug / "02_Skills" / "rejected").mkdir(parents=True, exist_ok=True)
    candidates = (
        mock_provider.skills(units) if mock else _live_candidates(live_provider, units, slug)
    )  # type: ignore[arg-type]
    passing: list[str] = []
    for candidate in candidates:
        passed, skill_path, failures = write_candidate(candidate, folds, out / slug)
        if passed:
            passing.append(skill_path.parent.name)
            db.add_skill(
                skill_path.parent.name,
                slug,
                candidate.description,
                "accepted",
                skill_path.read_text(encoding="utf-8"),
            )
        else:
            db.add_skill(
                skill_path.stem,
                slug,
                candidate.description,
                "rejected: " + "; ".join(failures),
                skill_path.read_text(encoding="utf-8"),
            )
    root = export_vault(
        out,
        slug,
        title or path.stem.replace("_", " ").title(),
        author,
        units,
        folds,
        triples,
        passing,
    )
    attribution = (
        path / "LICENSE_ATTRIBUTION.md"
        if path.is_dir()
        else path.with_name("LICENSE_ATTRIBUTION.md")
    )
    if attribution.is_file():
        shutil.copyfile(attribution, root / "LICENSE_ATTRIBUTION.md")
    db.close()
    return root, units, folds
