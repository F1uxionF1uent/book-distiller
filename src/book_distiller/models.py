from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

UnitType = Literal["paragraph", "exercise", "footnote", "code_block"]
Role = Literal["context", "claim", "mechanism", "evidence", "example", "limitation", "exercise"]


class ParsedUnit(BaseModel):
    uri: str
    chapter: int = 1
    section: str = "1"
    unit_type: UnitType = "paragraph"
    full_text: str
    sentences: list[str] = Field(default_factory=list)
    code_blocks: list[str] = Field(default_factory=list)
    language: str | None = None


class FoldedUnit(BaseModel):
    uri: str
    unit_type: UnitType
    role: Role = "context"
    sentences: list[str]
    evidence: list[int]
    brief: list[str]
    key: str
    takeaway: str
    topic: str
    code_blocks: list[str] = Field(default_factory=list)
    ai_generated: bool = True
    verified: bool = False


class Triple(BaseModel):
    subject: str
    predicate: str
    object: str
    source_uri: str
    confidence: float = Field(ge=0, le=1)
    qid: str | None = None


class SkillCandidate(BaseModel):
    name: str
    description: str
    evidence_uris: list[str]
    mechanism: str
    author_application: str
    triggers: list[str]
    steps: list[str]
    boundaries: list[str]
    failed_gates: list[str] = Field(default_factory=list)
    rejection_reason: str | None = None
