---
title: Preparing the server
description: What to do on a new server before installing a panel
---

# Preparing the server

These steps are for a new Debian or Ubuntu server. Run them as `root`.

## 1. Update

```bash
apt update && apt upgrade -y
apt install -y curl ca-certificates
```

Restart the server if the kernel was updated.

## 2. Set the clock

VMess rejects connections when the clocks differ by more than about 90 seconds, and TLS also needs a correct date.

```bash
timedatectl set-ntp true
timedatectl
```

The output must say `System clock synchronized: yes`.

## 3. Secure SSH

Copy your key to the server from your own computer:

```bash
ssh-copy-id root@SERVER_IP
```

Check that you can sign in with the key. Then create this file to turn off password sign-in:

```bash title="/etc/ssh/sshd_config.d/00-keys-only.conf"
PasswordAuthentication no
PermitRootLogin prohibit-password
```

```bash
sshd -t && systemctl reload ssh
```

!!! warning
    Keep the current SSH window open until a second window has signed in successfully.

## 4. Turn on BBR

BBR usually improves speed on long or lossy routes. Both management scripts have a menu item for it: **21** in `x-ui`, **18** in `s-ui`. To do it by hand:

```bash
cat > /etc/sysctl.d/99-bbr.conf <<'EOF'
net.core.default_qdisc = fq
net.ipv4.tcp_congestion_control = bbr
EOF
sysctl --system
sysctl net.ipv4.tcp_congestion_control
```

The last command must print `bbr`.

## 5. Point a domain at the server

Create an `A` record (and `AAAA` if the server has IPv6) with the server's address. A domain is needed for a trusted certificate and for CDN use. REALITY does not need one.

For the first certificate, turn the CDN's proxy off (the grey cloud on Cloudflare) or use the DNS method, which both panels have in their menus.

## 6. Get a certificate

The panels' scripts do this for you:

| | Menu item | Files |
| --- | --- | --- |
| x-ui | **18** SSL management | `/root/cert/<domain>/fullchain.pem` and `privkey.pem` |
| x-ui, Cloudflare DNS | **19** Cloudflare SSL | `/root/cert/` |
| s-ui | **19** SSL management | `/root/cert/<domain>/fullchain.pem` and `privkey.pem` |
| s-ui, Cloudflare DNS | **20** Cloudflare SSL | `/root/cert-CF/<domain>/` |

The ordinary method needs port `80` to be open and free. The Cloudflare method does not, so it also works behind the CDN.

!!! warning
    Item **19** in x-ui empties `/root/cert` before it writes the new files. If you keep other certificates there, copy them somewhere else first.

## 7. Open the ports

Open only SSH, the panel, the subscription port and your inbounds. See [Firewall](../security/firewall.md). If your provider has its own firewall in its control panel, open the ports there too.
