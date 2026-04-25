---
type: workflow
status: seed
created: 2026-04-25
updated: 2026-04-25
sources:
  - llm-wiki.md
---

# Lint

Use this workflow to keep the [[Concepts/LLM Wiki]] healthy.

First run:

```bash
python3 scripts/wiki_check.py
```

Then inspect for qualitative issues:

- Pages with important uncited claims.
- Concepts mentioned repeatedly but lacking their own page.
- Contradictions between older and newer pages.
- Pages that should link to each other but do not.
- Source summaries that never propagated into synthesis pages.

Record lint passes and important findings in `wiki/log.md`.

