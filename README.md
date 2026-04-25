# DJI Wiki

This repository is an LLM-maintained personal wiki scaffold based on the pattern in
[`llm-wiki.md`](llm-wiki.md). The source documents stay immutable, while the LLM
maintains a structured markdown wiki in `wiki/`.

## Layout

- `raw/` stores source documents and attachments. Treat these files as read-only evidence.
- `wiki/` stores LLM-maintained pages for summaries, entities, concepts, and synthesis.
- `wiki/index.md` is the content catalog. Read it first when answering questions.
- `wiki/log.md` is the append-only activity history.
- `scripts/wiki_check.py` validates basic wiki hygiene.
- `tests/` contains regression tests for local tooling.

## Common Commands

```bash
python3 -m unittest discover -s tests
python3 scripts/wiki_check.py
```

## Workflow

1. Add a source under `raw/`.
2. Ask the agent to ingest it.
3. Review the generated or updated pages in `wiki/`.
4. Run `python3 scripts/wiki_check.py` before considering the wiki healthy.
