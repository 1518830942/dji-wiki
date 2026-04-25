---
type: workflow
status: seed
created: 2026-04-25
updated: 2026-04-25
sources:
  - llm-wiki.md
---

# Query

Use this workflow when answering questions from the wiki.

1. Read `wiki/index.md` first.
2. Open the pages most relevant to the question.
3. Synthesize the answer from wiki pages and cite the pages used.
4. If the answer is likely to be useful again, update or create a durable wiki
   page for it.
5. If pages changed, update `wiki/index.md`, append to `wiki/log.md`, and run
   `python3 scripts/wiki_check.py`.

Durable query results are part of [[Concepts/Persistent Synthesis]].

