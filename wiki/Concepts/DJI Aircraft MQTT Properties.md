---
type: concept
status: seed
created: 2026-04-27
updated: 2026-04-27
sources:
  - raw/API-机场上云-MQTT-飞行器M30和M30T设备属性.md
  - raw/API-机场上云-MQTT-飞行器M3D和M3TD设备属性.md
  - raw/API-机场上云-MQTT-飞行器M4D和M4TD设备属性.md
  - Sources/DJI Cloud API Source Pack
---

# DJI 飞行器 MQTT 设备属性

DJI 飞行器通过机场网关上报设备属性，使用 `thing/product/{aircraft_sn}/osd` (0.5Hz 定频) 和 `thing/product/{aircraft_sn}/state` (状态变化) 两个 Topic。

## 支持的飞行器型号

- **M30 / M30T** — Matrice 30 系列行业飞行器
- **M3D / M3TD** — Matrice 3D/3TD 系列行业飞行器 (Dock 2 适配)
- **M4D / M4TD** — Matrice 4D/4TD 系列行业飞行器 (Dock 3 适配)

M30 系列为最早期的机场适配飞行器；M3D/M3TD 和 M4D/M4TD 增加了蛙跳任务场景下的多机场对频、4G Dongle eSIM、离线地图和飞行安全数据库等能力。

## 通用属性 (三款飞行器共有)

| 属性 | 说明 | pushMode |
| --- | --- | --- |
| `mode_code` | 飞行器状态 (待机/航线飞行/返航/降落等) | 0 |
| `gear` | 档位 (A/P/NAV/FPV/S/F/M/G/T) | 0 |
| `firmware_version` | 固件版本 | 1 |
| `compatible_status` | 固件一致性 | 1 |
| `horizontal_speed` / `vertical_speed` | 水平/垂直速度 | 0 |
| `attitude_head` / `attitude_pitch` / `attitude_roll` | 姿态角 | 0 |
| `longitude` / `latitude` / `height` | 位置 | 0 |
| `wind_speed` / `wind_direction` | 风速/风向 | 0 |
| `battery` | 电池信息 (容量/电压/温度/循环次数) | 0 |
| `position_state` | 搜星状态 (GPS/RTK) | 0 |
| `obstacle_avoidance` | 避障开关 (上/下/左/右/前/后) | 0 |
| `distance_limit_status` | 限远状态 | 0 |
| `height_limit` | 限高值 | 0 |
| `rth_altitude` | 返航高度 (rw) | 0 |
| `rc_lost_action` | 失控动作 (rw) | 0 |
| `night_lights_state` | 夜航灯 | 0 |
| `cameras` | 相机信息数组 (模式/拍照/录像/变焦/曝光/对焦/测温) | 0 |
| `payloads` | 负载状态 | 1 |
| `maintain_status` | 保养信息 | 0 |
| `total_flight_time` / `total_flight_distance` / `total_flight_sorties` | 累计飞行数据 | 0 |
| `activation_time` | 激活时间 | 0 |
| `storage` | 存储容量 | 0 |
| `country` | 国家区域码 | 0 |
| `track_id` | 航迹 ID | 0 |

## M30/M30T 专有属性

- 变焦镜头支持 2-200x，红外变焦 2-20x
- 相机支持 `ir_metering_mode`/`ir_metering_point`/`ir_metering_area` 红外测温
- `rid_state` — RID 工作状态
- `commander_mode_lost_action` — 指点飞行失控动作
- `current_commander_flight_mode` / `commander_flight_height` — 指点飞行模式
- `mode_code_reason` — 进入当前状态的原因

## M3D/M3TD 与 M4D/M4TD 增强属性

蛙跳任务场景能力：
- `best_link_gateway` — 图传质量最好的网关 SN (多个机场对频场景)
- `wireless_link_topo` — 图传连接拓扑 (含 `center_node`、`leaf_nodes`)

4G Dongle 信息 (`dongle_infos`)：
- `imei`、`dongle_type` (旧 Dongle/新 Dongle)
- eSIM: `eid`、`esim_activate_state`、`esim_infos`
- 实体 SIM: `sim_card_state`、`sim_slot`、`sim_info`
- 运营商支持 (移动/联通/电信)

飞行安全：
- `flysafe_database_version` — 飞行安全数据库版本
- `offline_map_enable` — 离线地图开关

## 属性读写

带有 `accessMode = rw` 的属性可通过 `thing/product/{gateway_sn}/property/set` 下发设置，如 `distance_limit_status`、`rth_altitude`、`rc_lost_action` 等。

## 负载属性上报

飞行器挂载的负载 (相机) 通过 `payload_index` (`{type-subtype-gimbalindex}`) 唯一标识。负载属性上报在设备属性推送中包含：
- 云台姿态角 (pitch/roll/yaw)
- 相机模式与拍摄状态
- 变焦、曝光、对焦参数
- 测温点/区域数据 (支持红外测温的机型)
- 视场角 (FOV) 区域

直播能力更新 (`live_capacity`) 的负载属性描述最大可同时推流数量，与 `设备属性推送` 中的负载属性侧重点不同。

## 相关页面

- [[Concepts/DJI Dock 1 MQTT API Reference|DJI Dock 1 MQTT API 参考]] — Dock 1 侧的服务/事件/请求 API
- [[Concepts/DJI Cloud API Thing Model|DJI Cloud API 物模型]] — 物模型基本概念
- [[Concepts/DJI Product Support|DJI 产品支持]] — 产品枚举值参考
