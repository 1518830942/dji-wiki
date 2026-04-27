---
type: workflow
status: seed
created: 2026-04-25
updated: 2026-04-25
sources:
  - Sources/LLM Wiki Pattern
---

# Lint 工作流

使用本工作流保持 [[Concepts/LLM Wiki|LLM Wiki]] 健康。

先运行：

```bash
python3 scripts/wiki_check.py
```

然后检查脚本无法证明的定性问题：

- 重要主张缺少来源支撑的页面。
- 反复出现但尚未拥有独立页面的概念。
- 新旧页面之间的矛盾。
- 应互相链接但尚未链接的页面。
- 来源摘要没有传播到综合页面。

将 lint 通过记录和重要发现写入 `wiki/log.md`。
