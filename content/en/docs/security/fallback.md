---
title: Fallback
description: Several services and a real website behind one port in Xray
---

# Fallback

Fallback is a feature of Xray, so this page applies to **x-ui**. One inbound listens on port `443`. If the visitor is a valid user, the connection goes on. If not, Xray passes it **unchanged** to another service, such as a real website.

<div class="flow"><span>Visitor</span><span>Xray on 443<br><small>TLS + VLESS or Trojan</small></span><span>Valid user → internet<br>Path <code>/ws</code> → inner inbound<br>Everything else → website</span></div>

## What it is good for

1. **One port for everything.** Traffic on a known port such as `443` attracts less attention than several unusual ports.
2. **An answer to active probing.** A bot that connects sees an ordinary website with a valid certificate.
3. **Several protocols together.** Each path leads to its own inbound.

## Conditions

- The main inbound must be **VLESS or Trojan**, over **TCP (RAW)** with **TLS**.
- The services behind it must have **no TLS**, because the main inbound has already removed it.
- Selecting by path works only with HTTP/1.1. Remove `h2` from the main inbound's ALPN and leave `http/1.1`. WebSocket and HTTPUpgrade are suitable for paths.

!!! note "REALITY does this itself"
    With REALITY, unknown visitors are passed to the target website, so you usually do not need fallback.

## Example

VLESS with Vision on `443`, VLESS over WebSocket on the path `/ws`, and an nginx website for everyone else.

### 1. The website

Let nginx listen only inside the server:

```nginx title="/etc/nginx/conf.d/fallback.conf"
server {
    listen 127.0.0.1:8080;
    server_name _;
    root /var/www/html;
}
```

Put a normal-looking website in `/var/www/html`. The default nginx page looks suspicious.

### 2. The inner inbound

In x-ui, create a VLESS inbound: **Listen IP** `127.0.0.1`, port `10001`, WebSocket with the path `/ws`, security **none**.

### 3. The main inbound

Create a VLESS inbound on `443`, TCP (RAW), TLS with your certificate, ALPN `http/1.1`, flow `xtls-rprx-vision` for the users. Under **Fallbacks** add two rows:

| Path | Dest |
| --- | --- |
| `/ws` | `10001` |
| empty | `8080` |

Rows with a path come first. The row without a path is for everything else. A number alone means a port on this same server.

The same in Xray's configuration:

```json title="Inbounds"
{
  "inbounds": [
    {
      "tag": "main",
      "port": 443,
      "protocol": "vless",
      "settings": {
        "clients": [
          { "id": "b831381d-6324-4d53-ad4f-8cda48b30811", "flow": "xtls-rprx-vision" }
        ],
        "decryption": "none",
        "fallbacks": [
          { "path": "/ws", "dest": 10001 },
          { "dest": 8080 }
        ]
      },
      "streamSettings": {
        "network": "raw",
        "security": "tls",
        "tlsSettings": {
          "alpn": ["http/1.1"],
          "certificates": [
            {
              "certificateFile": "/root/cert/example.com/fullchain.pem",
              "keyFile": "/root/cert/example.com/privkey.pem"
            }
          ]
        }
      }
    },
    {
      "tag": "inner-ws",
      "listen": "127.0.0.1",
      "port": 10001,
      "protocol": "vless",
      "settings": {
        "clients": [{ "id": "5783a3e7-e373-51cd-8642-c83782b807c5" }],
        "decryption": "none"
      },
      "streamSettings": {
        "network": "ws",
        "wsSettings": { "path": "/ws" }
      }
    }
  ],
  "outbounds": [{ "protocol": "freedom", "tag": "direct" }]
}
```

### 4. The inner inbound's link

The inner inbound's own link points to `127.0.0.1` without TLS, so users cannot use it. Add an **External Proxy** to it with TLS, the domain and port `443`.

If you write `@name` in **Listen IP** instead of an address, x-ui finds the main inbound itself and makes the right link in the subscription. In the main inbound, write `@name` as **Dest** too. This works only on Linux.

## Test

```bash
curl -I https://example.com/       # the website must answer
curl -I https://example.com/ws     # an error from the inner inbound, not the website
```

## nginx in front instead

You can also put nginx on `443` and let it pass a path to Xray. That is useful when the server already has websites. You then lose Vision, because nginx removes the TLS.

For more, read [Fallback in the Xray documentation](https://xtls.github.io/en/config/features/fallback.html).
