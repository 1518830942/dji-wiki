---
type: concept
status: seed
created: 2026-04-27
updated: 2026-04-27
sources:
  - raw/API-机场上云-MQTT-机场DJI Dock2设备管理.md
  - raw/API-机场上云-MQTT-机场DJI Dock2设备属性.md
  - raw/API-机场上云-MQTT-机场DJI Dock2组织管理.md
  - raw/API-机场上云-MQTT-机场DJI Dock2航线管理.md
  - raw/API-机场上云-MQTT-机场DJI Dock2指令飞行.md
  - raw/API-机场上云-MQTT-机场DJI Dock2直播功能.md
  - raw/API-机场上云-MQTT-机场DJI Dock2媒体管理.md
  - raw/API-机场上云-MQTT-机场DJI Dock2固件升级.md
  - raw/API-机场上云-MQTT-机场DJI Dock2远程日志.md
  - raw/API-机场上云-MQTT-机场DJI Dock2远程调试.md
  - raw/API-机场上云-MQTT-机场DJI Dock2远程控制.md
  - raw/API-机场上云-MQTT-机场DJI Dock2配置更新.md
  - raw/API-机场上云-MQTT-机场DJI Dock2 AirSense.md
  - raw/API-机场上云-MQTT-机场DJI Dock2 HMS管理.md
  - raw/API-机场上云-MQTT-机场DJI Dock2自定义飞行区.md
  - raw/API-机场上云-MQTT-机场DJI Dock2远程解禁.md
  - raw/API-机场上云-MQTT-机场DJI Dock2 ESDK互联互通.md
  - raw/API-机场上云-MQTT-机场DJI Dock2 PSDK互联互通.md
  - raw/API-机场上云-MQTT-机场DJI Dock2 PSDK功能.md
  - Sources/DJI Cloud API Source Pack
---

# DJI Dock 2 MQTT API 参考

DJI Dock 2 作为网关设备，通过 MQTT 5.0 协议与第三方云平台通信。本页汇总 DJI Dock 2 的 MQTT API 全貌。

与 [[Concepts/DJI Dock 1 MQTT API Reference|DJI Dock 1 MQTT API 参考]] 相比，Dock 2 新增了蛙跳任务支持、空中航线下发、远程控制 DRC 通道和 eSIM 管理等功能。

## Topic 体系

MQTT Topic 与 Dock 1 相同，完整定义见 [[Concepts/DJI Cloud API Protocols|DJI Cloud API 协议]]。核心 Topic 角色：

| Topic | 方向 | 用途 |
| --- | --- | --- |
| `thing/product/{sn}/osd` | 上报 | 定频属性推送 (0.5Hz) |
| `thing/product/{sn}/state` | 上报 | 事件性属性推送 |
| `thing/product/{sn}/services` | 下发 | 云平台调用设备服务 |
| `thing/product/{sn}/services_reply` | 上报 | 服务执行结果 |
| `thing/product/{sn}/events` | 上报 | 设备事件通知 |
| `thing/product/{sn}/events_reply` | 下发 | 事件响应 |
| `thing/product/{sn}/requests` | 上报 | 设备请求 (如凭证) |
| `thing/product/{sn}/requests_reply` | 下发 | 请求响应 |
| `sys/product/{sn}/status` | 上报 | 设备拓扑/上下线 |
| `sys/product/{sn}/status_reply` | 下发 | 拓扑响应 |
| `thing/product/{sn}/property/set` | 下发 | 属性设置 |
| `thing/product/{sn}/property/set_reply` | 上报 | 属性设置结果 |
| `thing/product/{sn}/drc/up` | 上报 | DRC 指令上行 |
| `thing/product/{sn}/drc/down` | 下发 | DRC 指令下行 |

公共字段：`tid` (事务 UUID)、`bid` (业务 UUID)、`timestamp` (毫秒时间戳)、`gateway` (网关 SN)、`data` (消息体)。

## 功能模块索引

### 设备管理

- **设备拓扑更新** — `update_topo` (status)。上报 `domain`、`type`、`sub_type`、`sub_devices`，通知云端网关及子设备上线/下线。
- [[Concepts/DJI Aircraft MQTT Properties|DJI 飞行器 MQTT 设备属性]] — 机场和飞行器的完整属性集。Dock 2 设备属性通过 `/state` 和 `/osd` 推送，包含机场环境、飞行器状态、电池、RTK 等。

### 组织管理

通过 `thing/product/{gateway_sn}/requests` 及 `requests_reply` 实现：
- `airport_bind_status` — 获取设备绑定信息
- `airport_organization_get` — 查询设备绑定对应的组织信息
- `airport_organization_bind` — 设备绑定到组织

### 航线管理

服务端下发 `services`，设备通过 `events` 上报进度：

**事件通知：**
- `return_home_info` — 返航信息，含蛙跳任务扩展：`home_dock_sn`（当前 home 点机场 SN）、`multi_dock_home_info`（多机场返航规划信息）
- `flighttask_ready` — 任务就绪通知（含 `flight_ids` 集合）
- `flighttask_progress` — 航线任务进度。扩展字段含 `current_waypoint_index`、`wayline_mission_state`、`break_point`、`wayline_id`。progress 的 `current_step` 枚举从 0 到 49（覆盖蛙跳全流程）
- `device_exit_homing_notify` — 设备返航退出状态通知（Dock 2 新增），含 `sn`、`action`、`reason`
- `in_flight_wayline_progress` — 空中下发航线状态上报，含 `in_flight_wayline_id`、`status`、`way_point_index`

**服务调用：**
- `flighttask_prepare` — 下发任务。相比 Dock 1 新增：`executable_conditions`（存储容量前置检查）、`wayline_precision_type`（GPS/RTK 精度类型）、`flight_safety_advance_check`（安全预检查）
- `flighttask_execute` — 执行任务。蛙跳任务时需下发 `multi_dock_task` 参数（含 `wireless_link_topo`、`dock_infos`，指定起降机场、RTK 标定源、备降点）
- `flighttask_undo` — 取消任务
- `flighttask_pause` / `flighttask_recovery` — 暂停/恢复
- `return_home` / `return_home_cancel` — 一键返航/取消返航
- `return_specific_home` — 蛙跳任务中指定返航目的机场（Dock 2 新增）
- `flighttask_stop` — 蛙跳任务中终止另一机场的任务（Dock 2 新增）
- `flighttask_create` — 创建航线任务（已废弃）
- `in_flight_wayline_deliver` — 空中下发航线（Dock 2 新增），适用于飞行器在空中飞行时下发体积较小的航线
- `in_flight_wayline_stop` / `in_flight_wayline_recover` / `in_flight_wayline_cancel` — 暂停/恢复/取消空中航线（Dock 2 新增）

**请求：**
- `flighttask_resource_get` — 任务资源获取
- `flighttask_progress_get` — 蛙跳任务中查询另一机场的任务执行状态（Dock 2 新增）

### 指令飞行与 DRC

**事件通知：**
- `fly_to_point_progress` — flyto 执行结果
- `takeoff_to_point_progress` — 一键起飞结果
- `joystick_invalid_notify` — 飞行控制无效原因
- `camera_photo_take_progress` — 拍照进度（全景）
- `drc_status_notify` — DRC 状态通知（已废弃）

**服务调用：**
- `flight_authority_grab` / `payload_authority_grab` — 飞行/负载控制权抢夺
- `drc_mode_enter` / `drc_mode_exit` — 进入/退出 DRC 模式
- `takeoff_to_point` — 一键起飞
- `fly_to_point` / `fly_to_point_stop` / `fly_to_point_update` — flyto 操作

**负载控制（通过 `services`）：**
- `camera_mode_switch` — 切换相机模式
- `camera_photo_take` / `camera_photo_stop` — 拍照/停止拍照
- `camera_recording_start` / `camera_recording_stop` — 录像/停止录像
- `camera_screen_drag` — 画面拖动
- `camera_aim` — 双击 AIM
- `camera_focal_length_set` — 变焦
- `camera_frame_zoom` — 画面缩放（Dock 2 新增）
- `gimbal_reset` — 云台回中
- `camera_look_at` — Look At
- `camera_screen_split` — 分屏
- `photo_storage_set` / `video_storage_set` — 存储设置
- `camera_exposure_mode_set` / `camera_exposure_set` — 曝光控制
- `camera_focus_mode_set` / `camera_focus_value_set` / `camera_point_focus_action` — 对焦控制
- 红外测温: `ir_metering_mode_set` / `ir_metering_point_set` / `ir_metering_area_set`

**DRC 通道 (`drc/down` 和 `drc/up`)：**
- `stick_control` — 摇杆控制（Dock 2 新增，替代 Dock 1 的 `drone_control`）
- `drone_control` — 飞行控制（已废弃，Dock 2 使用 `stick_control`）
- `drone_emergency_stop` — 急停
- `heart_beat` — 心跳 (5分钟超时)
- `hsi_info_push` — 避障信息上报 (360度)
- `delay_info_push` — 图传延时上报
- `osd_info_push` — 高频 OSD 上报

### 远程控制

Dock 2 新增的 DRC 相机远程控制功能，通过 `drc/down` 和 `drc/up` 通道实现（`seq` 字段保证指令顺序执行）：

**状态上报 (`drc/up`)：**
- `drc_camera_photo_info_push` — 拍照信息上报（全景拍照进度、倒计时）
- `drc_camera_state_push` — 相机状态上报（相机模式、录像/拍照状态、存储设置、定时拍照间隔、联动变焦状态）
- `drc_drone_state_push` — 飞行器状态上报（隐蔽模式、夜航灯、飞行模式、降落类型、降落保护检测）
- `drc_camera_osd_info_push` — 摄像头参数推送（广角/变焦镜头曝光、ISO、快门、光圈、变焦倍数、红外调色盘/增益/等温线、激光测距、视场角区域）

**远程控制指令 (`drc/down`)：**
- `drc_camera_mode_switch` — 切换相机模式
- `drc_force_landing` — 强制降落（无视障碍物，慎用）
- `drc_emergency_landing` — 紧急降落（避障可能中止）
- `drone_emergency_stop` — 急停
- `drc_linkage_zoom_set` — 红外联动变焦（仅 M3TD）
- `drc_video_resolution_set` — 视频分辨率设置
- `drc_video_storage_set` / `drc_photo_storage_set` — 视频/照片存储设置
- `drc_interval_photo_set` — 定时拍照间隔
- `drc_initial_state_subscribe` — DRC 初始状态订阅
- `drc_night_lights_state_set` — 夜航灯
- `drc_stealth_state_set` — 隐蔽模式
- `drc_camera_aperture_value_set` — 相机光圈
- `drc_camera_shutter_set` — 相机快门
- `drc_camera_iso_set` — 相机 ISO
- `drc_camera_mechanical_shutter_set` — 机械快门开关（M3D 广角）
- `drc_camera_dewarping_set` — 镜头去畸变（M3D 广角）

### 直播功能

**服务调用：**
- `live_start_push` — 开始直播 (支持 Agora/RTMP/GB28181/WebRTC)
- `live_stop_push` — 停止直播
- `live_set_quality` — 设置清晰度 (流畅/标清/高清/超清)
- `live_lens_change` — 切换镜头 (ir/normal/wide/zoom)
- `live_camera_change` — 切换相机源（Dock 2 新增）

### 媒体管理

**事件：**
- `highest_priority_upload_flighttask_media` — 上传优先级上报
- `file_upload_callback` — 上传结果上报 (含元数据)

**服务：**
- `upload_flighttask_media_prioritize` — 调整上传优先级

**请求：**
- `storage_config_get` — 获取上传临时凭证 (module=0 媒体)

### 固件升级

- `ota_create` — 下发升级 (支持一致性升级和普通升级，含文件 MD5 校验)
- `ota_progress` — 升级进度事件

### 远程日志

- `fileupload_list` — 获取可上传日志列表 (区分飞行器 module=0、机场 module=3)
- `fileupload_start` — 发起日志上传 (含对象存储凭证)
- `fileupload_update` — 取消上传
- `fileupload_progress` — 上传进度事件

### 远程调试

**服务调用：**
- `debug_mode_open` / `debug_mode_close` — 调试模式
- `drone_open` / `drone_close` — 飞行器开关机
- `cover_open` / `cover_close` / `cover_force_close` — 舱盖控制
- `charge_open` / `charge_close` — 充电控制
- `supplement_light_open` / `supplement_light_close` — 补光灯
- `device_reboot` — 机场重启
- `device_format` / `drone_format` — 数据格式化
- `battery_maintenance_switch` — 电池保养
- `air_conditioner_mode_switch` — 空调模式 (空闲/制冷/制热/除湿)
- `alarm_state_switch` — 声光报警
- `battery_store_mode_switch` — 电池运行模式 (计划/待命)
- `sdr_workmode_switch` — 增强图传开关
- `esim_activate` — eSIM 激活（Dock 2 新增）
- `esim_operator_switch` — eSIM 运营商切换（Dock 2 新增）
- `sim_slot_switch` — SIM 卡槽切换（Dock 2 新增）

**事件进度：** 上述操作通过同名 events 上报进度。

### 配置更新

- `config` — 设备请求配置 (NTP、App ID/Key/License)，云端通过 `requests_reply` 下发。

### AirSense

- `airsense_warning` — 民航飞机告警 (ICAO 地址、告警等级 0-4、位置、距离、高度变化趋势)。等级 ≥3 建议避让。

### HMS 管理

- `hms` — 健康告警事件。`list` 中含告警码 `code`、`level` (通知/提醒/警告)、`module`、`device_type`、`imminent` (是否为及时性告警)、`args` (文案变量)。需配合 `hms.json` 解析告警文案。

### 自定义飞行区

- `flight_areas_update` — 触发飞行区更新（Dock 2 改为 `services` 下发）
- `flight_areas_get` — 获取飞行区文件列表 (含 URL 和 SHA256)
- `flight_areas_sync_progress` — 同步状态事件
- `flight_areas_drone_location` — 飞行器与飞行区距离告警

### 远程解禁

- `unlock_license_list` — 获取解禁证书列表（Dock 2 中改为 `services` 下发）
- `unlock_license_switch` — 启用/禁用单个证书
- `unlock_license_update` — 更新证书

### ESDK 互联互通

- `custom_data_transmission_from_esdk` (events) — ESDK 自定义消息上报 (≤256 字节)
- `custom_data_transmission_to_esdk` (services) — 云端下发消息到 ESDK

### PSDK 互联互通与功能

**互联互通：**
- `custom_data_transmission_from_psdk` (events) — PSDK 自定义消息上报 (≤256 字节)
- `custom_data_transmission_to_psdk` (services) — 云端下发消息到 PSDK

**PSDK UI 与喊话器：**
- `psdk_ui_resource_upload_result` — UI 资源包上传结果
- `psdk_floating_window_text` — 浮窗文本推送
- `psdk_widget_value_set` — 设置控件值
- `psdk_input_box_text_set` — 发送文本框内容
- 喊话器: `speaker_audio_play_start` / `speaker_tts_play_start` / `speaker_replay` / `speaker_play_stop` / `speaker_play_mode_set` / `speaker_play_volume_set`
- 喊话器进度: `speaker_audio_play_start_progress` / `speaker_tts_play_start_progress`
- `storage_config_get` — PSDK UI 资源上传凭证获取 (module=1)

## Dock 2 与 Dock 1 主要差异

| 功能域 | Dock 2 新增 |
| --- | --- |
| 航线管理 | 蛙跳任务（`multi_dock_task`）、`return_specific_home`、`flighttask_stop`、`flighttask_progress_get`、空中航线下发系列（`in_flight_wayline_*`）、`device_exit_homing_notify`、`executable_conditions`/`wayline_precision_type`/`flight_safety_advance_check` 参数 |
| 远程控制 | 全新 DRC 远程控制通道：相机/红外/镜头/飞行器状态上报和远程操控指令（17 个方法） |
| 指令飞行 | DRC 新增 `stick_control`（替代 `drone_control`）、`camera_frame_zoom` |
| 远程调试 | eSIM 管理：`esim_activate`、`esim_operator_switch`、`sim_slot_switch` |
| 直播功能 | `live_camera_change` |
| 自定义飞行区 | `flight_areas_update` 改为 `services` 下发 |
| 远程解禁 | `unlock_license_list` 改为 `services` 下发 |
