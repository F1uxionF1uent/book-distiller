from __future__ import annotations

import json
import re
import sqlite3


def _graph_neighbors(
    conn: sqlite3.Connection, uris: list[str], hops: int = 2
) -> dict[str, list[str]]:
    if not uris:
        return {}
    placeholders = ",".join("?" for _ in uris)
    rows = conn.execute(
        f"""
      WITH RECURSIVE reach(uri, node, depth) AS (
        SELECT source_uri, subject_slug, 0 FROM edges WHERE source_uri IN ({placeholders})
        UNION
        SELECT source_uri, object_slug, 0 FROM edges WHERE source_uri IN ({placeholders})
        UNION
        SELECT r.uri, CASE WHEN e.subject_slug=r.node THEN e.object_slug ELSE e.subject_slug END, r.depth+1
          FROM reach r JOIN edges e ON e.subject_slug=r.node OR e.object_slug=r.node
         WHERE r.depth < ?
      )
      SELECT DISTINCT r.uri, e.subject_slug, e.predicate, e.object_slug, r.depth
        FROM reach r JOIN edges e ON e.subject_slug=r.node OR e.object_slug=r.node
       WHERE r.uri IN ({placeholders}) ORDER BY r.depth LIMIT 300
    """,
        [*uris, *uris, hops, *uris],
    ).fetchall()
    result: dict[str, list[str]] = {}
    for row in rows:
        names = conn.execute(
            "SELECT slug,name FROM entities WHERE slug IN (?,?)",
            (row["subject_slug"], row["object_slug"]),
        ).fetchall()
        by_slug = {n["slug"]: n["name"] for n in names}
        triple = f"{by_slug.get(row['subject_slug'], row['subject_slug'])} —{row['predicate']}→ {by_slug.get(row['object_slug'], row['object_slug'])}"
        values = result.setdefault(row["uri"], [])
        if triple not in values and len(values) < 3:
            values.append(triple)
    return result


def query(
    conn: sqlite3.Connection,
    q: str,
    budget_tokens: int = 2000,
    query_vector: list[float] | None = None,
) -> list[dict]:
    terms = re.findall(r"[\w-]+", q, flags=re.UNICODE)
    if not terms:
        return []
    match = " OR ".join('"' + term.replace('"', "") + '"' for term in terms)
    try:
        rows = conn.execute(
            "SELECT uri,full_text,takeaway,topic,key,bm25(units_fts) AS rank FROM units_fts WHERE units_fts MATCH ? ORDER BY rank LIMIT 100",
            (match,),
        ).fetchall()
    except sqlite3.OperationalError:
        rows = []
    ranked: dict[str, float] = {}
    records: dict[str, dict] = {}
    for i, row in enumerate(rows, 1):
        ranked[row["uri"]] = ranked.get(row["uri"], 0) + 1 / (60 + i)
        records[row["uri"]] = dict(row)
    if query_vector is not None:
        try:
            import sqlite_vec

            vectors = conn.execute(
                "SELECT uri, distance FROM units_vec WHERE embedding MATCH ? AND k = 100 ORDER BY distance",
                (sqlite_vec.serialize_float32(query_vector),),
            ).fetchall()
            for i, row in enumerate(vectors, 1):
                ranked[row["uri"]] = ranked.get(row["uri"], 0) + 1 / (60 + i)
        except (ImportError, sqlite3.Error):
            # Missing extension/table/vector rows preserve lexical and graph retrieval.
            pass
    # LIKE fallback keeps retrieval useful on SQLite builds without FTS5 query features.
    if not rows:
        predicates = " OR ".join(
            "full_text LIKE ? OR takeaway LIKE ? OR topic LIKE ? OR key LIKE ?" for _ in terms
        )
        params = [pat for term in terms for pat in [f"%{term}%"] * 4]
        for i, row in enumerate(
            conn.execute(
                f"SELECT uri,full_text,takeaway,topic,key,0 rank FROM units WHERE {predicates} LIMIT 100",
                params,
            ).fetchall(),
            1,
        ):
            ranked[row["uri"]] = 1 / (60 + i)
            records[row["uri"]] = dict(row)
    uri_list = list(ranked)
    graph = _graph_neighbors(conn, uri_list)
    # Graph proximity contributes its own RRF signal, without overriding lexical relevance.
    for i, uri in enumerate(uri_list, 1):
        if graph.get(uri):
            ranked[uri] += 1 / (60 + i)
    ordered = sorted(uri_list, key=lambda uri: ranked[uri], reverse=True)
    token_count = 0
    output: list[dict] = []
    for uri in ordered:
        unit = conn.execute(
            "SELECT unit_type,folded_json FROM units WHERE uri=?", (uri,)
        ).fetchone()
        if not unit:
            continue
        fold = json.loads(unit["folded_json"])
        item = {
            "uri": uri,
            "takeaway": fold["takeaway"],
            "brief": fold["brief"],
            "triples": graph.get(uri, []),
            "score": round(ranked[uri], 6),
        }
        cost = max(1, len(json.dumps(item, ensure_ascii=False)) // 4)
        if token_count + cost > budget_tokens:
            continue
        token_count += cost
        output.append(item)
    return output
