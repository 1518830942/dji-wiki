---
type: source
status: seed
created: 2026-04-25
updated: 2026-04-25
source_path: llm-wiki.md
---

# LLM Wiki Pattern

This page summarizes the seed source `llm-wiki.md`, which describes a pattern
for building personal knowledge bases with LLM agents.

## Key Points

- A wiki maintained by an LLM can accumulate knowledge across sources instead of
  recomputing synthesis on every question.
- The system separates immutable raw sources from generated wiki pages.
- `index.md` is the content map, while `log.md` is the chronological activity
  record.
- Core operations are ingest, query, and lint.
- Optional tools can improve search and validation as the wiki grows.

## Links

- Core concept: [[Concepts/LLM Wiki]]
- Compounding mechanism: [[Concepts/Persistent Synthesis]]
- Source ingestion: [[Workflows/Ingest]]
- Wiki querying: [[Workflows/Query]]
- Wiki health checks: [[Workflows/Lint]]

