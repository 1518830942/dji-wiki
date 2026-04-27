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

## [2026-04-25] ingest | WPML 航线文件格式标准

将 `raw/航线文件格式标准-*` 文档 ingest 到
[[Sources/DJI Cloud API Source Pack|DJI Cloud API 来源包]]，并创建
[[Concepts/WPML Wayline Format|WPML 航线文件格式标准]]，覆盖 KMZ 包结构、
`template.kml` 模板文件、`waylines.wpml` 执行文件、`res` 资源目录、共用元素、
航点动作和高度转换注意事项。`raw/.DS_Store` 作为系统元数据未作为领域来源。
