---
type: concept
status: active
created: 2026-04-25
updated: 2026-04-25
sources:
  - raw/基本概念-HTTPS.md
  - raw/基本概念-JSBridge.md
  - raw/基本概念-MQTT.md
  - raw/基本概念-WebSocket.md
  - raw/上云API-文档阅读指引.md
---

# DJI Cloud API Protocols

DJI Cloud API divides integration responsibilities across four protocol surfaces:
HTTPS, MQTT, WebSocket, and JSBridge.

## Protocol Roles

| Surface | Role |
| --- | --- |
| HTTPS | Short request/response APIs for business data, file metadata, credentials, lists, callbacks, and Pilot Webview requests. |
| MQTT | Long-lived pub/sub messaging for device registration, lifecycle, thing-model properties, services, events, dock features, live commands, and DRC traffic. |
| WebSocket | Push channel for Pilot-side notifications such as topology updates and map-element refresh messages. |
| JSBridge | Local bridge between DJI Pilot 2 native capabilities and the H5 page running inside Pilot Webview. |

## HTTPS Notes

HTTPS endpoints follow a structured URI format with module, API version, resource
path, and optional query string. Requests use JSON and may include headers such
as `X-Auth-Token`, `X-Device-ID`, `X-Firmware-Version`, and `X-Request-ID`.
Responses use a `code`, `message`, and `data` shape.

## MQTT Notes

MQTT is used as the IoT messaging backbone. DJI topic prefixes include `sys/`
for base cloud features and `thing/` for thing-model properties, services, and
events. Payloads commonly include `tid`, `bid`, `method`, `data`, and
`timestamp`.

## JSBridge Notes

JSBridge is the required bridge for Pilot Webview pages to call native Pilot
capabilities, including license verification, module loading, token access,
workspace setup, live streaming, map modules, media modules, mission modules,
third-party app launch, and log export.

