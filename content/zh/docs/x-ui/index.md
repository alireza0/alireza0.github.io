---
title: x-ui
description: 管理 Xray-core 的 Web 面板
---

# x-ui

[x-ui](https://github.com/alireza0/x-ui) 是 [Xray-core](https://github.com/XTLS/Xray-core) 的 Web 面板。你在浏览器中创建入站和客户端，面板负责生成 Xray 配置、统计流量并分发订阅链接。

![入站列表页面](../img/x-ui-inbounds.png){ .shot }

## 功能

- **入站：** VLESS、VMess、Trojan、Shadowsocks、Hysteria、WireGuard、MASQUE、Tunnel（dokodemo-door）、SOCKS、HTTP 和 TUN
- **传输方式：** TCP（RAW）、mKCP、WebSocket、gRPC、HTTPUpgrade、XHTTP 和 XDRIVE
- **安全层：** TLS、REALITY、XTLS Vision、ECH 和 VLESS 加密
- **客户端：** 流量限制、到期时间、首次使用后开始、自动续订和 IP 限制
- **路由：** 出站、规则、平衡器、DNS、WARP 和定时更新 geodata
- **工具：** 订阅、Telegram 机器人、API、备份与恢复
- **界面语言：** 英语、波斯语、俄语、越南语和中文

## 面板页面

| 页面 | 用途 |
| --- | --- |
| 概述 | 服务器负载、Xray 状态与版本、日志、备份 |
| 入站列表 | 入站及其客户端 |
| 出站列表 | 出站、WARP 和连接测试 |
| 路由 | 路由规则和现成的屏蔽项 |
| Xray 设置 | 通用选项、平衡器、DNS、geodata 和原始模板 |
| API 文档 | 当前版本对应的 API 参考 |
| 面板设置 | 访问地址、登录、Telegram 机器人和订阅 |

## 从这里开始

1. [安装面板](install.md)
2. [配置 HTTPS](../security/https.md)
3. [创建入站和客户端](inbounds.md)
4. [开启订阅](subscription.md)
5. [设置路由规则](routing.md)

本指南基于 **1.16.0** 版本。
