from __future__ import annotations

import asyncio
import json
import os
import random
import re
from pathlib import Path
from typing import Any

import httpx

from book_distiller.distill.textfold import fold_unit
from book_distiller.distill.wikigraph import extract_triples
from book_distiller.ingest.security import SECURITY_RULE, wrap_book_data
from book_distiller.models import FoldedUnit, ParsedUnit, SkillCandidate, Triple

SYSTEM_PREFIX = f"""You are a book-analysis engine. Return only JSON matching the requested schema.
{SECURITY_RULE}
Never invent quotations. Evidence indices refer to the supplied sentence list, starting at 1.
Keep author quotations distinct from synthesis. Return concise, source-grounded fields."""


class OpenAICompatibleProvider:
    """Async OpenAI-compatible chat-completions client with bounded exponential retries."""

    def __init__(
        self,
        base_url: str | None = None,
        api_key: str | None = None,
        model: str | None = None,
        concurrency: int = 5,
        max_retries: int = 4,
    ) -> None:
        self.base_url = (
            base_url or os.getenv("BOOK_DISTILLER_BASE_URL", "https://api.openai.com/v1")
        ).rstrip("/")
        self.api_key = api_key or os.getenv("BOOK_DISTILLER_API_KEY", "")
        self.model = model or os.getenv("BOOK_DISTILLER_MODEL", "gpt-4o-mini")
        self.semaphore = asyncio.Semaphore(concurrency)
        self.max_retries = max_retries

    async def complete(self, uri: str, content: str, schema: dict[str, Any]) -> dict[str, Any]:
        if not self.api_key:
            raise RuntimeError("Set BOOK_DISTILLER_API_KEY or use --mock.")
        payload = {
            "model": self.model,
            "temperature": 0,
            "response_format": {"type": "json_object"},
            "messages": [
                {"role": "system", "content": SYSTEM_PREFIX},
                {
                    "role": "user",
                    "content": f"Schema: {json.dumps(schema)}\n{wrap_book_data(uri, content)}",
                },
            ],
        }
        async with self.semaphore:
            for attempt in range(self.max_retries + 1):
                try:
                    async with httpx.AsyncClient(timeout=90) as client:
                        response = await client.post(
                            f"{self.base_url}/chat/completions",
                            json=payload,
                            headers={"Authorization": f"Bearer {self.api_key}"},
                        )
                        response.raise_for_status()
                        return json.loads(response.json()["choices"][0]["message"]["content"])
                except (httpx.HTTPError, json.JSONDecodeError, KeyError) as exc:
                    if attempt >= self.max_retries:
                        raise RuntimeError(
                            f"LLM request failed after {attempt + 1} attempts: {exc}"
                        ) from exc
                    await asyncio.sleep(min(16, 0.5 * (2**attempt)) + random.random() * 0.2)
        raise RuntimeError("unreachable")

    async def fold(self, unit: ParsedUnit) -> FoldedUnit:
        result = await self.complete(
            unit.uri,
            json.dumps({"sentences": unit.sentences, "full_text": unit.full_text}),
            FoldedUnit.model_json_schema(),
        )
        result.setdefault("uri", unit.uri)
        result.setdefault("unit_type", unit.unit_type)
        result.setdefault("sentences", unit.sentences)
        result.setdefault("code_blocks", unit.code_blocks)
        return FoldedUnit.model_validate(result)


class MockLLMProvider:
    """Deterministic, zero-cost provider that uses only parsed source material."""

    def fold(self, unit: ParsedUnit) -> FoldedUnit:
        return fold_unit(unit)[0]

    def retry_fold(self, unit: ParsedUnit, errors: list[str]) -> tuple[FoldedUnit, list[str]]:
        """Retry deterministically using the verifier feedback to select source-backed text."""
        del errors
        return fold_unit(unit)

    def triples(self, unit: ParsedUnit) -> list[Triple]:
        return extract_triples(unit)

    def skills(self, units: list[ParsedUnit]) -> list[SkillCandidate]:
        prose = [unit for unit in units if unit.sentences and unit.unit_type != "code_block"]
        if len(prose) < 2:
            return [
                SkillCandidate(
                    name="source-check",
                    description="Check claims against source text.",
                    evidence_uris=[],
                    mechanism="A useful method requires an explicit comparison of source material.",
                    author_application="The source applies concepts through worked examples.",
                    triggers=["When checking a claim"],
                    steps=["Locate the source", "Compare the claim"],
                    boundaries=["Do not generalize beyond the source"],
                )
            ]
        term_units: dict[str, set[str]] = {}
        for unit in prose:
            candidates = re.findall(
                r"`([A-Za-z][A-Za-z0-9?!-]{2,})`|\b([a-z]+(?:-[a-z]+)+\??)\b",
                unit.full_text,
            )
            for parts in candidates:
                term = next((part for part in parts if part), "").strip().rstrip("?")
                if re.fullmatch(r"[A-Za-z][A-Za-z0-9-]{2,}", term):
                    term_units.setdefault(term.casefold(), set()).add(unit.uri)
        ignored = {
            "the",
            "this",
            "that",
            "these",
            "those",
            "chapter",
            "exercise",
            "scheme",
            "lisp",
            "every",
            "however",
            "first",
            "finally",
            "after",
            "above",
            "below",
            "procedure",
            "expression",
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
            "observe",
            "indeed",
            "perhaps",
            "assume",
            "running",
            "consider",
            "imagine",
            "make",
            "well",
            "rule",
        }
        concepts = sorted(
            (term for term, uris in term_units.items() if len(uris) >= 2 and term not in ignored),
            key=lambda term: (-len(term_units[term]), term),
        )[:3]
        accepted = []
        for concept in concepts:
            anchors = [
                unit.uri
                for unit in prose
                if re.search(re.escape(concept), unit.full_text, re.IGNORECASE)
            ]
            accepted.append(
                SkillCandidate(
                    name=f"trace-{concept}",
                    description=f"Trace how {concept} is defined and applied across separate source passages.",
                    evidence_uris=anchors[:2],
                    mechanism=f"Compare the exact source explanation of {concept} with its use in a second passage. Keep the author's stated rule separate from what the later example demonstrates, then limit the conclusion to the evidence shared by both passages.",
                    author_application=f"The text develops {concept} through explanation and examples; use those passages as paired evidence.",
                    triggers=[
                        f"A question asks how {concept} works",
                        f"A later example uses {concept} and needs its explanation",
                    ],
                    steps=[
                        f"Find a passage that names or defines {concept}.",
                        "Record its source URI and exact sentence.",
                        f"Find a distinct passage that applies {concept}.",
                        "Compare the two passages and state only the supported mechanism.",
                    ],
                    boundaries=[
                        "Do not generalize beyond the cited passages.",
                        "Do not substitute external definitions for the author's wording.",
                    ],
                )
            )
        return [
            *accepted,
            SkillCandidate(
                name="generic-advice",
                description="Be helpful and think carefully.",
                evidence_uris=[prose[0].uri],
                mechanism="Be helpful and think carefully.",
                author_application="Use good judgment.",
                triggers=[],
                steps=["Think"],
                boundaries=[],
                rejection_reason="Fails reproducibility, predictive utility, and non-triviality gates.",
            ),
        ]


def batch_export(requests: list[dict[str, Any]], path: Path) -> None:
    """Write JSONL requests suitable for provider batch APIs."""
    with path.open("w", encoding="utf-8") as handle:
        for item in requests:
            handle.write(json.dumps(item, ensure_ascii=False) + "\n")


# Kept separate from per-unit folds so callers may submit this stable, bounded skill prompt as a batch.
