---
title: "API-机场上云-MQTT-机场DJI Dock3固件升级"
source: "https://developer.dji.com/doc/cloud-api-tutorial/cn/api-reference/dock-to-cloud/mqtt/dock/dock3/firmware.html"
author:
published:
created: 2026-04-27
description:
tags:
  - "dji"
---
## 固件升级

## Event

## 固件升级进度

**Topic:** thing/product/ *{gateway\_sn}* /events

**Direction:** up

**Method:** ota\_progress

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| result | 返回码 | int |  | 非 0 代表错误 |
| output | 输出 | struct |  |  |
| »status | 任务状态 | enum\_string | {"canceled":"取消或终止","failed":"失败","in\_progress":"执行中","ok":"执行成功","paused":"暂停","rejected":"拒绝","sent":"已下发","timeout":"超时"} |  |
| »progress | 进度 | struct |  |  |
| »»percent | 进度百分比 | int | {"max":"100","min":"0","step":"1","unit\_name":"百分比 / %"} |  |
| »»current\_step | 当前步骤 | enum\_string | {"download\_firmware":"下载固件","upgrade\_firmware":"更新固件"} |  |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "output": {
            "progress": {
                "percent": 10,
                "current_step": "download_firmware"
            },
            "status": "in_progress"
        },
        "result": 0
    },
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp": 1654070968655,
    "method": "ota_progress"
}
```

## Service

## 固件升级

**Topic:** thing/product/ *{gateway\_sn}* /services

**Direction:** down

**Method:** ota\_create

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| devices | 固件升级设备集合 | array | {"size": 2, "item\_type": struct} |  |
| »sn | 设备序列号（SN） | text | {"length":"10240"} |  |
| »product\_version | 固件版本 | text | {"length":"10240"} |  |
| »file\_url | 固件文件下载地址 | text | {"length":"10240"} |  |
| »md5 | 固件文件 MD5 | text | {"length":"10240"} |  |
| »file\_size | 固件文件大小 | int |  |  |
| »file\_name | 固件文件名称 | text |  |  |
| »firmware\_upgrade\_type | 固件升级类型 | enum\_int | {"2":"一致性升级","3":"普通升级","4":"PSDK升级"} |  |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "devices": [
            {
                "file_name": "wm245_1.00.223.zip",
                "file_size": 653467234,
                "file_url": "https://s3.com/xxx.zip",
                "firmware_upgrade_type": 2,
                "md5": "abcdefabcdefabcdef",
                "product_version": "1.00.223",
                "sn": "drone_sn"
            },
            {
                "firmware_upgrade_type": 3,
                "product_version": "1.00.223",
                "sn": "dock_sn"
            }
        ]
    },
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp": 1654070968655,
    "method": "ota_create"
}
```

**Topic:** thing/product/ *{gateway\_sn}* /services\_reply

**Direction:** up

**Method:** ota\_create

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| result | 返回码 | int |  | 非 0 代表错误 |
| output | 输出 | struct |  |  |
| »status | 任务状态 | enum\_string | {"canceled":"取消或终止","failed":"失败","in\_progress":"执行中","ok":"执行成功","paused":"暂停","rejected":"拒绝","sent":"已下发","timeout":"超时"} |  |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "output": {
            "status": "in_progress"
        },
        "result": 0
    },
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp": 1654070968655,
    "method": "ota_create"
}
```