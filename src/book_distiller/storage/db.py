from __future__ import annotations

import json
import os
import sqlite3
from pathlib import Path


class Database:
    def __init__(self, path: Path | str) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(self.path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA journal_mode=WAL")
        self.conn.execute("PRAGMA foreign_keys=ON")
        self.vector_enabled = False
        if os.getenv("BOOK_DISTILLER_EMBEDDINGS", "").lower() in {"1", "true", "yes"}:
            try:
                import sqlite_vec

                sqlite_vec.load(self.conn)
                dimensions = int(os.getenv("BOOK_DISTILLER_VECTOR_DIMS", "384"))
                self.conn.execute(
                    f"CREATE VIRTUAL TABLE IF NOT EXISTS units_vec USING vec0(uri TEXT PRIMARY KEY, embedding FLOAT[{dimensions}])"
                )
                self.vector_enabled = True
            except (ImportError, sqlite3.Error, ValueError):
                self.vector_enabled = False
        self._schema()

    def _schema(self) -> None:
        self.conn.executescript("""
        CREATE TABLE IF NOT EXISTS books(slug TEXT PRIMARY KEY, title TEXT NOT NULL, author TEXT NOT NULL DEFAULT '', source_path TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS units(uri TEXT PRIMARY KEY, book_slug TEXT NOT NULL REFERENCES books(slug) ON DELETE CASCADE, chapter INTEGER NOT NULL, section TEXT NOT NULL, unit_type TEXT NOT NULL, role TEXT NOT NULL, full_text TEXT NOT NULL, folded_json TEXT NOT NULL, verified INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS entities(slug TEXT PRIMARY KEY, name TEXT NOT NULL, qid TEXT, book_slug TEXT NOT NULL REFERENCES books(slug) ON DELETE CASCADE);
        CREATE TABLE IF NOT EXISTS edges(id INTEGER PRIMARY KEY, subject_slug TEXT NOT NULL, predicate TEXT NOT NULL, object_slug TEXT NOT NULL, source_uri TEXT NOT NULL REFERENCES units(uri) ON DELETE CASCADE, book_slug TEXT NOT NULL REFERENCES books(slug) ON DELETE CASCADE);
        CREATE TABLE IF NOT EXISTS skills(name TEXT PRIMARY KEY, book_slug TEXT NOT NULL REFERENCES books(slug) ON DELETE CASCADE, description TEXT NOT NULL, status TEXT NOT NULL, content_md TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS verification_failures(id INTEGER PRIMARY KEY, uri TEXT NOT NULL, errors TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
        CREATE VIRTUAL TABLE IF NOT EXISTS units_fts USING fts5(uri UNINDEXED, full_text, takeaway, topic, key, tokenize='unicode61');
        """)
        self.conn.commit()

    def close(self) -> None:
        self.conn.close()

    def add_book(self, slug: str, title: str, author: str, source_path: str) -> None:
        self.conn.execute(
            "INSERT OR REPLACE INTO books(slug,title,author,source_path) VALUES(?,?,?,?)",
            (slug, title, author, source_path),
        )
        self.conn.commit()

    def add_unit(self, slug: str, unit, fold) -> None:
        self.conn.execute(
            "INSERT OR REPLACE INTO units VALUES(?,?,?,?,?,?,?,?,?)",
            (
                unit.uri,
                slug,
                unit.chapter,
                unit.section,
                unit.unit_type,
                fold.role,
                unit.full_text,
                fold.model_dump_json(),
                int(fold.verified),
            ),
        )
        self.conn.execute("DELETE FROM units_fts WHERE uri=?", (unit.uri,))
        self.conn.execute(
            "INSERT INTO units_fts(uri,full_text,takeaway,topic,key) VALUES(?,?,?,?,?)",
            (unit.uri, unit.full_text, fold.takeaway, fold.topic, fold.key),
        )
        self.conn.commit()

    def add_triples(self, slug: str, triples) -> None:
        for triple in triples:
            from book_distiller.distill.wikigraph import entity_slug

            subject, object_ = entity_slug(triple.subject), entity_slug(triple.object)
            for s, name in [(subject, triple.subject), (object_, triple.object)]:
                self.conn.execute(
                    "INSERT OR IGNORE INTO entities(slug,name,qid,book_slug) VALUES(?,?,?,?)",
                    (s, name, triple.qid, slug),
                )
            self.conn.execute(
                "INSERT INTO edges(subject_slug,predicate,object_slug,source_uri,book_slug) VALUES(?,?,?,?,?)",
                (subject, triple.predicate, object_, triple.source_uri, slug),
            )
        self.conn.commit()

    def add_skill(self, name: str, slug: str, description: str, status: str, content: str) -> None:
        self.conn.execute(
            "INSERT OR REPLACE INTO skills VALUES(?,?,?,?,?)",
            (name, slug, description, status, content),
        )
        self.conn.commit()

    def add_embedding(self, uri: str, vector: list[float]) -> bool:
        if not self.vector_enabled:
            return False
        import sqlite_vec

        self.conn.execute(
            "INSERT OR REPLACE INTO units_vec(uri,embedding) VALUES(?,?)",
            (uri, sqlite_vec.serialize_float32(vector)),
        )
        self.conn.commit()
        return True

    def record_failure(self, uri: str, errors: list[str]) -> None:
        self.conn.execute(
            "INSERT INTO verification_failures(uri,errors) VALUES(?,?)", (uri, json.dumps(errors))
        )
        self.conn.commit()
