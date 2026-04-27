---
type: concept
status: active
created: 2026-04-25
updated: 2026-04-27
sources:
  - raw/机场功能集-AI 目标识别.md
  - raw/机场功能集-HMS 功能.md
  - raw/机场功能集-固件升级.md
  - raw/机场功能集-媒体管理.md
  - raw/机场功能集-指令飞行和远程控制.md
  - raw/机场功能集-机场上云.md
  - raw/机场功能集-直播功能.md
  - raw/机场功能集-自定义飞行区.md
  - raw/机场功能集-航线管理.md
  - raw/机场功能集-蛙跳任务.md
  - raw/机场功能集-设备管理.md
  - raw/机场功能集-远程日志.md
  - raw/机场功能集-远程调试.md
  - raw/航线文件格式标准-总体介绍.md
---

# 机场功能集

机场功能集描述第三方云如何通过 [[Concepts/DJI Cloud API Protocols|DJI Cloud API 协议]]、
[[Concepts/DJI Cloud API Thing Model|DJI Cloud API 物模型]]、对象存储和 Web
控制台操作 DJI Dock、与机场配对的飞行器，以及受支持的负载。

Dock 1、Dock 2 和 Dock 3 的 MQTT API 详细参考分别见
[[Concepts/DJI Dock 1 MQTT API Reference|DJI Dock 1 MQTT API 参考]]、
[[Concepts/DJI Dock 2 MQTT API Reference|DJI Dock 2 MQTT API 参考]] 和
[[Concepts/DJI Dock 3 MQTT API Reference|DJI Dock 3 MQTT API 参考]]。

## 上云流程

机场上云通过 DJI Pilot 2 引导配置。设置过程包括设备检查、飞行器与机场对频、
填写 MQTT 账号密码等云端连接配置，以及校验来自开发者网站的 DJI Cloud API
License。来源还说明，对安全要求较高的部署可以使用 MQTT SSL；DJI Pilot 2
和机场支持 GoDaddy 颁发的证书。

## 功能地图

| 功能 | 主要集成模式 |
| --- | --- |
| 机场上云 | 通过 Pilot 引导完成机场检查、飞行器对频、云端配置、License 校验、组织绑定和 MQTT 连接。 |
| 设备管理 | 设备拓扑、属性和可写设置通过云端上报或控制，方便运营方查看和调整机场及飞行器状态。 |
| 航线管理 | 云端创建 [[Concepts/WPML Wayline Format|WPML/KMZ 航线]]任务，下发并执行任务，接收进度，支持立即、定时和条件任务，并可使用断点续飞。 |
| 指令飞行和远程控制 | DRC、负载控制、flyto 和一键起飞提供远程实时控制。DRC 使用专用 MQTT Topic，需先开启控制模式；部分操作需要飞行控制权或负载控制权。 |
| 媒体管理 | 机场将飞行器媒体下载到本地，再自动上传到第三方对象存储。较新的 Dock 2 固件可随媒体上传位置、高度、云台姿态、PPK 和 RTCM 产物。 |
| 直播功能 | 飞行器负载和机场视频流发送到第三方播放基础设施，支持开始/停止、清晰度和镜头切换控制。 |
| AI 目标识别 | Dock 3 可在直播流 SEI 元数据中嵌入人、车、船识别结果；业务系统解析 SEI 后可叠加显示或做业务处理。 |
| HMS 健康告警 | 机场和飞行器告警以全量告警集上报。云端通过拼接文案 Key 并填充协议变量来渲染可读告警文案。 |
| 固件升级 | 云端维护固件包和版本元数据，对比设备上报的固件属性，并下发普通升级或一致性升级及接收进度。普通升级优先级高于一致性升级。 |
| 远程日志 | 云端可请求机场和飞行器日志列表，启动选中日志上传到对象存储，取消上传，并用上传文件辅助诊断。 |
| 远程调试 | 云端下发即时命令或长时间任务，用于无人值守排障。 |
| 自定义飞行区 | 云端可将自定义作业区和自定义限飞区同步到项目机场，使飞行器在任务中遵守区域约束。 |
| 蛙跳任务 | Dock 2 和 Dock 3 可执行从一个机场起飞、在另一个机场降落的任务。 |

## 安全与运维要点

- 多个机场功能直接关联 [[Concepts/Flight Safety Requirements|飞行安全要求]]，
  尤其是 HMS、固件升级、远程日志、远程调试、最后断连位置和任务记录。
- 航线任务和指令飞行支持模拟器。来源提醒，模拟器执行不会使能 RTK；模拟后
  继续开展室外任务仍需确保 RTK 信号稳定。
- 对航线执行而言，如果云服务无法访问公网，需要实现配置更新能力，下发云服务
  可访问的 NTP 服务 URL，否则定时任务可能无法正常执行。
- AI 识别 SEI 当前文档说明仅可通过 Agora 和 WebRTC/WHIP 直播方式获取，并非
  所有直播协议都支持。

## 关系

机场功能集与 [[Concepts/Pilot Feature Sets|Pilot 功能集]] 互补。Pilot 功能
侧重 DJI Pilot 2 作为面向用户的网关和 Webview 环境；机场功能侧重无人值守
作业、远程任务执行、维护和高风险操作控制。
