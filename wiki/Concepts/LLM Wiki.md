---
type: concept
status: seed
created: 2026-04-25
updated: 2026-04-25
sources:
  - Sources/LLM Wiki Pattern
---

# LLM Wiki

LLM Wiki 是位于原始资料和日常问答之间的、由 LLM 维护的 Markdown 知识库。
它不是每次回答问题都从零检索原始片段，而是由 LLM 持续维护页面、链接、摘要
和综合结论。

这个模式有三层：

- 原始资料保持为不可变证据。
- Wiki 保存维护后的摘要、概念、实体、对比和综合。
- 本仓库用 `AGENTS.md` 表达维护规则，告诉代理如何维护系统。

重要原则是让 LLM 承担知识库 bookkeeping：总结来源、更新相关页面、增加交叉
链接、保留矛盾，并保持索引和日志最新。它与普通 RAG 的区别见
[[Concepts/Persistent Synthesis|持久综合]]。
