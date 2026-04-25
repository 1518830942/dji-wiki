---
type: overview
status: seed
created: 2026-04-25
updated: 2026-04-25
sources:
  - llm-wiki.md
---

# Home

This wiki implements the [[Concepts/LLM Wiki]] pattern for a persistent,
LLM-maintained knowledge base.

The current repository starts with one seed source, `llm-wiki.md`, summarized in
[[Sources/LLM Wiki Pattern]]. Future source documents should be placed under
`raw/`, ingested through [[Workflows/Ingest]], queried through
[[Workflows/Query]], and periodically checked through [[Workflows/Lint]].

## Current Scope

- Preserve raw sources as evidence.
- Let the LLM maintain generated markdown pages under `wiki/`.
- Keep `wiki/index.md` and `wiki/log.md` current.
- Use `scripts/wiki_check.py` as a basic structural safety check.

