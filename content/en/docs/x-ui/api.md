---
title: API
description: The x-ui API with working examples
---

# API

Inbounds, clients, outbounds, routing rules and server actions are also available through the API. Panel settings and the Xray template are not part of it. The full reference for your version is on the **API Docs** page of the panel. The same reference is available as an OpenAPI file at `xui/API/openapi.json`.

## Log in

The API uses the login session. In these examples the panel's address is `https://example.com:20530/abc123/`.

```bash
BASE='https://example.com:20530/abc123'

curl -c cookies.txt -X POST "$BASE/login" \
  --data-urlencode 'username=me' \
  --data-urlencode 'password=secret'

curl -b cookies.txt "$BASE/xui/API/inbounds/"
```

Keep `cookies.txt` private and delete it after use.

Every answer has the same form. Check `success`, not only the HTTP code.

```json
{ "success": true, "msg": "", "obj": null }
```

## Main routes

All of them begin with `xui/API/`.

| Method | Path | Use |
| --- | --- | --- |
| GET | `inbounds/` | All inbounds |
| GET | `inbounds/get/:id` | One inbound |
| POST | `inbounds/add`, `inbounds/update/:id`, `inbounds/del/:id` | Add, edit, delete |
| POST | `inbounds/addClient` | Add a client |
| POST | `inbounds/updateClient/:clientId` | Edit a client |
| POST | `inbounds/:id/delClient/:clientId` | Delete a client |
| GET | `inbounds/getClientTraffics/:email` | A client's traffic |
| POST | `inbounds/:id/resetClientTraffic/:email` | Reset a client's traffic |
| POST | `inbounds/onlines` | Clients that are online |
| GET | `outbounds/` | All outbounds |
| POST | `outbounds/test` | Test an outbound |
| GET | `routing/` | All rules |
| POST | `routing/save` | Save the rules |
| GET | `server/status` | Server state |
| GET | `server/getDb` | Download the database |
| POST | `server/importDB` | Restore a database |
| POST | `server/restartXrayService` | Restart Xray |

`:clientId` depends on the protocol: the UUID for VLESS and VMess, the password for Trojan, the auth password for Hysteria, and the email for Shadowsocks, WireGuard and MASQUE.

## Add a client

`settings` is a JSON **string**, not an object. The time is in milliseconds and the traffic in bytes. This adds a client with 50 GB to inbound `1`:

```bash
curl -b cookies.txt -X POST "$BASE/xui/API/inbounds/addClient" \
  -H 'Content-Type: application/json' \
  -d '{
    "id": 1,
    "settings": "{\"clients\":[{\"id\":\"b831381d-6324-4d53-ad4f-8cda48b30811\",\"email\":\"ali\",\"flow\":\"xtls-rprx-vision\",\"totalGB\":53687091200,\"expiryTime\":0,\"limitIp\":2,\"enable\":true,\"subId\":\"ali-7f3k\"}]}"
  }'
```

## Nightly backup

```bash
curl -fsS -b cookies.txt "$BASE/xui/API/server/getDb" -o "x-ui-$(date +%F).db"
```
