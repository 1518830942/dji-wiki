# Log

Append-only history of wiki maintenance. Entries use the format
`## [YYYY-MM-DD] type | Title` so simple tools can parse the timeline.

## [2026-04-25] ingest | Seed llm-wiki pattern

Created the initial repository scaffold, operating instructions, seed concept
pages, workflow pages, index, and validation tooling from `llm-wiki.md`.

## [2026-04-25] ingest | DJI Cloud API raw documents

Ingested the DJI Cloud API markdown documents under `raw/` into
[[Sources/DJI Cloud API Source Pack]] and synthesis pages for architecture,
protocols, thing model, product support, Pilot feature sets, safety, and release
history. Skipped `raw/README.md` and `raw/.obsidian/` because they are repository
or editor metadata rather than domain sources.
