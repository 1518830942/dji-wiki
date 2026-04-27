---
type: workflow
status: seed
created: 2026-04-25
updated: 2026-04-25
sources:
  - Sources/LLM Wiki Pattern
---

# Ingest 工作流

添加来源到 [[Concepts/LLM Wiki|LLM Wiki]] 时使用本工作流。

1. 除非用户明确给出其他路径，否则将来源放入 `raw/`。
2. 阅读 `wiki/index.md` 和 `wiki/log.md` 的近期记录。
3. 阅读来源，识别值得长期保留的主张、实体、概念和待明确问题。
4. 在 `wiki/Sources/` 下创建或更新来源页。
5. 更新相关概念、实体、工作流和综合页面。
6. 将所有新增或变更页面加入 `wiki/index.md`。
7. 向 `wiki/log.md` 追加一条记录。
8. 运行 `python3 scripts/wiki_check.py`。
