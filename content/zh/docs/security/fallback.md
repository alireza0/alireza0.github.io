---
title: 回落
description: 在 Xray 中让一个端口承载多个服务和一个真实网站
---

# 回落

回落（Fallback）是 Xray 的功能，因此本页适用于 **x-ui**。一个入站监听端口 `443`。如果访问者是合法用户，连接照常进行；否则 Xray 将其**原样**转给另一个服务，例如一个真实网站。

<div class="flow"><span>访问者</span><span>443 上的 Xray<br><small>TLS + VLESS 或 Trojan</small></span><span>合法用户 → 互联网<br>路径 <code>/ws</code> → 内部入站<br>其他一切 → 网站</span></div>

## 有什么好处

1. **一个端口处理一切。** 在 `443` 这类常见端口上的流量，比多个不常见端口更不引人注意。
2. **应对主动探测。** 连接过来的机器人看到的是一个带有效证书的普通网站。
3. **多协议并存。** 每个路径对应各自的入站。

## 条件

- 主入站必须是 **VLESS 或 Trojan**，基于 **TCP (RAW)** 并启用 **TLS**。
- 其后的服务必须**不带 TLS**，因为主入站已经解除了 TLS。
- 按路径分流仅适用于 HTTP/1.1。请从主入站的 ALPN 中删除 `h2`，保留 `http/1.1`。WebSocket 和 HTTPUpgrade 适合按路径分流。

!!! note "REALITY 自带此功能"
    使用 REALITY 时，未知访问者会被转给目标网站，因此通常无需回落。

## 示例

`443` 上的 VLESS + Vision，路径 `/ws` 上的 VLESS over WebSocket，其他访问者则看到一个 nginx 网站。

### 1. 网站

让 nginx 只在服务器内部监听：

```nginx title="/etc/nginx/conf.d/fallback.conf"
server {
    listen 127.0.0.1:8080;
    server_name _;
    root /var/www/html;
}
```

在 `/var/www/html` 中放一个看起来正常的网站。nginx 默认页面显得可疑。

### 2. 内部入站

在 x-ui 中创建一个 VLESS 入站：**监听 IP** `127.0.0.1`，端口 `10001`，WebSocket 路径 `/ws`，安全为 **none**。

### 3. 主入站

在 `443` 上创建 VLESS 入站，TCP (RAW)，使用你的证书启用 TLS，ALPN 为 `http/1.1`，用户的 flow 为 `xtls-rprx-vision`。在 **Fallbacks** 下添加两行：

| Path | Dest |
| --- | --- |
| `/ws` | `10001` |
| 空 | `8080` |

带路径的行排在前面。不带路径的行处理其他所有流量。仅填数字表示本机上的端口。

对应的 Xray 配置：

```json title="入站"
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

### 4. 内部入站的链接

内部入站自身的链接指向 `127.0.0.1` 且不带 TLS，用户无法使用。请为它添加一个**外部代理**，填写 TLS、域名和端口 `443`。

如果在**监听 IP** 中填写 `@name` 而不是地址，x-ui 会自行找到主入站，并在订阅中生成正确的链接。主入站中的 **Dest** 也要填 `@name`。此功能仅在 Linux 上可用。

## 测试

```bash
curl -I https://example.com/       # the website must answer
curl -I https://example.com/ws     # an error from the inner inbound, not the website
```

## 改为 nginx 在前

也可以让 nginx 监听 `443`，由它把某个路径转给 Xray。当服务器上已有网站时这很有用。但这样会失去 Vision，因为 TLS 由 nginx 解除。

更多内容请参阅 [Xray 文档中的 Fallback](https://xtls.github.io/en/config/features/fallback.html)。
