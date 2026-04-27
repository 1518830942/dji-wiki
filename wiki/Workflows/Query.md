---
type: workflow
status: seed
created: 2026-04-25
updated: 2026-04-25
sources:
  - Sources/LLM Wiki Pattern
---

# Query 工作流

从 wiki 回答问题时使用本工作流。

1. 先阅读 `wiki/index.md`。
2. 打开与问题最相关的页面。
3. 从 wiki 页面综合答案，并引用使用过的页面。
4. 如果答案未来可能继续有用，则更新或创建一个持久 wiki 页面。
5. 如果页面发生变化，更新 `wiki/index.md`，追加 `wiki/log.md`，并运行
   `python3 scripts/wiki_check.py`。

持久化的查询结果属于 [[Concepts/Persistent Synthesis|持久综合]]。
