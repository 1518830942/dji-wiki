---
type: concept
status: active
created: 2026-04-25
updated: 2026-04-25
sources:
  - raw/上云API-安全飞行须知.md
---

# Flight Safety Requirements

DJI's safety notice strongly recommends implementing several cloud-side
capabilities to preserve maintenance support, incident analysis, and operational
stability for Cloud API deployments.

## Recommended Critical Capabilities

- Remote log collection.
- Remote firmware upgrade.
- HMS health alarm handling.
- Remote debugging.
- Displaying the aircraft's last disconnected location by requiring latitude and
  longitude OSD reporting through the dock or controller.
- Persisting planned-library task records after task distribution.

## Firmware Maintenance

The source recommends encouraging customers to upgrade docks and aircraft when
new firmware is released. Firmware versions should be checked from official DJI
product download pages and cross-checked with [[Concepts/DJI Cloud API Release History]].

## Design Implication

Do not treat flight-safety support as a later add-on. It affects observability,
maintenance, incident response, and customer support obligations for production
Cloud API systems.

