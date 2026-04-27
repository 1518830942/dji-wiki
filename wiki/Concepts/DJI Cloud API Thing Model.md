---
type: concept
status: active
created: 2026-04-25
updated: 2026-04-25
sources:
  - raw/基本概念-物模型.md
  - raw/基本概念-名词解释.md
  - raw/基本概念-MQTT.md
---

# DJI Cloud API 物模型

DJI Cloud API 物模型将硬件能力表示为云端可读取的 JSON。它让云端可以通过
统一结构理解飞行器、相机、机场、遥控器和负载，而不是直接适配各设备的
内部逻辑。

## 结构

一个产品物模型包含四个主要部分：

- `profile`：产品是什么。
- `properties`：运行时状态，例如飞行器姿态、电池电量或相机模式。
- `services`：云端可调用的能力和方法。
- `events`：设备主动产生的通知和告警。

## 数据触发机制

- 属性可以按固定频率推送。
- 属性可以仅在值变化时推送。
- 属性可以由云端按需读取。
- 服务由云端调用触发。
- 事件由设备在满足条件时主动上报。

## 价值

物模型减少了跨产品的重复适配。如果通用属性、服务和事件保持稳定，云平台
就可以在不同设备和新增产品之间复用业务逻辑与 UI 组件。产品支持和身份规则
记录在 [[Concepts/DJI Product Support|DJI 产品支持]] 中。飞行器的具体属性
定义和差异见 [[Concepts/DJI Aircraft MQTT Properties|DJI 飞行器 MQTT 设备属性]]。
