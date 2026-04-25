---
type: concept
status: seed
created: 2026-04-25
updated: 2026-04-25
sources:
  - llm-wiki.md
---

# Persistent Synthesis

Persistent synthesis means useful understanding is written back into the wiki
instead of disappearing into chat history. A source ingest, comparison, or answer
can become a durable page that future work starts from.

This is the main difference between the [[Concepts/LLM Wiki]] pattern and a
basic retrieval workflow. Retrieval finds relevant fragments at query time.
Persistent synthesis integrates the fragments once, records the connections, and
keeps the result current as new sources arrive.

Healthy persistent synthesis should:

- Make cross-references explicit.
- Flag contradictions rather than hiding them.
- Preserve source traceability.
- Turn durable answers into pages when they will be useful again.

