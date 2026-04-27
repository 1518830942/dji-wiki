---
title: "API-机场上云-MQTT-机场DJI Dock3组织管理"
source: "https://developer.dji.com/doc/cloud-api-tutorial/cn/api-reference/dock-to-cloud/mqtt/dock/dock3/organization.html"
author:
published:
created: 2026-04-27
description:
tags:
  - "dji"
---
## 组织管理

## Requests

## 设备绑定到组织

**Topic:** thing/product/ *{gateway\_sn}* /requests

**Direction:** up

**Method:** airport\_organization\_bind

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| bind\_devices | 绑定参数列表 | array | {"size": 2, "item\_type": struct} |  |
| »device\_binding\_code | 设备绑定码 | text |  |  |
| »organization\_id | 组织 ID | text |  |  |
| »device\_callsign | 设备在组织中的名称 | text |  |  |
| »sn | 设备序列号（SN） | text |  |  |
| »device\_model\_key | 产品枚举值 | text |  | 参考： [产品支持](https://developer.dji.com/doc/cloud-api-tutorial/cn/overview/product-support.html) |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "bind_devices": [
            {
                "device_binding_code": "device_binding_code",
                "device_callsign": "dock-device-callsign",
                "device_model_key": "3-1-0",
                "organization_id": "organization_id",
                "sn": "dock-sn"
            },
            {
                "device_binding_code": "device_binding_code",
                "device_callsign": "drone-device-callsign",
                "device_model_key": "0-67-0",
                "organization_id": "organization_id",
                "sn": "drone-sn"
            }
        ]
    },
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp:": 1654070968655,
    "method": "airport_organization_bind"
}
```

**Topic:** thing/product/ *{gateway\_sn}* /requests\_reply

**Direction:** down

**Method:** airport\_organization\_bind

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| result | 返回码 | int |  | 非 0 代表错误 |
| output | 输出 | struct |  |  |
| »err\_infos | 错误信息 | array | {"size": 2, "item\_type": struct} |  |
| »»sn | 设备序列号（SN） | text |  |  |
| »»err\_code | 错误码 | int |  |  |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "output": {
            "err_infos": [
                {
                    "err_code": 210231,
                    "sn": "dock-sn"
                },
                {
                    "err_code": 210231,
                    "sn": "drone-sn"
                }
            ]
        },
        "result": 0
    },
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp:": 1654070968655,
    "method": "airport_organization_bind"
}
```

## 查询设备绑定对应的组织信息

**Topic:** thing/product/ *{gateway\_sn}* /requests

**Direction:** up

**Method:** airport\_organization\_get

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| device\_binding\_code | 设备绑定码 | text |  |  |
| organization\_id | 组织 ID | text |  |  |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "device_binding_code": "device_binding_code",
        "organization_id": "organization_id"
    },
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp:": 1654070968655,
    "method": "airport_organization_get"
}
```

**Topic:** thing/product/ *{gateway\_sn}* /requests\_reply

**Direction:** down

**Method:** airport\_organization\_get

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| result | 返回码 | int |  | 非 0 代表错误 |
| output | 输出 | struct |  |  |
| »organization\_name | 组织名称 | text |  |  |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "output": {
            "organization_name": "organization_name"
        },
        "result": 0
    },
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp:": 1654070968655,
    "method": "airport_organization_get"
}
```

## 获取设备绑定信息

**Topic:** thing/product/ *{gateway\_sn}* /requests

**Direction:** up

**Method:** airport\_bind\_status

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| devices | 设备对象集合 | array | {"size": 2, "item\_type": struct} |  |
| »sn | 设备序列号（SN） | text |  |  |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "devices": [
            {
                "sn": "drone-sn"
            },
            {
                "sn": "dock-sn"
            }
        ]
    },
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp:": 1654070968655,
    "method": "airport_bind_status"
}
```

**Topic:** thing/product/ *{gateway\_sn}* /requests\_reply

**Direction:** down

**Method:** airport\_bind\_status

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| result | 返回码 | int |  | 非 0 代表错误 |
| output | 输出 | struct |  |  |
| »bind\_status | 绑定信息 | array | {"size": 2, "item\_type": struct} |  |
| »»sn | 设备序列号（SN） | text |  |  |
| »»is\_device\_bind\_organization | 设备是否绑定到组织 | bool | {"false":"否","true":"是"} |  |
| »»organization\_id | 组织 ID | text |  |  |
| »»organization\_name | 组织名称 | text |  |  |
| »»device\_callsign | 设备在组织中的名称 | text |  |  |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "output": {
            "bind_status": [
                {
                    "device_callsign": "设备组织 callsign",
                    "is_device_bind_organization": true,
                    "organization_id": "12345678",
                    "organization_name": "12345",
                    "sn": "12345"
                },
                {
                    "device_callsign": "设备组织 callsign",
                    "is_device_bind_organization": true,
                    "organization_id": "12345678",
                    "organization_name": "12345",
                    "sn": "12345"
                }
            ]
        },
        "result": 0
    },
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp:": 1654070968655,
    "method": "airport_bind_status"
}
```