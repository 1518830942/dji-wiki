---
type: concept
status: seed
created: 2026-04-25
updated: 2026-04-25
sources:
  - llm-wiki.md
---

# LLM Wiki

An LLM wiki is a generated markdown knowledge base that sits between raw sources
and day-to-day questions. Instead of retrieving raw chunks from scratch for every
question, the LLM maintains durable pages, links, summaries, and synthesis.

The pattern has three layers:

- Raw sources remain immutable evidence.
- The wiki contains maintained summaries, concepts, entities, comparisons, and
  synthesis.
- The schema, implemented here as `AGENTS.md`, tells the agent how to maintain
  the system.

The important operating principle is that the LLM does the bookkeeping:
summarizing sources, updating related pages, adding cross-links, preserving
contradictions, and keeping the index and log current. See
[[Concepts/Persistent Synthesis]] for why this differs from ordinary RAG.

