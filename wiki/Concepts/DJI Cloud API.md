---
type: concept
status: active
created: 2026-04-25
updated: 2026-04-25
sources:
  - raw/基本介绍-产品介绍.md
  - raw/上云API-文档阅读指引.md
  - raw/基本介绍-产品架构.md
  - raw/机场功能集-机场上云.md
---

# DJI Cloud API

DJI Cloud API 是 DJI 面向行业设备的集成模式，用于将无人机、负载、遥控器
和机场连接到第三方云，而不要求开发者基于 MSDK 从零开发完整移动 App。

核心思路是让开发者聚焦云端业务流程，由 DJI Pilot 2 或 DJI Dock 承担网关
职责。DJI 通过标准协议和设备抽象层暴露硬件能力，避免每个云端集成都直接
适配底层飞控细节。

## 设计原则

- 使用通用协议：见 [[Concepts/DJI Cloud API Protocols|DJI Cloud API 协议]]。
- 统一建模设备能力：见 [[Concepts/DJI Cloud API Thing Model|DJI Cloud API 物模型]]。
- 通过网关路由飞行器上云：见 [[Concepts/DJI Cloud API Architecture|DJI Cloud API 架构]]。
- Pilot 侧集成复用 DJI Pilot 2 Webview 和 JSBridge：见
  [[Concepts/Pilot Feature Sets|Pilot 功能集]]。
- DJI Dock 集成应视为无人值守的作业系统，覆盖任务、维护、直播和远程控制：
  见 [[Concepts/Dock Feature Sets|机场功能集]]。
- 航线任务以 WPML/KMZ 作为可复用文件资产：见
  [[Concepts/WPML Wayline Format|WPML 航线文件格式标准]]。
- 产品和固件兼容性是一级设计输入：见
  [[Concepts/DJI Product Support|DJI 产品支持]] 和
  [[Concepts/DJI Cloud API Release History|DJI Cloud API 版本发布历史]]。

## 待明确问题

- 目标应用需要 Pilot 侧功能的哪个子集？
- 部署目标是否需要广域网隔离运行？这会影响 NTP 和配置更新要求。
- 哪些受支持的产品组合和最低固件版本属于范围内？
