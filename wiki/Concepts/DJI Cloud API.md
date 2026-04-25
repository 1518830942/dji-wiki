---
type: concept
status: active
created: 2026-04-25
updated: 2026-04-25
sources:
  - raw/基本介绍-产品介绍.md
  - raw/上云API-文档阅读指引.md
  - raw/基本介绍-产品架构.md
---

# DJI Cloud API

DJI Cloud API is a DJI enterprise integration model for connecting drones,
payloads, remote controllers, and docks to a third-party cloud without requiring
developers to build a fully custom mobile app on top of MSDK.

The core idea is to let developers focus on cloud-side business workflows while
DJI Pilot 2 or DJI Dock handles gateway responsibilities. DJI exposes hardware
capabilities through standard protocols and a device abstraction layer rather
than forcing each cloud integration to directly adapt low-level flight-control
details.

## Design Principles

- Use common protocols: see [[Concepts/DJI Cloud API Protocols]].
- Model device capabilities consistently: see [[Concepts/DJI Cloud API Thing Model]].
- Route aircraft cloud access through gateways: see [[Concepts/DJI Cloud API Architecture]].
- Reuse DJI Pilot 2 Webview and JSBridge when the integration is Pilot-side: see
  [[Concepts/Pilot Feature Sets]].
- Treat product and firmware compatibility as a first-class input: see
  [[Concepts/DJI Product Support]] and [[Concepts/DJI Cloud API Release History]].

## Open Questions

- Which subset of Pilot-side features matters for the intended application?
- Does the deployment target need WAN-isolated operation, which affects NTP and
  configuration-update requirements?
- Which supported product combinations and minimum firmware versions are in
  scope?

