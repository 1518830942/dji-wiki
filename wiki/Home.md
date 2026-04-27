---
type: overview
status: seed
created: 2026-04-25
updated: 2026-04-27
sources:
  - Sources/LLM Wiki Pattern
  - Sources/DJI Cloud API Source Pack
---

# 首页

本 wiki 实现 [[Concepts/LLM Wiki|LLM Wiki]] 模式，用于维护一个持久的、
由 LLM 生成和更新的知识库。

当前领域重点是 [[Concepts/DJI Cloud API|DJI Cloud API]]，资料来自 `raw/`
目录下的 DJI Cloud API Markdown 文档。该批来源汇总在
[[Sources/DJI Cloud API Source Pack|DJI Cloud API 来源包]]，核心综合页面包括
[[Concepts/DJI Cloud API Architecture|DJI Cloud API 架构]]、
[[Concepts/DJI Cloud API Protocols|DJI Cloud API 协议]]、
[[Concepts/Pilot Feature Sets|Pilot 功能集]]、
[[Concepts/Dock Feature Sets|机场功能集]]、
[[Concepts/WPML Wayline Format|WPML 航线文件格式标准]]、
[[Concepts/DJI Cloud API Debugging|DJI Cloud API 调试]]、
[[Concepts/DJI Cloud API Thing Model|DJI Cloud API 物模型]]、
[[Concepts/DJI Product Support|DJI 产品支持]] 和
[[Concepts/DJI Cloud API Release History|DJI Cloud API 版本发布历史]]、
[[Concepts/DJI Dock 1 MQTT API Reference|DJI Dock 1 MQTT API 参考]]、
[[Concepts/DJI Dock 2 MQTT API Reference|DJI Dock 2 MQTT API 参考]]、
[[Concepts/DJI Dock 3 MQTT API Reference|DJI Dock 3 MQTT API 参考]] 和
[[Concepts/DJI Aircraft MQTT Properties|DJI 飞行器 MQTT 设备属性]]。

## 当前范围

- 将原始资料作为证据保留。
- 由 LLM 维护 `wiki/` 下的生成 Markdown 页面。
- 保持 `wiki/index.md` 和 `wiki/log.md` 最新。
- 使用 `scripts/wiki_check.py` 做基础结构校验。
