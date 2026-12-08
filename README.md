# book-distiller

A local-first Python CLI that converts book source files into an Obsidian vault and searchable SQLite library. It retains source text and code separately from synthesis, records stable `book://` citations, verifies every distilled excerpt, and rejects skill candidates that lack evidence or utility.

## Install

```bash
uv sync
uv sync --extra dev
# Optional document adapters (lazy imports; weights are not downloaded by core tests)
uv sync --extra pdf
# Optional vector extension; FTS5 + recursive graph retrieval stays available without it
uv sync --extra vec
```

Python 3.11+. The core dependencies are intentionally lightweight. PDF and EPUB support are isolated behind adapters. PDF OCR is activated only when processing a PDF with `--rtl-ocr`; the adapter configures Docling `force_full_page_ocr=True` and keeps exported UTF-8 text unnormalized to protect BiDi marks. EPUB uses `ebooklib`.

## Quick start

```bash
uv run book-distiller process examples/sicp_ch1/ \
  --slug sicp --mock --out ./examples/sicp_vault_preview \
  --db ./examples/sicp_vault_preview/library.db \
  --title "Structure and Interpretation of Computer Programs" \
  --author "Harold Abelson and Gerald Jay Sussman"

uv run book-distiller query "applicative order" \
  --db ./examples/sicp_vault_preview/library.db --budget 1500
uv run book-distiller stats --db ./examples/sicp_vault_preview/library.db
```

`--mock` produces deterministic, schema-valid local folds, graph triples, and skill candidates without an API key. One deliberately weak candidate is emitted to `02_Skills/rejected/` to demonstrate the gates.

## Live API distillation

Set provider configuration via environment variables. Any OpenAI-compatible chat-completions endpoint can be used (OpenAI, compatible gateways, Gemini/OpenRouter/DeepSeek endpoints, vLLM, or Ollama).

```bash
cp .env.example .env
# Set BOOK_DISTILLER_API_KEY, BOOK_DISTILLER_BASE_URL, BOOK_DISTILLER_MODEL in .env
set -a && . ./.env && set +a
uv run book-distiller process ./examples/sicp_full/ \
  --slug sicp --out ./sicp-vault --db ./sicp-vault/library.db \
  --title "Structure and Interpretation of Computer Programs" \
  --author "Harold Abelson and Gerald Jay Sussman" --concurrency 5
```

The repository includes the complete SICP second-edition HTML text in `./examples/sicp_full/` and a small mirror-page fixture in `./examples/sicp_ch1/`. `LICENSE_ATTRIBUTION.md` in each source directory records its provenance and the book/code licenses. `--rtl-ocr` is available for PDF input. Keep keys out of committed files.

## Architecture

```mermaid
flowchart LR
  A[HTML / Markdown / TXT / PDF / EPUB] --> B[Adapters + injection filtering]
  B --> C[Stable book:// units + code preservation]
  C --> D[Mock or OpenAI-compatible provider]
  D --> E[Verifier + skill quality gates]
  E --> F[SQLite FTS5 + graph]
  E --> G[Obsidian vault]
  F --> H[Budgeted query + RRF]
```

- **Source integrity:** Text, code, sentence evidence and synthesis remain separate. Every fold is fail-closed verified; invalid model output gets one retry with verifier feedback and is then logged.
- **Retrieval:** FTS5 BM25 contributes lexical rank; recursive CTE neighbor expansion contributes graph rank. Reciprocal Rank Fusion uses `k=60`. `sqlite-vec` is an optional dependency hook; absent a loaded extension or embedding source, retrieval stays on FTS5 plus graph. No embedding model is downloaded in core mode.
- **Skills:** V1 requires evidence at two or more distinct URIs; V2 requires actionable triggers and multiple steps; V3 rejects generic mechanisms. Rejected candidates include gate failures and reasons.
- **Security:** HTML hidden content, comments, scripts, styles and visually hidden nodes are removed before extraction. LLM requests use a static system prefix followed by dynamic `<book_data uri="…">` source, treated as untrusted text.

## Cost controls

The provider sends a stable system prefix (security rules and output contract) before each per-unit dynamic source suffix. This ordering is prompt-caching ready; actual cache behavior depends on the selected provider/model. `--concurrency` bounds parallel requests, and transient HTTP failures use exponential backoff. For providers with batch APIs, `book_distiller.llm.provider.batch_export(requests, path)` writes JSONL request lines so work can be submitted offline and reconciled later. The CLI currently processes live folds synchronously at the orchestration boundary; API calls use the async client and configured semaphore.

## CLI

```text
book-distiller process <path> --slug <slug> --out <dir> [--db <path>] [--mock] [--rtl-ocr] [--concurrency 5]
book-distiller query "<question>" --db <path> [--budget 2000] [--json]
book-distiller stats --db <path>
```

Output is `<out>/<slug>/00_Blueprint.md`, `01_Chapters/`, `02_Skills/`, and `03_Graph.json`; SQLite is stored at the explicit `--db` path. Queries return source URIs with excerpts and connected triples, capped by an approximate `characters / 4` token budget.

## Development

```bash
uv sync --extra dev
uv run ruff check .
uv run pytest -v
```

## SICP attribution

The demonstration page is *Structure and Interpretation of Computer Programs*, 2nd edition, §1.1, by Harold Abelson and Gerald Jay Sussman with Julie Sussman, from the unofficial Texinfo mirror. The original book text is CC BY-SA 4.0; SICP Scheme programs carry separate GPLv3 terms. See [`examples/sicp_ch1/LICENSE_ATTRIBUTION.md`](examples/sicp_ch1/LICENSE_ATTRIBUTION.md) and the [SICP project license notice](https://sicp.sourceacademy.org/).

The MIT license in this repository applies to the book-distiller software. SICP source excerpts and code in `examples/` and the generated vault retain their upstream CC BY-SA 4.0 and GPLv3 terms; the vault includes the attribution note alongside its generated files.
