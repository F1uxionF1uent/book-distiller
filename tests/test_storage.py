import json
from pathlib import Path

from book_distiller.distill.textfold import fold_unit
from book_distiller.distill.wikigraph import extract_triples
from book_distiller.ingest.md_adapter import parse_markdown
from book_distiller.storage.db import Database
from book_distiller.storage.search import query


def test_wal_fts_graph_and_budget(tmp_path: Path):
    db = Database(tmp_path / "lib.db")
    assert db.conn.execute("PRAGMA journal_mode").fetchone()[0].lower() == "wal"
    assert db.add_embedding("missing", [0.0, 0.0]) is False
    db.add_book("b", "Book", "Author", "src")
    units = parse_markdown(
        "Applicative order evaluates the operator and operands.\n\n```scheme\n(+ 1 2)\n```\n\nApplicative order gives a value.",
        "b",
    )
    for unit in units:
        fold, _ = fold_unit(unit)
        db.add_unit("b", unit, fold)
        db.add_triples("b", extract_triples(unit))
    results = query(db.conn, "applicative order", 100)
    assert results and "Applicative" in results[0]["takeaway"]
    assert sum(len(json.dumps(x, ensure_ascii=False)) // 4 for x in results) <= 100
    assert db.conn.execute("SELECT COUNT(*) FROM units_fts").fetchone()[0] == len(units)
    db.close()
