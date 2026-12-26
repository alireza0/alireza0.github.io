---
title: Which panel?
description: The differences between x-ui and s-ui, and where to start
---

# Which panel?

Both panels do the same job: you create inbounds and users in a web page, and the panel runs the proxy core and counts traffic. The main difference is the core.

| | [x-ui](x-ui/index.md) | [s-ui](s-ui/index.md) |
| --- | --- | --- |
| Core | Xray-core | sing-box |
| A user belongs to | One inbound (link several with the same subscription ID) | Any number of inbounds |
| Only here | XHTTP, mKCP, fallback, VLESS reverse tunnel, VLESS encryption | TUIC, AnyTLS, ShadowTLS, Naive, Snell, Tailscale, SSH and Tor outbounds |
| In both | VLESS, VMess, Trojan, Shadowsocks, REALITY, Hysteria2, WireGuard, WARP | same |
| Subscription formats | Links, Xray JSON | Links, sing-box JSON, Clash |
| Telegram bot | Yes | No |
| IP limit per user | Yes (Linux) | No |
| API | Login session, OpenAPI document | Token, made for scripts |
| Default panel address | Port `54321`, path `/` | Port `2095`, path `/app/` |

## Which one to choose

- **x-ui** if you need XHTTP behind a CDN, fallback, a reverse tunnel between two servers, an IP limit or the Telegram bot.
- **s-ui** if one user should get many protocols in one subscription, if your users have sing-box or Clash apps, or if you want to automate the panel from scripts.
- You can run both on one server as long as they use different ports. Both use `2096` for subscriptions by default, so change one of them.

## Suggested order

1. [Prepare the server](general/server.md): updates, SSH, firewall, domain.
2. Install [x-ui](x-ui/install.md) or [s-ui](s-ui/install.md).
3. [Secure the panel's address](security/https.md) before entering anything sensitive.
4. [Choose a protocol](general/protocols.md) and create the first inbound.
5. Give users a subscription link and one of the [client apps](general/clients.md).

This documentation describes x-ui 1.16.0 and s-ui 1.7.0. Older versions may lack some of the options.
