---
title: API
description: The s-ui token API with working examples
---

# API

The API under `apiv2` is made for scripts. It uses a token instead of a login.

## Token

1. Open **Admins** and then **API Tokens**.
2. Create a token and set how many days it stays valid.
3. Copy it. It is shown only once.

A token has the full rights of its admin. Keep it like a password.

```bash
SUI='https://example.com:2095/app/apiv2'
TOKEN='your-token'

curl -s -H "Token: $TOKEN" "$SUI/clients"
```

Every answer has this form. **Errors also come with HTTP 200**, so check `success`.

```json
{ "success": true, "msg": "", "obj": null }
```

## Reading

| Path | Result |
| --- | --- |
| `clients`, `inbounds` | All, or one with `?id=7`. The list of all clients has no `config` or `links` |
| `outbounds`, `endpoints`, `services`, `tls` | All objects of this kind |
| `rules`, `dnsservers`, `dnsrules` | Routing rules, DNS servers and DNS rules |
| `config`, `settings` | Base core configuration, panel settings |
| `onlines` | What is online now |
| `sessions?resource=user&tag=ali` | A client's open connections |
| `stats?resource=user&tag=ali&limit=100` | Traffic history of the last `limit` hours |
| `status?r=cpu,mem,net,sys,sbd` | Server and core state |
| `logs?c=50&l=warning` | Last lines of the log |
| `changes?k=clients&c=20` | Change log |
| `keypairs?k=reality` | New keys. Also `tls`, `ech`, `wireguard` and others |
| `checkOutbound?tag=germany` | Test of an outbound |
| `getdb?exclude=stats,changes` | Database file |

## Writing

Everything is written with `POST save` and three fields:

| Field | Value |
| --- | --- |
| `object` | `clients`, `tls`, `inbounds`, `outbounds`, `endpoints`, `services`, `rules`, `dnsservers`, `dnsrules`, `config` or `settings` |
| `action` | `new`, `edit` or `del`. `clients` also has `addbulk`, `editbulk` and `delbulk`; `rules` and `dnsrules` also have `addbulk`, `replace` and `sort`. For `settings`: `set` |
| `data` | JSON |

### Add a client

The volume is in bytes and the expiry in Unix seconds. `0` means unlimited.

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  --data-urlencode 'object=clients' \
  --data-urlencode 'action=new' \
  --data-urlencode 'data={"enable":true,"name":"ali-7f3k","inbounds":[1,2],"links":[],"volume":53687091200,"expiry":0,"config":{"vless":{"name":"ali-7f3k","uuid":"b831381d-6324-4d53-ad4f-8cda48b30811","flow":"xtls-rprx-vision"}}}'
```

`links` is required, even when empty. `config` needs a part for each protocol the client uses.

To edit, read the object first (a client with `?id=7`), change it, and send **the whole object** with `action=edit`.

### Delete

The shape of `data` depends on the object:

| Object | `data` | Example |
| --- | --- | --- |
| `clients`, `tls` | the number | `data=7` |
| `inbounds`, `outbounds`, `endpoints`, `services`, `dnsservers` | the tag, as a JSON string | `data="vless-in"` |
| `rules`, `dnsrules` | the number | `data=3` |

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  -d 'object=clients' -d 'action=del' -d 'data=7'

curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  -d 'object=inbounds' -d 'action=del' --data-urlencode 'data="vless-in"'
```

### Rules and DNS

Since 1.7.0 each rule is its own object. A `config` that contains `route.rules`, `dns.servers` or `dns.rules` is refused.

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  --data-urlencode 'object=rules' \
  --data-urlencode 'action=new' \
  --data-urlencode 'data={"name":"block-smtp","rule":{"port":[25],"action":"reject"}}'
```

### Settings

Values are always strings, and you send only what changes.

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  --data-urlencode 'object=settings' \
  --data-urlencode 'action=set' \
  --data-urlencode 'data={"subUpdates":"6","subShowInfo":"true"}'
```

## Other actions

| Path (POST) | Parameter | Use |
| --- | --- | --- |
| `restartSb` | – | Restart the core |
| `restartApp` | – | Restart the panel. The connection may drop |
| `maintenance` | `enable=true` or `false` | Hold the core stopped, or start it |
| `closeSessions` | `u=ali` | Disconnect a client |
| `resetTraffic` | – | Reset **every** client's usage |
| `linkConvert` | `link=vless://…` | Turn a link into an outbound |
| `subConvert` | `link=https://…` | Read the outbounds of a subscription link |
| `delChanges` | – | Delete the whole change log |
| `importdb` | `db` (file) | **Replace** the database |

## Useful scripts

Clients that have used up their volume:

```bash
curl -s -H "Token: $TOKEN" "$SUI/clients" \
  | jq -r '.obj.clients[] | select(.volume > 0 and (.up + .down) >= .volume) | .name'
```

Nightly backup:

```bash
curl -fsS -H "Token: $TOKEN" "$SUI/getdb?exclude=stats,changes" -o "s-ui-$(date +%F).db"
```
