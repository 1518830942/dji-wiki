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

The current domain focus is [[Concepts/DJI Cloud API]], seeded from the DJI
Cloud API markdown documents under `raw/`. The source batch is summarized in
[[Sources/DJI Cloud API Source Pack]], with core synthesis pages for
[[Concepts/DJI Cloud API Architecture]], [[Concepts/DJI Cloud API Protocols]],
[[Concepts/Pilot Feature Sets]], [[Concepts/DJI Cloud API Thing Model]],
[[Concepts/DJI Product Support]], and [[Concepts/DJI Cloud API Release History]].

## Current Scope

- Preserve raw sources as evidence.
- Let the LLM maintain generated markdown pages under `wiki/`.
- Keep `wiki/index.md` and `wiki/log.md` current.
- Use `scripts/wiki_check.py` as a basic structural safety check.
