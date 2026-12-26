---
title: 准备服务器
description: 安装面板之前在新服务器上要做的事
---

# 准备服务器

以下步骤适用于全新的 Debian 或 Ubuntu 服务器。请以 `root` 身份执行。

## 1. 更新系统

```bash
apt update && apt upgrade -y
apt install -y curl ca-certificates
```

如果内核已更新，请重启服务器。

## 2. 校准时间

当时钟相差超过约 90 秒时，VMess 会拒绝连接；TLS 也需要正确的日期。

```bash
timedatectl set-ntp true
timedatectl
```

输出中应包含 `System clock synchronized: yes`。

## 3. 加固 SSH

在你自己的电脑上将密钥复制到服务器：

```bash
ssh-copy-id root@SERVER_IP
```

确认可以用密钥登录。然后创建以下文件以关闭密码登录：

```bash title="/etc/ssh/sshd_config.d/00-keys-only.conf"
PasswordAuthentication no
PermitRootLogin prohibit-password
```

```bash
sshd -t && systemctl reload ssh
```

!!! warning
    在第二个窗口成功登录之前，请保持当前 SSH 窗口不要关闭。

## 4. 开启 BBR

BBR 通常能提升长距离或丢包线路上的速度。两个管理脚本都有对应的菜单项：`x-ui` 中为 **21**，`s-ui` 中为 **18**。手动开启方法：

```bash
cat > /etc/sysctl.d/99-bbr.conf <<'EOF'
net.core.default_qdisc = fq
net.ipv4.tcp_congestion_control = bbr
EOF
sysctl --system
sysctl net.ipv4.tcp_congestion_control
```

最后一条命令应输出 `bbr`。

## 5. 将域名解析到服务器

用服务器地址创建一条 `A` 记录（如果服务器有 IPv6，还要添加 `AAAA` 记录）。受信任的证书和 CDN 都需要域名。REALITY 不需要。

首次申请证书时，请关闭 CDN 代理（Cloudflare 上的灰色云朵），或使用两款面板菜单中都提供的 DNS 方式。

## 6. 申请证书

面板脚本会为你完成：

| | 菜单项 | 文件 |
| --- | --- | --- |
| x-ui | **18** SSL 管理 | `/root/cert/<domain>/fullchain.pem` 和 `privkey.pem` |
| x-ui，Cloudflare DNS | **19** Cloudflare SSL | `/root/cert/` |
| s-ui | **19** SSL 管理 | `/root/cert/<domain>/fullchain.pem` 和 `privkey.pem` |
| s-ui，Cloudflare DNS | **20** Cloudflare SSL | `/root/cert-CF/<domain>/` |

普通方式要求端口 `80` 开放且空闲。Cloudflare 方式则不需要，因此在 CDN 之后也能使用。

!!! warning
    x-ui 中的 **19** 号菜单项会在写入新文件前清空 `/root/cert`。如果那里保存了其他证书，请先复制到别处。

## 7. 放行端口

只放行 SSH、面板、订阅端口和你的入站。参见[防火墙](../security/firewall.md)。如果服务商在其控制台中另有防火墙，也要在那里放行端口。
