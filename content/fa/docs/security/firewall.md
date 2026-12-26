---
title: فایروال
description: فقط پورت‌های لازم را باز کنید و ربات‌ها را دور نگه دارید
---

# فایروال

## چرا فایروال مهم است

ربات‌ها برای شناختن سرورهای پراکسی به آن‌ها وصل می‌شوند، پروتکل‌های پراکسی را شبیه‌سازی می‌کنند و جواب را بررسی می‌کنند. به این کار کاوش فعال (Active Probing) می‌گویند. بسیاری از این کاوش‌ها از آدرس‌های شرکت ارتباطات زیرساخت (AS49666) می‌آید، ولی از جاهای دیگر هم دیده شده است. پس بستن آدرس‌ها کمک می‌کند، اما جای [REALITY](../general/protocols.md#reality) یا [فالبک](fallback.md) را نمی‌گیرد که به کاوش مثل یک سایت واقعی جواب می‌دهند.

!!! danger "راه خودتان را نبندید"
    پیش از روشن کردن فایروال، SSH را مجاز کنید. یک پنجرهٔ SSH دوم باز نگه دارید و راه ورود به کنسول شرکت ارائه‌دهنده را بلد باشید.

## اصول کار با ufw

SSH، پنل، سابسکریپشن و ورودی‌ها را باز کنید و دیگر هیچ. عددها را با پورت‌های خودتان عوض کنید.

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

در x-ui گزینهٔ **20** منو همین کار را می‌کند. Hysteria2، TUIC و WireGuard به **udp** نیاز دارند.

!!! note "داکر"
    پورت‌هایی که داکر با `ports:` منتشر می‌کند از ufw رد نمی‌شوند. از `network_mode: host` استفاده کنید یا پورت را در فایروال شرکت ارائه‌دهنده محدود کنید.

## موقعیت‌هایی که باید در نظر بگیرید

### بین سرور محلی و خارجی { #between-a-local-and-a-foreign-server }

وقتی کاربران به سرور محلی وصل می‌شوند و آن سرور ترافیک را به خارج می‌فرستد، فقط سرور محلی باید به پورت‌های سرویس در سرور خارج برسد. در این نمونه `a.b.c.d` سرور محلی است:

```bash
ufw delete allow 443/tcp
ufw allow from a.b.c.d to any port 443 proto tcp
```

همین کار با `iptables`، اگر از ufw استفاده نمی‌کنید:

```bash
iptables -A INPUT ! -s a.b.c.d -p tcp --dport 443 -j DROP
apt install -y iptables-persistent
netfilter-persistent save
```

اگر سرور IPv6 دارد، پورت را آنجا هم با `ip6tables` ببندید. ufw هر دو را انجام می‌دهد.

### با تانل معکوس

در [تانل معکوس](reverse.md) سرور خارج اتصال را برقرار می‌کند. پس به هیچ ورودی باز، به‌جز SSH، نیاز ندارد.

### پشت CDN { #behind-a-cdn }

پورت `443` را فقط برای آدرس‌های CDN باز کنید تا کسی نتواند با اسکن آی‌پی سرور را پیدا کند. کلادفلر فهرست خود را در [cloudflare.com/ips](https://www.cloudflare.com/ips/) منتشر می‌کند:

```bash
for ip in $(curl -fsS https://www.cloudflare.com/ips-v4) $(curl -fsS https://www.cloudflare.com/ips-v6); do
  ufw allow from "$ip" to any port 443 proto tcp
done
```

بعد قانون کلی `443` را حذف کنید. وقتی فهرست تغییر کرد این کار را تکرار کنید.

### همهٔ کاربران از یک شرکت اینترنتی

اگر همهٔ کاربران از یک شرکت اینترنت می‌گیرند، می‌توانید فقط محدوده‌های آی‌پی همان شرکت را مجاز کنید.

### بر اساس کشور

می‌توانید ورودی‌ها را فقط برای کشور کاربران و پنل را فقط برای بیرون از آن کشور باز بگذارید. در این حالت خودتان پنل را با VPN باز می‌کنید و ربات‌های داخلی آن را نمی‌بینند.

فهرست یک کشور هزاران محدوده دارد. آن‌ها را یکی‌یکی اضافه نکنید. یکی از این دو راه را انتخاب کنید:

- **فایروال شرکت ارائه‌دهنده:** بسیاری از سرویس‌های ابری قانون بر اساس کشور دارند و باری روی سرور شما نمی‌گذارند.
- **nftables با set:** یک set با هزاران محدوده هم سریع است.

```bash
#!/bin/bash
# پورت 443 فقط از ایران باز است. بقیهٔ پورت‌ها دست نمی‌خورند.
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

برای حذف: `nft delete table inet country`. این جدول با ری‌استارت پاک می‌شود، پس اگر می‌خواهید بماند، اسکریپت را هنگام روشن شدن سرور اجرا کنید. فهرست کشورها هیچ‌وقت کاملاً دقیق نیست و شاید بعضی کاربران بیرون بمانند.

## بستن آدرس ربات‌ها

محدوده‌های فعلی AS49666 را اینجا ببینید:

1. [گزارش bgp.he.net](https://bgp.he.net/AS49666#_prefixes)
2. [پرس‌وجوی RIPE NCC](https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS49666)

!!! warning "هشدار"
    ترافیک بین سرور محلی و خارجی ممکن است از همین محدوده‌ها بگذرد. بعد از بستن، ارتباط سرورهای خودتان را آزمایش کنید.

## بررسی از بیرون

از یک کامپیوتر دیگر:

```bash
nmap -Pn -p 1-65535 SERVER_IP
```

فقط پورت‌هایی که باز کرده‌اید باید دیده شوند. اسکن پورت شاید خلاف قوانین بعضی شبکه‌ها باشد، پس فقط سرور خودتان را اسکن کنید.
