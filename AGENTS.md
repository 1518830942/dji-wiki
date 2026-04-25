# LLM Wiki 操作说明

这些说明适用于本仓库。创建或编辑本目录下文件时必须遵守。

## 语言约定

除原始资料、代码标识符、产品名、协议名、路径和外部引用外，本仓库的维护性
文档、生成 wiki、索引、日志、工具提示和测试样例都应使用中文。新增 ingest、
query 和 lint 记录也应使用中文表达。

## 目的

从精选来源文档中维护一个持久、可复利的 Markdown wiki。LLM 拥有生成 wiki
层，必须保持其可导航、交叉链接完整且前后一致。原始来源是证据，维护 wiki
时不得改写。

## 目录约定

- `raw/`：不可变来源文档、剪藏文章、转录文本、PDF、数据和下载资产。可以向
  此目录添加新文件，但不得编辑已有来源内容，除非用户明确要求修复存储或编码
  问题。
- `wiki/`：生成的 Markdown 知识库。代理可以创建和更新这些页面。
- `wiki/index.md`：除 `index.md` 和 `log.md` 以外所有 wiki 页面的内容目录。
  页面新增、删除或发生实质变化时必须更新。
- `wiki/log.md`：追加式时间历史。每次 ingest、写回 wiki 的 query 和 lint
  都要新增一条 `## [YYYY-MM-DD] type | Title` 记录。
- `scripts/`：支持 wiki 维护的本地工具。
- `tests/`：本地工具的自动化测试。

## 页面约定

使用 Obsidian 兼容 Markdown。

每个普通 wiki 页面都应包含 YAML frontmatter：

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

内部链接使用 `[[Page Name]]` 或 `[[Folder/Page Name]]`。优先链接到已有页面；
当某个反复出现的概念、实体、来源或工作流重要到值得独立追踪时，创建新页面。

保持主张可追溯。某个陈述依赖来源时，应提到来源页或来源文件。若来源之间存在
分歧，保留矛盾，不要抹平。

## Ingest 工作流

1. 阅读 `wiki/index.md` 和 `wiki/log.md` 的近期记录。
2. 阅读 `raw/` 中的新来源，或用户指定的其他来源路径。
3. 在 `wiki/Sources/` 下创建或更新来源摘要页。
4. 更新相关概念、实体、工作流或综合页面。
5. 补充缺失的交叉链接，并确认新页面出现在 `wiki/index.md`。
6. 向 `wiki/log.md` 追加记录。
7. 运行 `python3 scripts/wiki_check.py`。

## Query 工作流

1. 阅读 `wiki/index.md`。
2. 打开最相关的页面和来源摘要。
3. 基于 wiki 回答，并明确引用页面。
4. 如果答案形成了可长期复用的综合结论，将其写入新页面或更新既有页面，然后
   更新 `wiki/index.md` 和 `wiki/log.md`。

## Lint 工作流

先运行 `python3 scripts/wiki_check.py`。然后检查脚本无法证明的问题：过时主张、
来源覆盖薄弱、缺失概念页、孤立主题，以及页面之间的矛盾。将有用发现写入
`wiki/log.md`。
