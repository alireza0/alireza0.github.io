---
title: 选择协议
description: 不同场景适合哪种协议和传输方式
---

# 选择协议

没有哪种协议能在任何地方永远有效。请向用户提供两三种彼此不同的方案，这样当一种被封锁时，另一种仍能连接。较好的组合是一个基于 TCP，一个基于 UDP。

## 快速选择

| 你的情况 | 建议 | 需要域名 | x-ui | s-ui |
| --- | --- | --- | --- | --- |
| 直连，无域名 | VLESS + TCP + REALITY + Vision | 否 | 支持 | 支持 |
| 线路丢包或被限速，UDP 可用 | Hysteria2 | 建议 | 支持 | 支持 |
| 服务器 IP 被封，或必须隐藏 | 经 CDN 的 VLESS + XHTTP 或 WebSocket + TLS | 是 | 支持 | WebSocket、HTTPUpgrade、gRPC |
| 443 端口上运行多个服务 | VLESS 或 Trojan + TLS 配合[回落](../security/fallback.md) | 是 | 支持 | 不支持 |
| 你自己的两台服务器之间 | VLESS + REALITY，或[反向隧道](../security/reverse.md) | 否 | 支持 | 不支持反向隧道 |

## REALITY

REALITY 无需你自己的域名或证书。对任何探测服务器的人，它展示的是另一个网站的真实证书。

- **Target**（`dest`）必须是过滤网络之外、支持 TLS 1.3 和 HTTP/2 的网站。托管在你服务器附近（同一数据中心或国家）的网站更不容易引起注意。
- **Server names** 必须是目标站点证书实际覆盖的名称。
- 为每个用户将 flow 设为 `xtls-rprx-vision`。它仅适用于带 TLS 或 REALITY 的 TCP（RAW）。
- 使用端口 `443`。一个知名网站出现在 `8443` 端口上会显得异常。
- 不要把 REALITY 放在 CDN 之后。CDN 会自行终结 TLS 连接，两者无法组合。

两款面板都能为你生成密钥对和 short ID。

!!! warning "未知访问者会被转发到目标站点"
    使用 REALITY 时，认证失败的连接会被转交给目标站点。如果目标站点位于 Cloudflare 之类的 CDN 之后，陌生人可以把你的服务器当作访问该 CDN 的免费中转。请选择不在共享 CDN 上的目标。

## Hysteria2

Hysteria2 基于 QUIC（UDP）运行，能很好地应对丢包。

- 在防火墙中为端口放行 **UDP**，而不只是 TCP。
- 有些网络会限速或封锁所有 UDP。请始终同时给用户提供一种 TCP 协议。
- 让用户填写真实的线路速度。填得过高会造成丢包，使连接变差。

## 使用 CDN

CDN 隐藏服务器地址，用户连接到 CDN 的 IP。

- 使用 WebSocket、HTTPUpgrade、gRPC 或 XHTTP。HTTP/2（`h2`）传输方式已从 Xray 中移除，由 **XHTTP** 取代。
- 原始 TCP、REALITY 和 Hysteria2 无法通过普通的 CDN 代理。
- 在 Cloudflare 上，使用其代理支持的 HTTPS 端口之一：`443`、`2053`、`2083`、`2087`、`2096` 或 `8443`。
- 阅读 CDN 的服务条款。有些服务商不允许在免费套餐上这样使用。

## 不带 TLS 的 VLESS

VLESS 本身不加密。新版 Xray 拒绝指向公网地址的 VLESS 出站，除非使用 TLS、REALITY 或 **VLESS 加密**。x-ui 可以生成配套的 `decryption`（服务器）和 `encryption`（用户）值。VLESS 加密保护内容，但不会让流量看起来像普通网站。

## 应避免的过时组合

- 基于裸 TCP 或裸 WebSocket、不带 TLS 的 VMess 或 VLESS。
- 使用旧的非 AEAD 加密方法的 Shadowsocks。请优先使用 `2022-blake3` 方法。
- 用户端的 `allowInsecure`。Xray 已将其移除。请使用有效证书，或固定证书指纹。
