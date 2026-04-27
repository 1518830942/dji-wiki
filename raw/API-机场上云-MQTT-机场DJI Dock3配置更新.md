---
title: "API-机场上云-MQTT-机场DJI Dock3配置更新"
source: "https://developer.dji.com/doc/cloud-api-tutorial/cn/api-reference/dock-to-cloud/mqtt/dock/dock3/config.html"
author:
published:
created: 2026-04-27
description:
tags:
  - "dji"
---
## 配置更新

- [获取配置](https://developer.dji.com/doc/cloud-api-tutorial/cn/api-reference/dock-to-cloud/mqtt/dock/dock3/config.html#%E8%8E%B7%E5%8F%96%E9%85%8D%E7%BD%AE)

## Requests

## 获取配置

**Topic:** thing/product/ *{gateway\_sn}* /requests

**Direction:** up

**Method:** config

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| config\_type | 配置类型 | enum\_string | {"json":"json 格式"} |  |
| config\_scope | 配置范围 | enum\_string | {"product":"产品维度"} |  |

**Example:**

```json
{
    "bid": "42a19f36-5117-4520-bd13-fd61d818d52e",
    "data": {
        "config_scope": "product",
        "config_type": "json"
    },
    "gateway": "sn",
    "tid": "6a7bfe89-c386-4043-b600-b518e10096cc",
    "timestamp": 1667803298000,
    "method": "config"
}
```

**Topic:** thing/product/ *{gateway\_sn}* /requests\_reply

**Direction:** down

**Method:** config

**Data:**

| Column | Name | Type | constraint | Description |
| --- | --- | --- | --- | --- |
| ntp\_server\_host | NTP 服务 Host | text | {"length":""} |  |
| app\_id | 在 [开发者网站](https://developer.dji.com/user/apps/#all) 创建的 App 的 ID | text | {"length":""} |  |
| app\_key | 在 [开发者网站](https://developer.dji.com/user/apps/#all) 创建的 App 的 Key | text | {"length":""} |  |
| app\_license | 在 [开发者网站](https://developer.dji.com/user/apps/#all) 创建的 App 的 License | text | {"length":""} |  |
| ntp\_server\_port | NTP 服务端口号 | int | {"max":"","min":"","step":"","unit\_name":null} | 若请求中没有本字段，NTP 默认端口号为 123 |

**Example:**

```json
{
    "bid": "42a19f36-5117-4520-bd13-fd61d818d52e",
    "data": {
        "app_id": "123456",
        "app_key": "app_key",
        "app_license": "app_license",
        "ntp_server_host": "host_url",
        "ntp_server_port": 456
    },
    "gateway": "sn",
    "tid": "6a7bfe89-c386-4043-b600-b518e10096cc",
    "timestamp": 1667803298000,
    "method": "config"
}
```