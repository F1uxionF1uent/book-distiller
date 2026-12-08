from pathlib import Path

from book_distiller.distill.skills import frontmatter_valid, write_candidate
from book_distiller.distill.textfold import fold_unit
from book_distiller.ingest.md_adapter import parse_markdown
from book_distiller.models import SkillCandidate


def candidate(uris, name="specific-skill"):
    return SkillCandidate(
        name=name,
        description="Trace a technical definition through source examples.",
        evidence_uris=uris,
        mechanism="Compare the author's exact definition with a second distinct application and record which claims each supports.",
        author_application="The author develops the concept with definitions and examples.",
        triggers=["When a concept appears in a new example"],
        steps=["Read the definition.", "Compare its later application."],
        boundaries=["Avoid claims beyond the cited source."],
    )


def test_accept_and_reject_v1(tmp_path: Path):
    units = parse_markdown("## 1.1 A\nFirst technical sentence.\n\nSecond technical sentence.", "b")
    folds = [fold_unit(x)[0] for x in units]
    passed, path, _ = write_candidate(candidate([u.uri for u in units]), folds, tmp_path)
    assert passed and path.name == "SKILL.md" and frontmatter_valid(path.read_text())
    rejected, path, failures = write_candidate(
        candidate([units[0].uri], "one-source"), folds, tmp_path
    )
    assert not rejected and "V1" in failures[0] and "failed_gates" in path.read_text()
