---
title: s-ui
description: 管理 sing-box 的 Web 面板
---

# s-ui

[s-ui](https://github.com/alireza0/s-ui) 是 [sing-box](https://sing-box.sagernet.org/) 的 Web 面板。在 s-ui 中，客户端与入站相互独立：一个人只需创建一次，选择任意数量的入站，所有配置都通过一个订阅链接送达。

![主页](../img/s-ui-main.png){ .shot }

## 功能

- **入站：** VLESS、VMess、Trojan、Shadowsocks、Hysteria、Hysteria2、TUIC、AnyTLS、ShadowTLS、Naive、Snell、Mixed、SOCKS、HTTP、TUN、Redirect、TProxy、Direct 和 Cloudflared
- **节点（Endpoints）：** WireGuard、WARP、Tailscale、OpenVPN 和 OpenConnect
- **客户端：** 流量、到期时间、延迟启动、周期重置、分组和批量操作
- **订阅：** 一个地址提供链接、sing-box JSON 和 Clash
- **路由：** 规则、规则集、DNS，以及 selector 和 URL-test 出站
- **工具：** 流量图表、实时连接、变更日志、API 令牌和面板内更新

## 面板页面

| 页面 | 用途 |
| --- | --- |
| 主页 | 系统状态、内核状态、日志、备份 |
| 入站管理 | 等待用户连接的端口 |
| 用户管理 | 用户、其限额和链接 |
| 出站管理 | 流量离开服务器的途径 |
| 节点管理 | WireGuard、WARP、Tailscale 等 |
| 服务管理 | DERP、Resolved 和 SSM API 等附加服务 |
| TLS 设置 | 证书、REALITY 密钥和证书提供者，可在多个入站间共享 |
| 基础信息 | 日志、NTP、Clash API 及其他内核选项 |
| 路由列表 | 路由规则、规则集、默认出站和默认 DNS 解析器 |
| DNS | DNS 服务器和规则 |
| 管理员 | 管理员账户、变更日志和 API 令牌 |
| 设置 | 面板地址和订阅 |

## 从这里开始

1. [安装面板](install.md)
2. [配置 HTTPS](../security/https.md)
3. [创建 TLS 对象、入站和客户端](inbounds.md)
4. [分发订阅链接](subscription.md)
5. [设置路由规则](routing.md)

本指南基于 **1.7.0** 版本。
