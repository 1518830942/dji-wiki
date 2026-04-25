---
type: concept
status: active
created: 2026-04-25
updated: 2026-04-25
sources:
  - raw/基本介绍-产品支持.md
  - raw/上云API-版本发布记录.md
---

# DJI 产品支持

产品支持来源说明了哪些 DJI 行业设备可以参与 Cloud API 集成，以及 API 数据
中如何标识产品。

## 来源中的受支持产品族

- 机场流程：Matrice 4D/4TD 搭配 DJI Dock 3，Matrice 3D/3TD 搭配 DJI Dock
  2，以及更早的机场/Matrice 组合。
- Pilot 流程：Matrice 400、Matrice 350 RTK、Matrice 300 RTK、Matrice
  30/30T、DJI Matrice 4E/4T 和 Mavic 3 行业系列，配合兼容的 DJI 遥控器
  与 DJI Pilot 2。
- 负载引用包括 H20/H20T、H20N、H30/H30T，以及相机枚举相关细节。

## 身份规则

- `domain`、`type` 和 `sub_type` 唯一标识飞行器、负载、遥控器或机场等设备。
- `type`、`sub_type` 和 `gimbalindex` 标识负载及其挂载位置。
- `camera_position` 与机场相机直播切换相关。

## 明确不支持

来源说明 Cloud API 不支持 M200 V2 系列、M200 系列、M2E、P4R 和 M2EA 等
较早机型。

## 维护说明

检查某个产品或功能是否需要更新固件基线时，应结合
[[Concepts/DJI Cloud API Release History|DJI Cloud API 版本发布历史]]。
