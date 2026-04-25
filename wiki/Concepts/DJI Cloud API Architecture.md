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

# DJI Cloud API Architecture

DJI Cloud API follows an edge/gateway/cloud architecture. Aircraft do not connect
directly to a third-party cloud. Instead, DJI Pilot 2 on a remote controller or
DJI Dock acts as the gateway, reports aircraft and payload capabilities, and
maintains cloud-facing communication.

## Layers

- Aircraft and payloads provide flight, sensing, camera, gimbal, and mission
  capabilities.
- Gateway devices, such as remote controllers running DJI Pilot 2 or DJI Dock,
  connect the hardware side to the cloud side.
- The third-party cloud provides MQTT gateway, HTTPS services, WebSocket
  services, object storage, business backends, and front-end applications.
- Business applications can be web pages inside DJI Pilot 2, web consoles, apps,
  or mini-programs built on top of the cloud platform.

## Implementation Consequences

- Cloud integrations need infrastructure before feature work: MQTT, HTTPS,
  WebSocket, object storage, auth, and time sync.
- Pilot-side workflows commonly begin with license verification, token handling,
  module loading, and workspace setup.
- Feature sets are workspace-scoped when they depend on shared state such as map
  elements, waylines, topology, and media.
- Architecture decisions affect safety; production systems should implement the
  safety-related capabilities summarized in [[Concepts/Flight Safety Requirements]].

