# 日志

Wiki 维护的追加式历史。条目使用 `## [YYYY-MM-DD] type | Title` 格式，便于
简单工具解析时间线。

## [2026-04-25] ingest | 初始化 LLM Wiki 模式

根据 `llm-wiki.md` 创建初始仓库脚手架、操作说明、种子概念页、工作流页面、
索引、日志和校验工具。

## [2026-04-25] ingest | DJI Cloud API 原始文档

将 `raw/` 下的 DJI Cloud API Markdown 文档 ingest 到
[[Sources/DJI Cloud API Source Pack|DJI Cloud API 来源包]]，并创建架构、协议、
物模型、产品支持、Pilot 功能集、安全和版本发布历史等综合页面。跳过
`raw/README.md` 和 `raw/.obsidian/`，因为它们是仓库或编辑器元数据，而不是
领域来源。

## [2026-04-25] ingest | DJI 机场功能文档

将 `raw/机场功能集-*` 机场功能文档 ingest 到
[[Sources/DJI Cloud API Source Pack|DJI Cloud API 来源包]]，并创建
[[Concepts/Dock Feature Sets|机场功能集]]，覆盖机场上云、设备管理、航线任务、
指令飞行、媒体、直播、AI 目标识别、HMS、固件升级、远程日志、远程调试、
自定义飞行区和蛙跳任务。

## [2026-04-25] lint | 统一中文写作

将生成 wiki 层、索引和日志改为中文表达；保留产品名、协议名、代码标识符和
现有 wikilink 目标，避免破坏已有页面路径。

## [2026-04-25] lint | 结构与来源覆盖检查

运行 `python3 scripts/wiki_check.py` 通过。复核 `wiki/index.md`、近期日志、
现有 wikilink、`raw/` Markdown 来源与
[[Sources/DJI Cloud API Source Pack|DJI Cloud API 来源包]] 的覆盖关系；未发现
缺失索引、断链、新的未 ingest 领域来源或明显的页面间矛盾。`raw/README.md`
和 `raw/.obsidian/` 仍按既有记录视为非领域来源。

## [2026-04-25] ingest | DJI Cloud API 调试途径

将 `raw/调试途径-*` 文档 ingest 到
[[Sources/DJI Cloud API Source Pack|DJI Cloud API 来源包]]，并创建
[[Concepts/DJI Cloud API Debugging|DJI Cloud API 调试]]，覆盖 MQTTX 调试、
Pilot Webview 的 Chrome DevTools 与 vConsole 调试，以及飞行器、遥控器、
DJI Pilot 2 和机场日志导出流程。

## [2026-04-27] ingest | DJI Dock 1 MQTT API 详细参考和飞行器设备属性

将 22 个未 ingest 的 `raw/` MQTT API 文档和 Clippings 文件补充到
[[Sources/DJI Cloud API Source Pack|DJI Cloud API 来源包]]。创建
[[Concepts/DJI Dock 1 MQTT API Reference|DJI Dock 1 MQTT API 参考]]，
覆盖 Topic 体系、设备管理、组织管理、航线管理、指令飞行与 DRC、直播功能、
媒体管理、固件升级、远程日志、远程调试、配置更新、AirSense、HMS 管理、
自定义飞行区、远程解禁、ESDK/PSDK 互联互通和 PSDK 功能。创建
[[Concepts/DJI Aircraft MQTT Properties|DJI 飞行器 MQTT 设备属性]]，
汇总 M30/M30T、M3D/M3TD、M4D/M4TD 三款飞行器的设备属性定义及差异。

## [2026-04-25] ingest | WPML 航线文件格式标准

将 `raw/航线文件格式标准-*` 文档 ingest 到
[[Sources/DJI Cloud API Source Pack|DJI Cloud API 来源包]]，并创建
[[Concepts/WPML Wayline Format|WPML 航线文件格式标准]]，覆盖 KMZ 包结构、
`template.kml` 模板文件、`waylines.wpml` 执行文件、`res` 资源目录、共用元素、
航点动作和高度转换注意事项。`raw/.DS_Store` 作为系统元数据未作为领域来源。

## [2026-04-27] lint | 全面健康检查与修复

运行 `python3 scripts/wiki_check.py` 通过。人肉审查发现并修复以下问题：

- **断链修复** — [[Concepts/DJI Dock 1 MQTT API Reference|DJI Dock 1 MQTT API 参考]]
  中的 `[[#设备属性]]` 页面内链接指向不存在的标题，改为链接到
  [[Concepts/DJI Aircraft MQTT Properties|DJI 飞行器 MQTT 设备属性]]。
- **Home.md 过期** — 首页最后更新于 2026-04-25，未反映 2026-04-27 的两次
  ingest。补充了 [[Concepts/DJI Dock 1 MQTT API Reference|DJI Dock 1 MQTT API 参考]]
  和 [[Concepts/DJI Aircraft MQTT Properties|DJI 飞行器 MQTT 设备属性]] 两个页面。
- **种子文件引用清理** — `llm-wiki.md` 在 commit `be83349` 中已移除，但 6 个
  页面（Home、LLM Wiki、Persistent Synthesis、Ingest、Query、Lint）的 frontmatter
  仍指向该文件。改为引用 [[Sources/LLM Wiki Pattern|LLM Wiki 模式]] 来源页。
  [[Sources/LLM Wiki Pattern|LLM Wiki 模式]] 本身也更新了元数据，标注原始文件已移除。
- **来源追溯增强** — 为 [[Concepts/DJI Dock 1 MQTT API Reference|DJI Dock 1 MQTT API 参考]]
  和 [[Concepts/DJI Aircraft MQTT Properties|DJI 飞行器 MQTT 设备属性]] 的
  frontmatter 补充了具体的 `raw/` 来源文件路径，提高可追溯性。
- **交叉链接补充** — [[Concepts/DJI Cloud API Protocols|DJI Cloud API 协议]]
  新增指向 [[Concepts/DJI Dock 1 MQTT API Reference|DJI Dock 1 MQTT API 参考]]
  的链接；[[Concepts/DJI Cloud API Thing Model|DJI Cloud API 物模型]] 新增指向
  [[Concepts/DJI Aircraft MQTT Properties|DJI 飞行器 MQTT 设备属性]] 的链接。

未发现页面间矛盾、过时主张或需要新建概念页的孤立主题。

## [2026-04-27] ingest | DJI Dock 2 MQTT API 详细参考

将 19 个未 ingest 的 `raw/` DJI Dock 2 MQTT API 文档补充到
[[Sources/DJI Cloud API Source Pack|DJI Cloud API 来源包]]。创建
[[Concepts/DJI Dock 2 MQTT API Reference|DJI Dock 2 MQTT API 参考]]，
覆盖 Topic 体系、设备管理、组织管理、航线管理（含蛙跳任务和空中航线）、
指令飞行与 DRC、远程控制、直播功能、媒体管理、固件升级、远程日志、远程调试（含 eSIM 管理）、
配置更新、AirSense、HMS 管理、自定义飞行区、远程解禁、ESDK/PSDK 互联互通和 PSDK 功能。

更新 [[Concepts/Dock Feature Sets|机场功能集]]、[[Home|首页]]、`wiki/index.md`
和 [[Sources/DJI Cloud API Source Pack|DJI Cloud API 来源包]] 以纳入 Dock 2 内容。

## [2026-04-27] ingest | DJI Dock 3 MQTT API 详细参考

将 19 个未 ingest 的 `raw/` DJI Dock 3 MQTT API 文档补充到
[[Sources/DJI Cloud API Source Pack|DJI Cloud API 来源包]]。创建
[[Concepts/DJI Dock 3 MQTT API Reference|DJI Dock 3 MQTT API 参考]]，
覆盖 Topic 体系、设备管理（含静音模式、空中回传、保养信息等新属性）、组织管理、
航线管理（含蛙跳任务和空中航线）、指令飞行与 DRC（含避障记录上报 `obstacle_avoidance_notify`）、
远程控制、直播功能（含 FPV 舱内/舱外视角切换）、媒体管理、固件升级、远程日志、
远程调试（含 per-device eSIM/SIM 管理和一键标定 `rtk_calibration`）、
配置更新、AirSense、HMS 管理、自定义飞行区、远程解禁、ESDK/PSDK 互联互通和 PSDK 功能。

更新 [[Home|首页]]、`wiki/index.md` 和
[[Sources/DJI Cloud API Source Pack|DJI Cloud API 来源包]] 以纳入 Dock 3 内容。

## [2026-04-27] lint | Dock 3 交叉链接与涉及页面补充

运行 `python3 scripts/wiki_check.py` 通过。人肉审查完成以下补充：

- **交叉链接补充** — [[Concepts/Dock Feature Sets|机场功能集]] 新增指向
  [[Concepts/DJI Dock 3 MQTT API Reference|DJI Dock 3 MQTT API 参考]] 的链接。
- **Frontmatter 更新** — [[Concepts/Dock Feature Sets|机场功能集]] 的 `updated`
  字段更新为 2026-04-27。
- **已有页面验证** — [[Concepts/DJI Product Support|DJI 产品支持]]、
  [[Concepts/DJI Cloud API Release History|DJI Cloud API 版本发布历史]] 和
  [[Concepts/DJI Aircraft MQTT Properties|DJI 飞行器 MQTT 设备属性]] 中已有对
  Dock 3 和 M4D/M4TD 飞行器的引用，无需额外调整。

未发现断链、页面间矛盾、过时主张或需要新建概念页的孤立主题。
