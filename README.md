# DJI Wiki

一个由 LLM 维护的个人知识库，围绕 DJI 云 API（机场上云 MQTT API、Pilot 与
机场功能集、WPML 航线文件格式标准、基本概念与调试途径等）整理精选来源文档，
并生成结构化、可导航、交叉链接完整且前后一致的 Markdown wiki。

该仓库遵循 [`AGENTS.md`](AGENTS.md) 中的 LLM Wiki 模式：原始来源作为只读证据
保存在 `raw/`，LLM 在 `wiki/` 下维护摘要、概念、实体与综合页面。

## 目录结构

- `raw/`：不可变来源文档与附件。视作只读证据，不得改写。
- `wiki/`：LLM 维护的生成页面（摘要、概念、实体、综合）。
- `wiki/index.md`：内容目录，回答问题前先阅读。
- `wiki/log.md`：追加式活动历史。
- `scripts/wiki_check.py`：基础 wiki 结构校验工具。
- `tests/`：本地工具的回归测试。

## 常用命令

```bash
python3 -m unittest discover -s tests
python3 scripts/wiki_check.py
```

## 工作流

1. 在 `raw/` 下添加来源。
2. 让 agent 执行 ingest。
3. 检查 `wiki/` 中生成或更新的页面。
4. 运行 `python3 scripts/wiki_check.py` 确认 wiki 健康后再提交。
