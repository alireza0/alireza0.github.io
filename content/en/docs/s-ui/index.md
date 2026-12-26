---
title: s-ui
description: Web panel for managing sing-box
---

# s-ui

[s-ui](https://github.com/alireza0/s-ui) is a web panel for [sing-box](https://sing-box.sagernet.org/). In s-ui a client is separate from the inbounds: you create a person once, choose any number of inbounds, and everything arrives in one subscription link.

![Home page](../img/s-ui-main.png){ .shot }

## What it does

- **Inbounds:** VLESS, VMess, Trojan, Shadowsocks, Hysteria, Hysteria2, TUIC, AnyTLS, ShadowTLS, Naive, Snell, Mixed, SOCKS, HTTP, TUN, Redirect, TProxy, Direct and Cloudflared
- **Endpoints:** WireGuard, WARP, Tailscale, OpenVPN and OpenConnect
- **Clients:** volume, expiry date, delayed start, periodic reset, groups and bulk actions
- **Subscription:** links, sing-box JSON and Clash from one address
- **Routing:** rules, rule-sets, DNS, and selector and URL-test outbounds
- **Tools:** traffic charts, live sessions, a change log, API tokens and in-panel updates

## Pages in the panel

| Page | Use |
| --- | --- |
| Home | System state, core state, logs, backup |
| Inbounds | Ports that wait for users |
| Clients | People, their limits and links |
| Outbounds | Ways out of the server |
| Endpoints | WireGuard, WARP, Tailscale and similar |
| Services | Side services such as DERP, Resolved and SSM API |
| TLS Settings | Certificates, REALITY keys and certificate providers, shared between inbounds |
| Basics | Log, NTP, Clash API and other core options |
| Rules | Routing rules, rule-sets, default outbound and default DNS resolver |
| DNS | DNS servers and rules |
| Admins | Admin accounts, change log and API tokens |
| Settings | Panel address and subscription |

## Start here

1. [Install the panel](install.md)
2. [Set up HTTPS](../security/https.md)
3. [Create a TLS object, an inbound and a client](inbounds.md)
4. [Give out the subscription link](subscription.md)
5. [Set routing rules](routing.md)

This guide describes version **1.7.0**.
