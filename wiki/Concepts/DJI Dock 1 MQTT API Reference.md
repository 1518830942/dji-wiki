---
type: concept
status: seed
created: 2026-04-27
updated: 2026-04-27
sources:
  - raw/API-机场上云-MQTT-Topic定义.md
  - raw/API-机场上云-MQTT-机场DJI Dock1设备管理.md
  - raw/API-机场上云-MQTT-机场DJI Dock1设备属性.md
  - raw/API-机场上云-MQTT-机场DJI Dock1组织管理.md
  - raw/API-机场上云-MQTT-机场DJI Dock1航线管理.md
  - raw/API-机场上云-MQTT-机场DJI Dock1指令飞行.md
  - raw/API-机场上云-MQTT-机场DJI Dock1直播功能.md
  - raw/API-机场上云-MQTT-机场DJI Dock1媒体管理.md
  - raw/API-机场上云-MQTT-机场DJI Dock1固件升级.md
  - raw/API-机场上云-MQTT-机场DJI Dock1远程日志.md
  - raw/API-机场上云-MQTT-机场DJI Dock1远程调试.md
  - raw/API-机场上云-MQTT-机场DJI Dock1配置更新.md
  - raw/API-机场上云-MQTT-机场DJI Dock1 AirSense.md
  - raw/API-机场上云-MQTT-机场DJI Dock1 HMS管理.md
  - raw/API-机场上云-MQTT-机场DJI Dock1自定义飞行区.md
  - raw/API-机场上云-MQTT-机场DJI Dock1远程解禁.md
  - raw/API-机场上云-MQTT-机场DJI Dock1 ESDK互联互通.md
  - raw/API-机场上云-MQTT-机场DJI Dock1 PSDK互联互通.md
  - raw/Clippings/API-机场上云-MQTT-机场DJI Dock1 PSDK功能.md
  - Sources/DJI Cloud API Source Pack
---

# DJI Dock 1 MQTT API 参考

DJI Dock 1 作为网关设备，通过 MQTT 5.0 协议与第三方云平台通信。本页汇总 DJI Dock 1 的 MQTT API 全貌。

## Topic 体系

MQTT Topic 的完整定义见 [[Concepts/DJI Cloud API Protocols|DJI Cloud API 协议]]。核心 Topic 角色：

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
- [[Concepts/DJI Aircraft MQTT Properties|DJI 飞行器 MQTT 设备属性]] — 机场和飞行器的完整属性集。

### 组织管理

通过 `thing/product/{gateway_sn}/requests` 及 `requests_reply` 实现：
- `airport_bind_status` — 获取设备绑定信息
- `airport_organization_get` — 查询设备绑定对应的组织信息
- `airport_organization_bind` — 设备绑定到组织

### 航线管理

服务端下发 `services`，设备通过 `events` 上报进度：

**事件通知：**
- `flight_setup_exception_notify` — 任务准备异常通知
- `device_exit_homing_notify` — 返航退出状态通知
- `flighttask_progress` — 航线任务进度 (含 `current_step`、断点 `break_point`、`wayline_mission_state`)
- `flighttask_ready` — 任务就绪通知
- `return_home_info` — 返航信息 (含规划轨迹 `planned_path_points`)

**服务调用：**
- `flighttask_prepare` — 下发任务 (支持立即/定时/条件任务，含断点续飞、模拟器选项)
- `flighttask_execute` — 执行任务
- `flighttask_undo` — 取消任务
- `flighttask_pause` / `flighttask_recovery` — 暂停/恢复
- `return_home` / `return_home_cancel` — 一键返航/取消返航
- `flight_setup_abort` — 取消准备中的任务

**请求：**
- `flighttask_resource_get` — 任务资源获取

### 指令飞行与 DRC

**事件通知：**
- `fly_to_point_progress` — flyto 执行结果
- `takeoff_to_point_progress` — 一键起飞结果
- `joystick_invalid_notify` — 飞行控制无效原因
- `poi_status_notify` — POI 环绕状态
- `camera_photo_take_progress` — 拍照进度 (全景)

**服务调用：**
- `flight_authority_grab` / `payload_authority_grab` — 飞行/负载控制权抢夺
- `drc_mode_enter` / `drc_mode_exit` — 进入/退出 DRC 模式
- `takeoff_to_point` — 一键起飞
- `fly_to_point` / `fly_to_point_stop` / `fly_to_point_update` — flyto 操作

**负载控制 (通过 `services`)：**
- `camera_mode_switch` — 切换相机模式
- `camera_photo_take` / `camera_photo_stop` — 拍照/停止拍照
- `camera_recording_start` / `camera_recording_stop` — 录像/停止录像
- `camera_screen_drag` — 画面拖动
- `camera_aim` — 双击 AIM
- `camera_focal_length_set` — 变焦
- `gimbal_reset` — 云台回中
- `camera_look_at` — Look At
- `camera_screen_split` — 分屏
- `photo_storage_set` / `video_storage_set` — 存储设置
- `camera_exposure_mode_set` / `camera_exposure_set` — 曝光控制
- `camera_focus_mode_set` / `camera_focus_value_set` / `camera_point_focus_action` — 对焦控制
- 红外测温: `ir_metering_mode_set` / `ir_metering_point_set` / `ir_metering_area_set`
- `poi_mode_enter` / `poi_mode_exit` / `poi_circle_speed_set` — POI 环绕

**DRC 通道 (`drc/down` 和 `drc/up`)：**
- `drone_control` — 飞行控制 (5-10 Hz, 含 x/y/h/w 速度)
- `drone_emergency_stop` — 急停
- `heart_beat` — 心跳 (5分钟超时)
- `hsi_info_push` — 避障信息上报 (360度)
- `delay_info_push` — 图传延时上报
- `osd_info_push` — 高频 OSD 上报

### 直播功能

**服务调用：**
- `live_start_push` — 开始直播 (支持 Agora/RTMP/GB28181/WebRTC)
- `live_stop_push` — 停止直播
- `live_set_quality` — 设置清晰度 (流畅/标清/高清/超清)
- `live_lens_change` — 切换镜头 (ir/normal/wide/zoom)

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
- `putter_open` / `putter_close` — 推杆控制
- `supplement_light_open` / `supplement_light_close` — 补光灯
- `device_reboot` — 机场重启
- `device_format` / `drone_format` — 数据格式化
- `battery_maintenance_switch` — 电池保养
- `air_conditioner_mode_switch` — 空调模式 (空闲/制冷/制热/除湿)
- `alarm_state_switch` — 声光报警
- `battery_store_mode_switch` — 电池运行模式 (计划/待命)
- `sdr_workmode_switch` — 增强图传开关

**事件进度：** 上述操作通过同名 events 上报进度 (`status` + `progress.percent` + `progress.step_key`)。

### 配置更新

- `config` — 设备请求配置 (NTP、App ID/Key/License)，云端通过 `requests_reply` 下发。

### AirSense

- `airsense_warning` — 民航飞机告警 (ICAO 地址、告警等级 0-4、位置、距离、高度变化趋势)。等级 ≥3 建议避让。

### HMS 管理

- `hms` — 健康告警事件。`list` 中含告警码 `code`、`level` (通知/提醒/警告)、`module`、`device_type`、`imminent` (是否为及时性告警)、`args` (文案变量)。需配合 `hms.json` 解析告警文案。

### 自定义飞行区

- `flight_areas_update` — 触发飞行区更新
- `flight_areas_get` — 获取飞行区文件列表 (含 URL 和 SHA256)
- `flight_areas_sync_progress` — 同步状态事件
- `flight_areas_drone_location` — 飞行器与飞行区距离告警

### 远程解禁

- `unlock_license_list` — 获取解禁证书列表 (支持授权区/圆形/国家/限高/多边形/功率/RID 七种类型)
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
