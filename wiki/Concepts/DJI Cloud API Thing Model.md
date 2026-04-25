---
type: concept
status: active
created: 2026-04-25
updated: 2026-04-25
sources:
  - raw/基本概念-物模型.md
  - raw/基本概念-名词解释.md
  - raw/基本概念-MQTT.md
---

# DJI Cloud API Thing Model

The DJI Cloud API thing model represents hardware capabilities as cloud-readable
JSON. It lets the cloud reason about aircraft, cameras, docks, controllers, and
payloads through a consistent schema instead of device-specific internal logic.

## Structure

A product thing model contains four main sections:

- `profile`: what the product is.
- `properties`: runtime states such as aircraft attitude, battery level, or
  camera mode.
- `services`: externally callable capabilities and methods.
- `events`: notifications and alarms produced by the device.

## Data Trigger Mechanisms

- Properties can be pushed at a fixed rate.
- Properties can be pushed only when values change.
- Properties can be read on demand by the cloud.
- Services are triggered by cloud-side calls.
- Events are actively reported by the device when matching conditions occur.

## Why It Matters

The model reduces repeated adaptation work across products. If common properties,
services, and events stay stable, a cloud platform can reuse business logic and
UI components across devices and newly supported products. Product support and
identity details are tracked in [[Concepts/DJI Product Support]].

