# LLM Wiki Operating Instructions

These instructions govern this repository. Follow them when creating or editing
files under this directory.

## Purpose

Maintain a persistent, compounding markdown wiki from curated source documents.
The LLM owns the generated wiki layer and must keep it navigable, cross-linked,
and consistent. Raw sources are evidence and must not be rewritten during wiki
maintenance.

## Directory Contract

- `raw/`: immutable source documents, clipped articles, transcripts, PDFs, data,
  and downloaded assets. Add new files here, but do not edit existing source
  content except to fix storage or encoding problems explicitly requested by the
  user.
- `wiki/`: generated markdown knowledge base. The agent may create and update
  these pages.
- `wiki/index.md`: content-oriented catalog of every wiki page except
  `index.md` and `log.md`. Update it whenever pages are added, removed, or
  materially changed.
- `wiki/log.md`: append-only chronological history. Every ingest, query filed
  back into the wiki, and lint pass gets a new `## [YYYY-MM-DD] type | Title`
  entry.
- `scripts/`: local tools that support wiki maintenance.
- `tests/`: automated tests for local tools.

## Page Conventions

Use Obsidian-compatible markdown.

Every normal wiki page should include YAML frontmatter:

```yaml
---
type: concept
status: seed
created: YYYY-MM-DD
updated: YYYY-MM-DD
sources:
  - source-id
---
```

Use `[[Page Name]]` or `[[Folder/Page Name]]` for internal links. Prefer links
to existing pages, and create a page when a recurring concept, entity, source,
or workflow becomes important enough to track independently.

Keep claims traceable. When a statement depends on a source, mention the source
page or source file. If sources disagree, keep the contradiction visible instead
of smoothing it away.

## Ingest Workflow

1. Read `wiki/index.md` and recent entries in `wiki/log.md`.
2. Read the new source from `raw/` or another user-specified source path.
3. Create or update a source summary page under `wiki/Sources/`.
4. Update relevant concept, entity, workflow, or synthesis pages.
5. Add missing cross-links and make sure new pages appear in `wiki/index.md`.
6. Append a log entry to `wiki/log.md`.
7. Run `python3 scripts/wiki_check.py`.

## Query Workflow

1. Read `wiki/index.md`.
2. Open the most relevant pages and source summaries.
3. Answer from the wiki with explicit page references.
4. If the answer creates durable synthesis, file it as a new or updated wiki
   page, then update `wiki/index.md` and `wiki/log.md`.

## Lint Workflow

Run `python3 scripts/wiki_check.py` first. Then inspect for issues the script
cannot prove: stale claims, weak source coverage, missing concept pages,
orphaned topics, and contradictions between pages. File useful findings in
`wiki/log.md`.

