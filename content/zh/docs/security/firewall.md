---
title: 防火墙
description: 只开放需要的端口，将探测拒之门外
---

# 防火墙

## 为什么重要

为了识别代理服务器，探测机器人会连接它们、模仿代理协议并分析响应。这称为主动探测。在伊朗观察到的许多探测来自电信基础设施公司（AS49666）的地址，但也有来自其他地方的。因此封锁地址有帮助，但不能替代 [REALITY](../general/protocols.md#reality) 或[回落](fallback.md)——它们会像真实网站一样应答探测。

!!! danger "不要把自己锁在外面"
    开启防火墙之前先放行 SSH。保留第二个 SSH 窗口，并确认知道如何使用服务商的控制台。

## ufw 基础

放行 SSH、面板、订阅和你的入站，其他一律不放行。将端口号改为你自己的。

```bash
apt install -y ufw
ufw allow 22/tcp comment 'SSH'
ufw allow 20530/tcp comment 'panel'
ufw allow 2096/tcp comment 'subscription'
ufw allow 443/tcp comment 'VLESS'
ufw allow 8443/udp comment 'Hysteria2'
ufw default deny incoming
ufw enable
ufw status numbered
```

在 x-ui 中，菜单项 **20** 可完成同样操作。Hysteria2、TUIC 和 WireGuard 需要 **udp**。

!!! note "Docker"
    Docker 中用 `ports:` 发布的端口会绕过 ufw。请使用 `network_mode: host`，或在服务商的防火墙中限制端口。

## 值得处理的场景

### 本地服务器与境外服务器之间

当用户连接本地服务器、由它转发到境外服务器时，应只允许本地服务器访问境外服务器的服务端口。这里 `a.b.c.d` 是本地服务器：

```bash
ufw delete allow 443/tcp
ufw allow from a.b.c.d to any port 443 proto tcp
```

不使用 ufw 时，用 `iptables` 实现同样效果：

```bash
iptables -A INPUT ! -s a.b.c.d -p tcp --dport 443 -j DROP
apt install -y iptables-persistent
netfilter-persistent save
```

如果服务器有 IPv6，还要用 `ip6tables` 在 IPv6 上关闭该端口。ufw 会同时处理两者。

### 使用反向隧道时

在[反向隧道](reverse.md)中，连接由境外服务器发起。它完全不需要开放任何入站端口，只需 SSH。

### 位于 CDN 之后

只允许 CDN 的地址访问 `443` 端口，这样别人无法通过扫描 IP 找到服务器。Cloudflare 在 [cloudflare.com/ips](https://www.cloudflare.com/ips/) 公布其地址列表：

```bash
for ip in $(curl -fsS https://www.cloudflare.com/ips-v4) $(curl -fsS https://www.cloudflare.com/ips-v6); do
  ufw allow from "$ip" to any port 443 proto tcp
done
```

然后删除针对 `443` 的通用规则。列表变化时需重复此操作。

### 所有用户都来自同一运营商

如果你的用户都来自同一家网络运营商，可以只允许该运营商的地址段。

### 按国家限制

可以只允许用户所在国家访问入站，而面板只允许该国以外访问。之后你通过 VPN 打开面板，本地的探测就看不到它。

一个国家的列表包含数千个地址段，不要逐条添加。请使用以下方式之一：

- **服务商的防火墙：** 许多云服务商提供按国家的规则，不消耗服务器性能。
- **带集合的 nftables：** 包含数千个地址段的集合匹配很快。

```bash
#!/bin/bash
# Allow port 443 only from Iran. Other ports are not touched.
set -euo pipefail
list=$(curl -fsS https://www.ipdeny.com/ipblocks/data/aggregated/ir-aggregated.zone | paste -sd, -)
[ -n "$list" ]

nft -f - <<EOF
table inet country
delete table inet country
table inet country {
  set ir4 {
    type ipv4_addr
    flags interval
    elements = { $list }
  }
  chain input {
    type filter hook input priority -10; policy accept;
    ct state established,related accept
    tcp dport 443 ip saddr != @ir4 drop
    tcp dport 443 meta nfproto ipv6 drop
  }
}
EOF
```

移除方法：`nft delete table inet country`。重启后该表会消失，如需保留，请在开机时运行脚本。国家地址列表从来不是完全准确的，部分用户可能会被排除在外。

## 封锁探测地址

AS49666 的当前地址段可在此查看：

1. [bgp.he.net 报告](https://bgp.he.net/AS49666#_prefixes)
2. [RIPE NCC 查询](https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS49666)

!!! warning
    本地服务器与境外服务器之间的流量可能使用这些地址段中的地址。封锁后请测试你自己服务器之间的连接。

## 从外部检查

在另一台电脑上运行：

```bash
nmap -Pn -p 1-65535 SERVER_IP
```

结果中应只列出你放行的端口。端口扫描可能违反网络的使用规定，因此只扫描你自己的服务器。
