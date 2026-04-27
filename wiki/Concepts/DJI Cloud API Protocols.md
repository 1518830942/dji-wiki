---
type: concept
status: active
created: 2026-04-25
updated: 2026-04-25
sources:
  - raw/基本概念-HTTPS.md
  - raw/基本概念-JSBridge.md
  - raw/基本概念-MQTT.md
  - raw/基本概念-WebSocket.md
  - raw/上云API-文档阅读指引.md
---

# DJI Cloud API 协议

DJI Cloud API 将集成职责拆分到四个协议面：HTTPS、MQTT、WebSocket 和
JSBridge。

## 协议角色

| 协议面 | 角色 |
| --- | --- |
| HTTPS | 用于业务数据、文件元数据、凭证、列表、回调和 Pilot Webview 请求等短请求/响应 API。 |
| MQTT | 用于设备注册、生命周期、物模型属性、服务、事件、机场功能、直播命令和 DRC 流量等长连接发布/订阅消息。 |
| WebSocket | 用于 Pilot 侧通知推送，例如拓扑更新和地图元素刷新消息。 |
| JSBridge | DJI Pilot 2 原生能力与 Pilot Webview 内 H5 页面之间的本地桥接。 |

## HTTPS 要点

HTTPS 接口遵循包含模块、API 版本、资源路径和可选查询字符串的结构化 URI。
请求使用 JSON，可包含 `X-Auth-Token`、`X-Device-ID`、
`X-Firmware-Version` 和 `X-Request-ID` 等请求头。响应通常采用
`code`、`message`、`data` 结构。

## MQTT 要点

MQTT 是物联网消息骨干。DJI 的 Topic 前缀包括用于基础上云能力的 `sys/`
和用于物模型属性、服务、事件的 `thing/`。Payload 通常包含 `tid`、`bid`、
`method`、`data` 和 `timestamp`。完整的 DJI Dock 1 Topic 体系和功能模块 API
见 [[Concepts/DJI Dock 1 MQTT API Reference|DJI Dock 1 MQTT API 参考]]。

## JSBridge 要点

JSBridge 是 Pilot Webview 页面调用 Pilot 原生能力的必要桥梁，覆盖 License
校验、模块加载、Token 获取、工作空间设置、直播、地图模块、媒体模块、任务
模块、打开第三方 App 和日志导出等能力。
