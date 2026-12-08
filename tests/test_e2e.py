import sqlite3
from pathlib import Path

from typer.testing import CliRunner

from book_distiller.cli import app


def test_e2e_sicp_and_farsi(tmp_path: Path):
    runner = CliRunner()
    out = tmp_path / "vault"
    db = out / "sicp" / "library.db"
    result = runner.invoke(
        app,
        [
            "process",
            "examples/sicp_full",
            "--slug",
            "sicp",
            "--mock",
            "--out",
            str(out),
            "--db",
            str(db),
            "--title",
            "Structure and Interpretation of Computer Programs",
            "--author",
            "Harold Abelson and Gerald Jay Sussman",
        ],
    )
    assert result.exit_code == 0, result.output
    assert (out / "sicp" / "00_Blueprint.md").exists()
    assert all(
        (out / "sicp" / "01_Chapters" / f"ch{chapter}.md").exists() for chapter in range(1, 6)
    )

    with sqlite3.connect(db) as conn:
        assert (
            conn.execute("SELECT COUNT(*) FROM skills WHERE status='accepted'").fetchone()[0] >= 3
        )
        assert (
            conn.execute("SELECT COUNT(*) FROM skills WHERE status LIKE 'rejected:%'").fetchone()[0]
            >= 1
        )
        assert conn.execute("SELECT COUNT(*) FROM units").fetchone()[0] > 3800
        assert (
            conn.execute("SELECT COUNT(*) FROM units WHERE unit_type='code_block'").fetchone()[0]
            > 500
        )
        assert (
            conn.execute("SELECT COUNT(*) FROM units WHERE unit_type='exercise'").fetchone()[0]
            > 100
        )
        assert (
            conn.execute("SELECT COUNT(*) FROM units WHERE unit_type='footnote'").fetchone()[0] > 0
        )
    q = runner.invoke(app, ["query", "applicative order", "--db", str(db), "--budget", "1500"])
    assert q.exit_code == 0 and "book://sicp" in q.output
    fa = tmp_path / "fa"
    result = runner.invoke(
        app,
        [
            "process",
            "tests/fixtures/sample_fa.md",
            "--slug",
            "sample-fa",
            "--mock",
            "--out",
            str(fa),
            "--db",
            str(fa / "library.db"),
        ],
    )
    assert result.exit_code == 0, result.output
    assert "ارزیابی کاربردی" in (fa / "sample-fa" / "01_Chapters" / "ch1.md").read_text()
