---
type: source
status: active
created: 2026-04-25
updated: 2026-04-25
source_paths:
  - raw/上云API-文档阅读指引.md
  - raw/上云API-安全飞行须知.md
  - raw/上云API-版本发布记录.md
  - raw/基本介绍-产品介绍.md
  - raw/基本介绍-产品支持.md
  - raw/基本介绍-产品架构.md
  - raw/基本概念-HTTPS.md
  - raw/基本概念-JSBridge.md
  - raw/基本概念-MQTT.md
  - raw/基本概念-WebSocket.md
  - raw/基本概念-名词解释.md
  - raw/基本概念-物模型.md
  - raw/Pilot 功能集-Pilot 上云.md
  - raw/Pilot 功能集-地图元素.md
  - raw/Pilot 功能集-媒体管理.md
  - raw/Pilot 功能集-态势感知.md
  - raw/Pilot 功能集-打开第三方 App.md
  - raw/Pilot 功能集-指令飞行和远程控制.md
  - raw/Pilot 功能集-直播功能.md
  - raw/Pilot 功能集-航线管理.md
  - raw/Pilot 功能集-通过 JSBridge 获取日志.md
---

# DJI Cloud API Source Pack

This source pack summarizes the DJI Cloud API markdown documents placed under
`raw/` on 2026-04-25. The documents cover the product model, architecture,
protocols, supported devices, safety requirements, release notes, and DJI Pilot 2
feature sets.

## Durable Takeaways

- [[Concepts/DJI Cloud API]] is meant to reduce the need for custom MSDK app
  development when the core goal is connecting DJI enterprise devices to a third
  party cloud.
- [[Concepts/DJI Cloud API Architecture]] uses gateway devices: aircraft do not
  connect directly to the third-party cloud. DJI Pilot 2 or DJI Dock connects on
  behalf of aircraft and payloads.
- [[Concepts/DJI Cloud API Protocols]] splits responsibilities across HTTPS,
  MQTT, WebSocket, and JSBridge.
- [[Concepts/DJI Cloud API Thing Model]] abstracts hardware capabilities into
  properties, services, and events.
- [[Concepts/Pilot Feature Sets]] groups Pilot-side features such as cloud
  access, situational awareness, map elements, live streaming, media management,
  wayline management, command flight, third-party app launch, and log export.
- [[Concepts/Flight Safety Requirements]] should be treated as mandatory design
  input for production cloud integrations, not as optional documentation.
- [[Concepts/DJI Cloud API Release History]] records that DJI's Cloud API Demo
  projects were announced as end-of-maintenance on 2025-04-10 and that late-2025
  releases added DJI Dock 3 and Matrice 400 related capabilities.

## Source Manifest

| Source file | Main contribution |
| --- | --- |
| `raw/上云API-文档阅读指引.md` | Reading map, feature matrix, and API overview notes. |
| `raw/上云API-安全飞行须知.md` | Safety-critical feature recommendations and firmware-upgrade guidance. |
| `raw/上云API-版本发布记录.md` | Version timeline, demo end-of-maintenance notice, feature additions, and minimum firmware notes. |
| `raw/基本介绍-产品介绍.md` | Product motivation and core design idea. |
| `raw/基本介绍-产品支持.md` | Supported aircraft, controllers, docks, payload identifiers, and enumeration rules. |
| `raw/基本介绍-产品架构.md` | End-to-end cloud architecture and required platform services. |
| `raw/基本概念-HTTPS.md` | HTTP API shape, headers, response format, and Pilot error behavior. |
| `raw/基本概念-JSBridge.md` | Webview/native bridge model for DJI Pilot 2. |
| `raw/基本概念-MQTT.md` | MQTT 5.0 pub/sub model and DJI topic/payload conventions. |
| `raw/基本概念-WebSocket.md` | WebSocket channel and push message format. |
| `raw/基本概念-名词解释.md` | Glossary for products, components, gateway devices, thing models, topology, and online states. |
| `raw/基本概念-物模型.md` | Thing model structure and data trigger mechanisms. |
| `raw/Pilot 功能集-Pilot 上云.md` | Pilot cloud login, token, license, MQTT module load, and workspace setup. |
| `raw/Pilot 功能集-地图元素.md` | Workspace-scoped map element sync across Pilot and web clients. |
| `raw/Pilot 功能集-媒体管理.md` | Media upload flow, fast upload, temporary credentials, and result callback. |
| `raw/Pilot 功能集-态势感知.md` | Device topology and location awareness in a workspace. |
| `raw/Pilot 功能集-打开第三方 App.md` | Launching another Android app from Pilot Webview. |
| `raw/Pilot 功能集-指令飞行和远程控制.md` | Remote control authorization, DRC, payload control, flyto, and one-key takeoff. |
| `raw/Pilot 功能集-直播功能.md` | Live streaming architecture and supported protocols. |
| `raw/Pilot 功能集-航线管理.md` | Wayline file listing, download, upload, duplicate-name checks, and favorites. |
| `raw/Pilot 功能集-通过 JSBridge 获取日志.md` | Encrypted Pilot log collection through JSBridge. |

## Not Ingested As Sources

- `raw/README.md` is local repository guidance.
- `raw/.obsidian/` contains editor state, not domain knowledge.

