---
title: "API-机场上云-MQTT-机场DJI Dock3媒体管理"
source: "https://developer.dji.com/doc/cloud-api-tutorial/cn/api-reference/dock-to-cloud/mqtt/dock/dock3/media.html"
author:
published:
created: 2026-04-27
description:
tags:
  - "dji"
---
## 媒体管理

## Event

## 媒体文件上传优先级上报

**Topic:** thing/product/ *{gateway\_sn}* /events

**Direction:** up

**Method:** highest\_priority\_upload\_flighttask\_media

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| flight\_id | 任务 ID | text |  | 目前优先级最高的任务 ID |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "flight_id": "xxx"
    },
    "gateway": "xxx",
    "need_reply": 1,
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp:": 1654070968655,
    "method": "highest_priority_upload_flighttask_media"
}
```

## 媒体文件上传结果上报

**Topic:** thing/product/ *{gateway\_sn}* /events

**Direction:** up

**Method:** file\_upload\_callback

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| file | 文件信息 | struct |  |  |
| »object\_key | 文件在对象存储桶的 Key | text |  |  |
| »path | 文件的业务路径 | text |  |  |
| »name | 文件名称 | text |  |  |
| »ext | 文件扩展内容 | struct |  |  |
| »»flight\_id | 任务 ID | text |  |  |
| »»drone\_model\_key | 飞行器产品枚举值 | text |  |  |
| »»payload\_model\_key | 负载产品枚举值 | text |  |  |
| »»is\_original | 是否为原图 | bool | {"0":"否","1":"是"} |  |
| »metadata | 媒体元数据 | struct |  |  |
| »»gimbal\_yaw\_degree | 云台偏航角 | float |  |  |
| »»absolute\_altitude | 拍摄绝对高度 | float |  |  |
| »»relative\_altitude | 拍摄相对高度 | float |  |  |
| »»create\_time | 媒体拍摄时间 | date | {"format":"iso8601"} |  |
| »»shoot\_position | 拍摄位置 | struct |  |  |
| »»»lat | 拍摄位置纬度 | float |  |  |
| »»»lng | 拍摄位置经度 | float |  |  |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "file": {
            "cloud_to_cloud_id": "DEFAULT",
            "ext": {
                "drone_model_key": "0-67-0",
                "flight_id": "xxx",
                "is_original": true,
                "payload_model_key": "0-67-0"
            },
            "metadata": {
                "absolute_altitude": 56.311,
                "create_time": "2021-05-10 16:04:20",
                "gimbal_yaw_degree": "-91.40",
                "relative_altitude": 41.124,
                "shoot_position": {
                    "lat": 22.1,
                    "lng": 122.5
                }
            },
            "name": "dog.jpeg",
            "object_key": "object_key",
            "path": "xxx"
        }
    },
    "gateway": "xxx",
    "method": "file_upload_callback",
    "need_reply": 1,
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp": 1654070968655
}
```

## Service

## 调整上传的文件为最高优先级

**Topic:** thing/product/ *{gateway\_sn}* /services

**Direction:** down

**Method:** upload\_flighttask\_media\_prioritize

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| flight\_id | 任务 ID | text |  | 需要最高优先级上传的任务 |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "flight_id": "xxx"
    },
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp:": 1654070968655,
    "method": "upload_flighttask_media_prioritize"
}
```

**Topic:** thing/product/ *{gateway\_sn}* /services\_reply

**Direction:** up

**Method:** upload\_flighttask\_media\_prioritize

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| result | 返回码 | int |  | 非 0 代表错误 |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "result": 0
    },
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp:": 1654070968655,
    "method": "upload_flighttask_media_prioritize"
}
```

## Requests

## 获取上传临时凭证

**Topic:** thing/product/ *{gateway\_sn}* /requests

**Direction:** up

**Method:** storage\_config\_get

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| module | 模块枚举值 | enum\_int | {"0":"媒体"} |  |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "module": 0
    },
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp:": 1654070968655,
    "method": "storage_config_get"
}
```

**Topic:** thing/product/ *{gateway\_sn}* /requests\_reply

**Direction:** down

**Method:** storage\_config\_get

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| result | 返回码 | int |  | 非 0 代表错误 |
| output | 输出 | struct |  |  |
| »bucket | 对象存储桶名称 | text |  |  |
| »credentials | 凭证信息 | struct |  |  |
| »»access\_key\_id | 访问密钥 ID | text |  |  |
| »»access\_key\_secret | 秘密访问密钥 | text |  |  |
| »»expire | 访问密钥过期时间 | int | {"step":"1","unit\_name":"秒 / s"} |  |
| »»security\_token | 会话凭证 | text |  |  |
| »endpoint | 对外服务的访问域名 | text |  |  |
| »provider | 云厂商枚举值 | enum\_string | {"ali":"阿里云","aws":"亚马逊云","minio":"minio"} |  |
| »region | 数据中心所在的地域 | text |  |  |
| »object\_key\_prefix | 对象存储桶的 Key 的前缀 | text |  |  |

**Example:**

```json
{
    "bid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "data": {
        "output": {
            "bucket": "bucket_name",
            "credentials": {
                "access_key_id": "access_key_id",
                "access_key_secret": "access_key_secret",
                "expire": 3600,
                "security_token": "security_token"
            },
            "endpoint": "https://oss-cn-hangzhou.aliyuncs.com",
            "object_key_prefix": "b4cfaae6-bd9d-4cd0-8472-63b608c3c581",
            "provider": "ali",
            "region": "hz"
        },
        "result": 0
    },
    "tid": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxx",
    "timestamp:": 1654070968655,
    "method": "storage_config_get"
}
```