---
title: 选择哪个面板？
description: x-ui 与 s-ui 的区别，以及从哪里开始
---

# 选择哪个面板？

两款面板做的是同一件事：你在网页中创建入站和用户，面板负责运行代理内核并统计流量。主要区别在于内核。

| | [x-ui](x-ui/index.md) | [s-ui](s-ui/index.md) |
| --- | --- | --- |
| 内核 | Xray-core | sing-box |
| 一个用户属于 | 一个入站（用相同的订阅 ID 可关联多个） | 任意数量的入站 |
| 独有功能 | XHTTP、mKCP、回落、VLESS 反向隧道、VLESS 加密 | TUIC、AnyTLS、ShadowTLS、Naive、Snell、Tailscale、SSH 和 Tor 出站 |
| 两者都支持 | VLESS、VMess、Trojan、Shadowsocks、REALITY、Hysteria2、WireGuard、WARP | 同左 |
| 订阅格式 | 链接、Xray JSON | 链接、sing-box JSON、Clash |
| Telegram 机器人 | 有 | 无 |
| 按用户限制 IP | 有（Linux） | 无 |
| API | 登录会话，提供 OpenAPI 文档 | 令牌认证，专为脚本设计 |
| 面板默认地址 | 端口 `54321`，路径 `/` | 端口 `2095`，路径 `/app/` |

## 如何选择

- **x-ui**：如果你需要套 CDN 的 XHTTP、回落、两台服务器之间的反向隧道、IP 限制或 Telegram 机器人。
- **s-ui**：如果希望一个用户在一个订阅中获得多种协议，用户使用 sing-box 或 Clash 类软件，或者你想用脚本自动化管理面板。
- 只要端口不同，两者可以装在同一台服务器上。两者订阅默认都使用 `2096`，因此需要修改其中一个。

## 建议的步骤

1. [准备服务器](general/server.md)：系统更新、SSH、防火墙、域名。
2. 安装 [x-ui](x-ui/install.md) 或 [s-ui](s-ui/install.md)。
3. 在输入任何敏感信息之前，先[保护好面板的访问地址](security/https.md)。
4. [选择协议](general/protocols.md)并创建第一个入站。
5. 把订阅链接和一款[客户端软件](general/clients.md)交给用户。

本文档基于 x-ui 1.16.0 和 s-ui 1.7.0 编写。较旧的版本可能缺少部分选项。
