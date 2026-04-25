---
type: concept
status: active
created: 2026-04-25
updated: 2026-04-25
sources:
  - raw/调试途径-MQTT调试工具.md
  - raw/调试途径-Pilot Webview调试.md
  - raw/调试途径-Pilot日志导出.md
---

# DJI Cloud API 调试

DJI Cloud API 调试资料覆盖三类排障入口：MQTT 消息调试、Pilot Webview 前端调试，
以及向 DJI 技术支持提供飞行器、遥控器、DJI Pilot 2 和机场日志。

## 调试入口

| 入口 | 用途 |
| --- | --- |
| MQTTX | `raw/调试途径-MQTT调试工具.md` 推荐使用 MQTTX 作为跨平台 MQTT 客户端，用于检查 MQTT 连接、订阅和发布行为。 |
| Chrome DevTools | `raw/调试途径-Pilot Webview调试.md` 说明可通过 `chrome://inspect/#devices` 调试 DJI Pilot 2 内嵌 Webview 页面。 |
| vConsole | `raw/调试途径-Pilot Webview调试.md` 说明可在 H5 项目中集成 vConsole 或 `vconsole-webpack-plugin`，用于移动端页面内调试。 |
| 日志导出 | `raw/调试途径-Pilot日志导出.md` 说明遇到复杂问题时，需要导出飞行器、遥控器、DJI Pilot 2 和大疆机场日志，供 DJI 技术支持分析。 |

## Pilot Webview 调试

Pilot Webview 调试主要面向 [[Concepts/Pilot Feature Sets|Pilot 功能集]] 中的 H5
页面和 JSBridge 集成。电脑端可以使用 Chrome DevTools inspect 设备页面；若页面
调试工具无法正常显示，来源提示需要先在浏览器页面连续点击顶部中心处以开启开发者模式。

vConsole 适合开发和测试阶段的移动端页面调试。来源特别提醒，生产部署前应关闭
vConsole 或将插件配置中的启用开关改回关闭状态。

## 日志与支持

当问题需要 DJI 技术支持介入时，日志是关键证据。来源要求按设备类型导出对应日志：

- 飞行器日志通过 DJI Assistant 2 调参软件导出，调参软件标注的时间是飞行架次结束时间。
- 遥控器日志通过 DA2 调参软件导出，同样按飞行架次结束时间定位。
- DJI Pilot 2 日志需要拷贝遥控器上的指定 LOG、cmd_record、Logs 和 `dji_logs` 日期目录。
- 若 DJI Pilot 2 崩溃或停止运行，应一并导出相关崩溃文件。
- 问题可复现时，应使用遥控器录屏和截屏记录现场，降低重复复现成本。

DJI Pilot 2 日志是加密的。来源将日志解密责任关联到
[[Concepts/Pilot Feature Sets|Pilot 功能集]] 中的“通过 JSBridge 获取日志”能力：
开发者需要通过 JSBridge 提供日志加密公钥，并使用 DJI 提供的 JAR 库解密获取到的日志。

## 关系

调试能力与 [[Concepts/DJI Cloud API Protocols|DJI Cloud API 协议]]、Pilot Webview
和 [[Concepts/Flight Safety Requirements|飞行安全要求]] 直接相关。MQTT 调试帮助定位
设备上云和物模型消息问题；Webview 调试帮助定位 H5 与 JSBridge 集成问题；日志导出
则为生产排障、事故分析和 DJI 支持协作提供证据。
