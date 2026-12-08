from book_distiller.distill.verify import verify_fold
from book_distiller.models import FoldedUnit


def valid(**kwargs):
    data = dict(
        uri="book://b/ch1/sec1.1/p1",
        unit_type="paragraph",
        role="claim",
        sentences=["Evaluation applies a procedure.", "The result follows."],
        evidence=[1],
        brief=["Evaluation applies a procedure."],
        key="Evaluation applies a procedure. The result follows.",
        takeaway="Evaluation applies a procedure.",
        topic="Evaluation applies",
    )
    data.update(kwargs)
    return FoldedUnit(**data)


def test_valid_fold():
    assert verify_fold(valid())[0]


def test_out_of_range_evidence_fails_closed():
    ok, errors = verify_fold(valid(evidence=[3]))
    assert not ok and "outside" in errors[0]


def test_mismatched_verbatim_fails():
    assert not verify_fold(valid(brief=["paraphrase"]))[0]


def test_topic_must_be_in_takeaway():
    assert not verify_fold(valid(topic="missing phrase"))[0]
