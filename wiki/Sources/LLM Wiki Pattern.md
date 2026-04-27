---
type: source
status: seed
created: 2026-04-25
updated: 2026-04-27
original_source: llm-wiki.md (已移除，内容已完整收录于本页)
---

# LLM Wiki 模式

本页总结种子来源 `llm-wiki.md`。该来源描述了用 LLM 代理构建个人知识库的
模式。

## 关键点

- 由 LLM 维护的 wiki 可以跨来源积累知识，而不是每次问题都重新综合。
- 系统将不可变原始资料与生成 wiki 页面分离。
- `index.md` 是内容地图，`log.md` 是按时间记录的维护历史。
- 核心操作是 ingest、query 和 lint。
- 随着 wiki 增长，可加入搜索和验证工具提升维护质量。

## 链接

- 核心概念：[[Concepts/LLM Wiki|LLM Wiki]]
- 复利机制：[[Concepts/Persistent Synthesis|持久综合]]
- 来源 ingest：[[Workflows/Ingest|Ingest 工作流]]
- Wiki 查询：[[Workflows/Query|Query 工作流]]
- Wiki 健康检查：[[Workflows/Lint|Lint 工作流]]
