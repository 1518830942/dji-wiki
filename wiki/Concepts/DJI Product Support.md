---
type: concept
status: active
created: 2026-04-25
updated: 2026-04-25
sources:
  - raw/基本介绍-产品支持.md
  - raw/上云API-版本发布记录.md
---

# DJI Product Support

The product-support source defines which DJI enterprise devices can participate
in Cloud API integrations and how products are identified in API data.

## Supported Product Families In Source

- Dock workflows: Matrice 4D/4TD with DJI Dock 3, Matrice 3D/3TD with DJI Dock
  2, and earlier Dock/Matrice combinations.
- Pilot workflows: Matrice 400, Matrice 350 RTK, Matrice 300 RTK, Matrice
  30/30T, DJI Matrice 4E/4T, and Mavic 3 Enterprise series with compatible DJI
  controllers and DJI Pilot 2.
- Payload references include H20/H20T, H20N, H30/H30T, and camera enumeration
  details.

## Identity Rules

- `domain`, `type`, and `sub_type` uniquely identify a device such as aircraft,
  payload, remote controller, or dock.
- `type`, `sub_type`, and `gimbalindex` identify a payload and its mounting
  position.
- `camera_position` is relevant to live camera switching for dock cameras.

## Explicit Exclusions

The source says Cloud API does not support older models such as M200 V2 series,
M200 series, M2E, P4R, and M2EA.

## Maintenance Note

Use [[Concepts/DJI Cloud API Release History]] when checking whether a product or
feature requires a newer firmware baseline than the support overview suggests.

