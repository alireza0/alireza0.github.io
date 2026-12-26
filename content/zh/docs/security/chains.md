---
title: 代理链
description: 在用户与主服务器之间加入 CDN、中转服务器或第二级内核
---

# 代理链

当用户直接连接主服务器时，其 IP 会暴露给过滤系统。中间加一层后，主服务器保持隐藏；如果前置部分被封，只需更换前置部分。

| 方式 | 隐藏 IP | 需要 | 难度 |
| --- | --- | --- | --- |
| [CDN](#1-cdn) | 是 | 域名 | 简单 |
| [nginx 或 HAProxy](#2-本地服务器上的-web-代理) | 是 | 本地服务器 | 中等 |
| [端口转发](#3-用-iptables-做端口转发) | 是 | 本地服务器 | 简单 |
| [隧道入站](#4-隧道入站dokodemo-door) | 是 | 装有 x-ui 的本地服务器 | 简单 |
| [内核链](#5-内核链) | 是 | 装有面板的本地服务器 | 中等 |
| [反向隧道](reverse.md) | 是 | 装有 x-ui 的本地服务器 | 较难 |

!!! warning "关于本地服务器"
    本地服务器的购买者可以被查明身份，数据中心有自己的规定，服务器本身也能看到用户地址。所有用户都从同一个 IP 访问境外服务器，因此在境外服务器上 IP 限制不再有效。

## 1. CDN

<div class="flow"><span>用户</span><span>CDN</span><span>主服务器</span><span>互联网</span></div>

用户连接到 CDN 的 IP，CDN 将流量转给你的服务器。

- **优点：** 简单，有免费套餐，服务器 IP 保持隐藏。
- **缺点：** 部分 CDN IP 被封或速度慢，只允许某些端口，且 CDN 能看到自身未加密的流量。
- **传输方式：** WebSocket、HTTPUpgrade、gRPC 和 XHTTP。

配置方法见[协议页面](../general/protocols.md#使用-cdn)，并在防火墙中[只允许 CDN 的地址](firewall.md#位于-cdn-之后)。

## 2. 本地服务器上的 Web 代理

<div class="flow"><span>用户</span><span>本地服务器上的 nginx</span><span>主服务器</span><span>互联网</span></div>

nginx 不解开流量，原样转发。TLS 和 REALITY 无需任何改动即可工作：

```nginx title="/etc/nginx/nginx.conf，位于 http 块之外"
stream {
    server {
        listen 443;
        proxy_pass a.b.c.d:443;
    }
}
```

在 Debian 和 Ubuntu 上需要 `apt install libnginx-mod-stream`。

## 3. 用 iptables 做端口转发

<div class="flow"><span>用户</span><span>本地服务器<br><small>iptables</small></span><span>主服务器</span><span>互联网</span></div>

以下命令将 TCP 和 UDP 的 `443` 端口转发到主服务器 `a.b.c.d`。本地服务器的 SSH 和其他端口保持不变。

```bash
echo 'net.ipv4.ip_forward = 1' > /etc/sysctl.d/99-forward.conf
sysctl --system

iptables -t nat -A PREROUTING -p tcp --dport 443 -j DNAT --to-destination a.b.c.d:443
iptables -t nat -A PREROUTING -p udp --dport 443 -j DNAT --to-destination a.b.c.d:443
iptables -t nat -A POSTROUTING -d a.b.c.d -j MASQUERADE
iptables -I FORWARD -d a.b.c.d -j ACCEPT
iptables -I FORWARD -s a.b.c.d -j ACCEPT
```

1. 第一部分让内核转发数据包。
2. `PREROUTING` 行修改目的地址。
3. `MASQUERADE` 使响应经本地服务器返回。没有它连接无法建立。

要在重启后保留规则：

```bash
apt install -y iptables-persistent
netfilter-persistent save
```

- **优点：** 非常轻量，适用于所有协议，改一行即可更换主服务器。
- **缺点：** 流量保持原有形态，过滤系统在出境路径上看到的是同样的特征。

## 4. 隧道入站（dokodemo-door）

它在 Xray 内部完成同样的工作，因此可以在 x-ui 中管理，并使用其流量统计和路由规则。Xray 现在将该协议称为 `tunnel`。旧名称 `dokodemo-door` 仍然有效，x-ui 显示的是旧名称。

在**本地**服务器的 x-ui 中创建入站：

| 字段 | 值 |
| --- | --- |
| 协议 | `dokodemo-door` |
| 端口 | `8443` |
| 目标地址 | `a.b.c.d` |
| 目标端口 | `8443` |
| 网络 | `tcp,udp` |

对应的 Xray 配置：

```json title="本地服务器"
{
  "inbounds": [
    {
      "tag": "to-main",
      "port": 8443,
      "protocol": "tunnel",
      "settings": {
        "rewriteAddress": "a.b.c.d",
        "rewritePort": 8443,
        "allowedNetwork": "tcp,udp"
      }
    }
  ],
  "outbounds": [{ "protocol": "freedom", "tag": "direct" }]
}
```

用户沿用主服务器的配置，只把地址改为本地服务器地址。在主服务器的入站中使用**外部代理**，订阅就会替用户完成修改。

!!! note
    如果本地服务器的路由规则屏蔽了私有地址或某些国家，请确保主服务器的 IP 不在其中。

## 5. 内核链

<div class="flow"><span>用户<br><small>出站</small></span><span>本地服务器<br><small>入站 → 规则 → 出站</small></span><span>主服务器<br><small>入站 → 出站</small></span><span>互联网</span></div>

每个内核都有两端。**入站**接收流量，**出站**把流量发出去。将一台服务器的出站连接到下一台的入站，就组成了链。用户隶属于本地服务器。两台服务器之间可以使用不同的协议，从而改变流量特征。路由规则可以让本地网站从本地服务器直接出站。

两款面板中的步骤：

1. 在**主**服务器上创建一个入站（如 VLESS + REALITY），带一个客户端，复制其链接。
2. 在**本地**服务器上打开出站页面，点击**添加出站**（x-ui）或**添加**（s-ui），粘贴链接。标签使用 `next`。
3. 测试该出站。
4. 在本地服务器上添加规则，将用户入站指向 `next`。
5. 在其**上方**放一条让本地网站走出站 `direct` 的规则。

出站的 Xray 配置：

```json title="本地服务器"
{
  "outbounds": [
    { "protocol": "freedom", "tag": "direct" },
    {
      "tag": "next",
      "protocol": "vless",
      "settings": {
        "address": "a.b.c.d",
        "port": 443,
        "id": "b831381d-6324-4d53-ad4f-8cda48b30811",
        "encryption": "none",
        "flow": "xtls-rprx-vision"
      },
      "streamSettings": {
        "network": "raw",
        "security": "reality",
        "realitySettings": {
          "serverName": "www.example.com",
          "fingerprint": "chrome",
          "publicKey": "PUBLIC_KEY",
          "shortId": "SHORT_ID"
        }
      }
    }
  ]
}
```

!!! warning "不能再使用无加密的 VLESS"
    旧教程在两台服务器之间将 `security` 设为 `none`。新版 Xray 对公网地址拒绝这种配置。请使用 REALITY、TLS 或 VLESS 加密。

在主服务器上，[只允许本地服务器的 IP](firewall.md#本地服务器与境外服务器之间)。

如果两台服务器之间的连接从本地一侧被切断，请尝试[反向隧道](reverse.md)。
