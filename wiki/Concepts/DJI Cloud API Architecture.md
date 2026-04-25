---
type: concept
status: active
created: 2026-04-25
updated: 2026-04-25
sources:
  - raw/基本介绍-产品架构.md
  - raw/基本介绍-产品介绍.md
  - raw/上云API-文档阅读指引.md
---

# DJI Cloud API 架构

DJI Cloud API 采用边缘设备/网关/云端架构。飞行器不直接连接第三方云，
而是由运行 DJI Pilot 2 的遥控器或 DJI Dock 作为网关，代飞行器和负载
上报能力并维持面向云端的通信。

## 层次

- 飞行器和负载提供飞行、感知、相机、云台和任务能力。
- 网关设备，例如运行 DJI Pilot 2 的遥控器或 DJI Dock，连接硬件侧与云端。
- 第三方云需要提供 MQTT 网关、HTTPS 服务、WebSocket 服务、对象存储、
  业务后端和前端应用。
- 业务应用可以是 DJI Pilot 2 内的网页、Web 控制台、App 或小程序。

## 实现影响

- 云端集成需要先具备基础设施：MQTT、HTTPS、WebSocket、对象存储、鉴权
  和时间同步。
- Pilot 侧流程通常从 License 校验、Token 处理、模块加载和工作空间设置开始。
- 依赖共享状态的功能通常以工作空间为范围，例如地图元素、航线、拓扑和媒体。
- 架构决策会影响安全性；生产系统应实现
  [[Concepts/Flight Safety Requirements|飞行安全要求]] 中总结的安全相关能力。
