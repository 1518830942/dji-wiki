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
---

# Pilot Feature Sets

Pilot feature sets describe how a third-party cloud works with DJI Pilot 2
through Webview, JSBridge, HTTPS, MQTT, WebSocket, and object storage.

## Cloud Access Flow

Pilot cloud access starts with a DJI developer Cloud API application and
license credentials. The H5 page verifies the license through JSBridge, handles
token state, loads required modules, connects MQTT, and sets workspace/platform
information. Workspace setup is a prerequisite for several shared features.

## Feature Map

| Feature | Main integration pattern |
| --- | --- |
| Map elements | Workspace-scoped point/line/polygon and observation sync between Pilot and web clients; WGS84 coordinates may need map-provider conversion. |
| Situational awareness | Device topology and location sharing in a workspace, pushed to Pilot maps. |
| Media management | Aircraft media is downloaded to controller or dock storage, then uploaded to third-party object storage with fast-upload and temporary credential flows. |
| Live streaming | Video from aircraft payloads or docks is forwarded through Pilot 2 or Dock to third-party streaming infrastructure. Supported source docs mention Agora, RTMP, RTSP, GB28181, and WebRTC/WHIP context. |
| Wayline management | Cloud wayline list/download/upload, duplicate-name checks, upload result callbacks, and favorites. Editing a cloud-downloaded wayline locally creates a new local wayline that should be renamed before upload. |
| Command flight and remote control | Cloud-side remote control requires controller authorization. DRC uses MQTT topics and can include flight control, payload control, flyto, and one-key takeoff. |
| Third-party app launch | Pilot Webview can launch an Android app through a URL scheme. |
| Log export | JSBridge can provide log paths and encryption-key control so logs can be uploaded and decrypted for diagnosis. |

## Implementation Dependencies

- Feature modules usually require JSBridge module loading.
- Many Pilot-side features require `workspaceId`.
- WebSocket is used for push or refresh notifications in collaborative features.
- Object storage is required for media and wayline transfer flows.
- Safety-sensitive remote control should be designed with [[Concepts/Flight Safety Requirements]] in mind.

