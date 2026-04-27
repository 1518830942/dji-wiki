---
type: concept
status: active
created: 2026-04-25
updated: 2026-04-25
sources:
  - raw/Pilot 功能集-Pilot 上云.md
  - raw/Pilot 功能集-地图元素.md
  - raw/Pilot 功能集-媒体管理.md
  - raw/Pilot 功能集-态势感知.md
  - raw/Pilot 功能集-打开第三方 App.md
  - raw/Pilot 功能集-指令飞行和远程控制.md
  - raw/Pilot 功能集-直播功能.md
  - raw/Pilot 功能集-航线管理.md
  - raw/Pilot 功能集-通过 JSBridge 获取日志.md
  - raw/航线文件格式标准-总体介绍.md
---

# Pilot 功能集

Pilot 功能集描述第三方云如何通过 Webview、JSBridge、HTTPS、MQTT、
WebSocket 和对象存储与 DJI Pilot 2 协作。

## 上云流程

Pilot 上云从 DJI 开发者 Cloud API 应用和 License 凭证开始。H5 页面通过
JSBridge 校验 License，处理 Token 状态，加载所需模块，连接 MQTT，并设置
工作空间和平台信息。工作空间设置是多个共享功能的前置条件。

## 功能地图

| 功能 | 主要集成模式 |
| --- | --- |
| 地图元素 | 以工作空间为范围同步点、线、面和观测点，覆盖 Pilot 与 Web 客户端；WGS84 坐标可能需要做地图服务商坐标转换。 |
| 态势感知 | 在工作空间内共享设备拓扑和位置信息，并推送到 Pilot 地图。 |
| 媒体管理 | 飞行器媒体下载到遥控器或机场存储后，通过快速上传和临时凭证流程上传到第三方对象存储。 |
| 直播功能 | 飞行器负载或机场视频经 Pilot 2 或 Dock 转发到第三方直播基础设施。来源文档提到 Agora、RTMP、RTSP、GB28181 和 WebRTC/WHIP 语境。 |
| 航线管理 | 云端航线列表、下载、上传、重名检查、上传结果回调和收藏。编辑从云端下载的航线会生成新的本地航线，上传前应重命名。航线资产基于 [[Concepts/WPML Wayline Format|WPML 航线文件格式标准]]。 |
| 指令飞行和远程控制 | 云端远程控制需要遥控器授权。DRC 使用 MQTT Topic，可包含飞行控制、负载控制、flyto 和一键起飞。 |
| 打开第三方 App | Pilot Webview 可通过 URL Scheme 打开 Android 第三方 App。 |
| 日志导出 | JSBridge 可提供日志路径和加密密钥控制，使日志能够上传并解密用于诊断。 |

## 实现依赖

- 功能模块通常需要通过 JSBridge 加载。
- 多个 Pilot 侧功能需要 `workspaceId`。
- WebSocket 用于协同功能中的推送或刷新通知。
- 媒体和航线传输流程需要对象存储。
- 安全敏感的远程控制应结合 [[Concepts/Flight Safety Requirements|飞行安全要求]] 设计。
