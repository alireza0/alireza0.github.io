---
title: x-ui
description: Web panel for managing Xray-core
---

# x-ui

[x-ui](https://github.com/alireza0/x-ui) is a web panel for [Xray-core](https://github.com/XTLS/Xray-core). You create inbounds and clients in the browser, and the panel builds the Xray configuration, counts traffic and hands out subscription links.

![Inbounds page](../img/x-ui-inbounds.png){ .shot }

## What it does

- **Inbounds:** VLESS, VMess, Trojan, Shadowsocks, Hysteria, WireGuard, MASQUE, Tunnel (dokodemo-door), SOCKS, HTTP and TUN
- **Transports:** TCP (RAW), mKCP, WebSocket, gRPC, HTTPUpgrade, XHTTP and XDRIVE
- **Security:** TLS, REALITY, XTLS Vision, ECH and VLESS encryption
- **Clients:** traffic limit, expiry date, start on first use, automatic renewal and an IP limit
- **Routing:** outbounds, rules, balancers, DNS, WARP and scheduled geodata updates
- **Tools:** subscription, Telegram bot, API, backup and restore
- **Languages:** English, Persian, Russian, Vietnamese and Chinese

## Pages in the panel

| Page | Use |
| --- | --- |
| Overview | Server load, Xray state and version, logs, backup |
| Inbounds | Inbounds and their clients |
| Outbounds | Outbounds, WARP and connection tests |
| Routing | Routing rules and ready-made blocks |
| Xray Configs | General options, balancers, DNS, geodata and the raw template |
| API Docs | The API reference for this exact version |
| Panel Settings | Address, login, Telegram bot and subscription |

## Start here

1. [Install the panel](install.md)
2. [Set up HTTPS](../security/https.md)
3. [Create an inbound and clients](inbounds.md)
4. [Turn on the subscription](subscription.md)
5. [Set routing rules](routing.md)

This guide describes version **1.16.0**.
