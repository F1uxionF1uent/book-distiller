from __future__ import annotations

import json
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from book_distiller import __version__
from book_distiller.pipeline import process_book
from book_distiller.storage.db import Database
from book_distiller.storage.search import query

app = typer.Typer(help="Distill books into verifiable local knowledge.", no_args_is_help=True)
console = Console()


@app.command()
def process(
    path: Path = typer.Argument(..., exists=True, readable=True),
    slug: str = typer.Option(..., help="Stable URL-safe book identifier."),
    out: Path = typer.Option(Path("./distilled"), help="Obsidian vault output directory."),
    db: Path | None = typer.Option(
        None, help="SQLite database path (defaults to <out>/<slug>/library.db)."
    ),
    mock: bool = typer.Option(False, help="Use deterministic local outputs; no API calls."),
    rtl_ocr: bool = typer.Option(False, "--rtl-ocr", help="Force full-page OCR for RTL PDFs."),
    concurrency: int = typer.Option(5, min=1, max=64),
    title: str | None = typer.Option(None),
    author: str = typer.Option(""),
) -> None:
    db_path = db or out / slug / "library.db"
    try:
        root, units, folds = process_book(
            path, slug, out, db_path, mock, rtl_ocr, concurrency, title, author
        )
    except Exception as exc:
        console.print(f"[red]Processing failed:[/red] {exc}")
        raise typer.Exit(1) from exc
    console.print(
        f"[green]Distilled[/green] {len(units)} units; {sum(f.verified for f in folds)} verified folds."
    )
    console.print(f"Vault: {root.resolve()}\nDatabase: {db_path.resolve()}")


@app.command("query")
def query_cmd(
    question: str = typer.Argument(..., metavar="QUESTION"),
    db: Path = typer.Option(..., exists=True, readable=True),
    budget: int = typer.Option(2000, min=1),
    json_output: bool = typer.Option(False, "--json"),
) -> None:
    database = Database(db)
    results = query(database.conn, question, budget)
    database.close()
    if json_output:
        console.print_json(json.dumps(results, ensure_ascii=False))
        return
    if not results:
        console.print("No matching source units.")
        return
    for item in results:
        console.print(f"[bold cyan]{item['uri']}[/bold cyan] · {item['score']}")
        console.print(f"[bold]Takeaway:[/bold] {item['takeaway']}")
        for quote in item["brief"]:
            console.print(f"  > {quote}")
        if item["triples"]:
            console.print("  [dim]Graph: " + "; ".join(item["triples"]) + "[/dim]")
        console.print()


@app.command()
def stats(db: Path = typer.Option(..., exists=True, readable=True)) -> None:
    database = Database(db)
    conn = database.conn
    table = Table(title=f"book-distiller {__version__} · library stats")
    table.add_column("Metric")
    table.add_column("Count", justify="right")
    for name in ["books", "units", "entities", "edges", "skills", "verification_failures"]:
        count = conn.execute(f"SELECT COUNT(*) FROM {name}").fetchone()[0]
        table.add_row(name, str(count))
    console.print(table)
    database.close()


if __name__ == "__main__":
    app()
