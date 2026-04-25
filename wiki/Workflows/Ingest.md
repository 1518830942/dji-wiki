---
type: workflow
status: seed
created: 2026-04-25
updated: 2026-04-25
sources:
  - llm-wiki.md
---

# Ingest

Use this workflow when adding a source to the [[Concepts/LLM Wiki]].

1. Put the source under `raw/` unless the user explicitly gives another path.
2. Read `wiki/index.md` and recent entries in `wiki/log.md`.
3. Read the source and identify durable claims, entities, concepts, and open
   questions.
4. Create or update a page under `wiki/Sources/`.
5. Update related concept, entity, workflow, and synthesis pages.
6. Add all new or changed pages to `wiki/index.md`.
7. Append an entry to `wiki/log.md`.
8. Run `python3 scripts/wiki_check.py`.

