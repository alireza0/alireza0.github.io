---
title: API
description: x-ui API 及可运行的示例
---

# API

入站、客户端、出站、路由规则和服务器操作也可以通过 API 完成。面板设置和 Xray 模板不在其中。与你所用版本对应的完整参考见面板的 **API 文档**页面。同一参考还以 OpenAPI 文件形式提供，位于 `xui/API/openapi.json`。

## 登录

API 使用登录会话。以下示例中面板地址为 `https://example.com:20530/abc123/`。

```bash
BASE='https://example.com:20530/abc123'

curl -c cookies.txt -X POST "$BASE/login" \
  --data-urlencode 'username=me' \
  --data-urlencode 'password=secret'

curl -b cookies.txt "$BASE/xui/API/inbounds/"
```

请妥善保管 `cookies.txt`，用完后删除。

所有响应格式相同。请检查 `success`，而不仅是 HTTP 状态码。

```json
{ "success": true, "msg": "", "obj": null }
```

## 主要接口

所有接口均以 `xui/API/` 开头。

| 方法 | 路径 | 用途 |
| --- | --- | --- |
| GET | `inbounds/` | 所有入站 |
| GET | `inbounds/get/:id` | 单个入站 |
| POST | `inbounds/add`、`inbounds/update/:id`、`inbounds/del/:id` | 添加、编辑、删除 |
| POST | `inbounds/addClient` | 添加客户端 |
| POST | `inbounds/updateClient/:clientId` | 编辑客户端 |
| POST | `inbounds/:id/delClient/:clientId` | 删除客户端 |
| GET | `inbounds/getClientTraffics/:email` | 某客户端的流量 |
| POST | `inbounds/:id/resetClientTraffic/:email` | 重置某客户端的流量 |
| POST | `inbounds/onlines` | 在线客户端 |
| GET | `outbounds/` | 所有出站 |
| POST | `outbounds/test` | 测试出站 |
| GET | `routing/` | 所有规则 |
| POST | `routing/save` | 保存规则 |
| GET | `server/status` | 服务器状态 |
| GET | `server/getDb` | 下载数据库 |
| POST | `server/importDB` | 恢复数据库 |
| POST | `server/restartXrayService` | 重启 Xray |

`:clientId` 取决于协议：VLESS 和 VMess 为 UUID，Trojan 为密码，Hysteria 为认证密码，Shadowsocks、WireGuard 和 MASQUE 为电子邮件。

## 添加客户端

`settings` 是一个 JSON **字符串**，而不是对象。时间单位为毫秒，流量单位为字节。下面向入站 `1` 添加一个流量为 50 GB 的客户端：

```bash
curl -b cookies.txt -X POST "$BASE/xui/API/inbounds/addClient" \
  -H 'Content-Type: application/json' \
  -d '{
    "id": 1,
    "settings": "{\"clients\":[{\"id\":\"b831381d-6324-4d53-ad4f-8cda48b30811\",\"email\":\"ali\",\"flow\":\"xtls-rprx-vision\",\"totalGB\":53687091200,\"expiryTime\":0,\"limitIp\":2,\"enable\":true,\"subId\":\"ali-7f3k\"}]}"
  }'
```

## 每晚备份

```bash
curl -fsS -b cookies.txt "$BASE/xui/API/server/getDb" -o "x-ui-$(date +%F).db"
```
