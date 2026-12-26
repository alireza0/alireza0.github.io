---
title: زنجیره پراکسی‌ها
description: گذاشتن CDN، سرور واسطه یا هستهٔ دوم بین کاربر و سرور اصلی
---

# زنجیره پراکسی‌ها

وقتی کاربران مستقیم به سرور اصلی وصل می‌شوند، آی‌پی آن در معرض دید سیستم فیلترینگ است. با گذاشتن چیزی در میان راه، سرور اصلی پنهان می‌ماند و اگر بخش جلویی بسته شد فقط همان را عوض می‌کنید.

| روش | آی‌پی پنهان می‌شود؟ | نیاز | سختی |
| --- | --- | --- | --- |
| [CDN](#1-cdn) | بله | دامنه | آسان |
| [nginx یا HAProxy](#2-a-web-proxy-on-a-local-server) | بله | سرور محلی | متوسط |
| [انتقال پورت](#3-port-forwarding-with-iptables) | بله | سرور محلی | آسان |
| [ورودی Tunnel](#4-tunnel-inbound-dokodemo-door) | بله | سرور محلی با x-ui | آسان |
| [زنجیرهٔ هسته‌ها](#5-a-chain-of-cores) | بله | سرور محلی با پنل | متوسط |
| [تانل معکوس](reverse.md) | بله | سرور محلی با x-ui | سخت‌تر |

!!! warning "دربارهٔ سرور محلی"
    خریدار سرور محلی قابل شناسایی است، دیتاسنتر قوانین خودش را دارد و خود سرور آدرس کاربران را می‌بیند. همهٔ کاربران با یک آی‌پی به سرور خارج می‌رسند، پس محدودیت IP آنجا دیگر کار نمی‌کند.

## ۱. CDN { #1-cdn }

<div class="flow"><span>کاربر</span><span>CDN</span><span>سرور اصلی</span><span>اینترنت</span></div>

کاربر به آی‌پی CDN وصل می‌شود و CDN ترافیک را به سرور شما می‌دهد.

- **مزایا:** سادگی، وجود طرح رایگان و پنهان ماندن آی‌پی سرور.
- **معایب:** بعضی آی‌پی‌های CDN بسته یا کند هستند، فقط چند پورت مجاز است و CDN می‌تواند ترافیکی را که رمزنگاری جداگانه ندارد ببیند.
- **روش‌های انتقال:** WebSocket، HTTPUpgrade، gRPC و XHTTP.

برای تنظیم، [صفحهٔ پروتکل‌ها](../general/protocols.md#behind-a-cdn) را ببینید و در فایروال [فقط آدرس‌های CDN](firewall.md#behind-a-cdn) را مجاز کنید.

## ۲. پراکسی وب روی سرور محلی { #2-a-web-proxy-on-a-local-server }

<div class="flow"><span>کاربر</span><span>nginx روی سرور محلی</span><span>سرور اصلی</span><span>اینترنت</span></div>

nginx ترافیک خام را بدون باز کردن رد می‌کند. TLS و REALITY بدون هیچ تغییری کار می‌کنند. این بخش را بیرون از بلوک `http` بنویسید:

```nginx title="/etc/nginx/nginx.conf"
stream {
    server {
        listen 443;
        proxy_pass a.b.c.d:443;
    }
}
```

در Debian و Ubuntu این روش به `apt install libnginx-mod-stream` نیاز دارد.

## ۳. انتقال پورت با iptables { #3-port-forwarding-with-iptables }

<div class="flow"><span>کاربر</span><span>سرور محلی<br><small>iptables</small></span><span>سرور اصلی</span><span>اینترنت</span></div>

این دستورها پورت `443` را برای TCP و UDP به سرور اصلی `a.b.c.d` می‌فرستند. SSH و بقیهٔ پورت‌های سرور محلی دست نمی‌خورند.

```bash
echo 'net.ipv4.ip_forward = 1' > /etc/sysctl.d/99-forward.conf
sysctl --system

iptables -t nat -A PREROUTING -p tcp --dport 443 -j DNAT --to-destination a.b.c.d:443
iptables -t nat -A PREROUTING -p udp --dport 443 -j DNAT --to-destination a.b.c.d:443
iptables -t nat -A POSTROUTING -d a.b.c.d -j MASQUERADE
iptables -I FORWARD -d a.b.c.d -j ACCEPT
iptables -I FORWARD -s a.b.c.d -j ACCEPT
```

1. بخش اول به هسته اجازهٔ عبور دادن بسته‌ها را می‌دهد.
2. خط‌های `PREROUTING` مقصد را عوض می‌کنند.
3. با `MASQUERADE` جواب‌ها از همان سرور محلی برمی‌گردند. بدون آن اتصال برقرار نمی‌شود.

برای ماندن قوانین بعد از ری‌استارت:

```bash
apt install -y iptables-persistent
netfilter-persistent save
```

- **مزایا:** بسیار سبک، سازگار با همهٔ پروتکل‌ها و تغییر سرور اصلی با یک خط.
- **معایب:** شکل ترافیک عوض نمی‌شود، پس سیستم فیلترینگ در مسیر خروج هم همان الگو را می‌بیند.

## ۴. ورودی Tunnel (همان dokodemo-door) { #4-tunnel-inbound-dokodemo-door }

همان کار داخل Xray انجام می‌شود. پس می‌توانید آن را در x-ui مدیریت کنید و از شمارش ترافیک و قوانین مسیریابی استفاده کنید. Xray نام این پروتکل را `tunnel` گذاشته است. نام قدیمی `dokodemo-door` هنوز کار می‌کند و x-ui همان را نشان می‌دهد.

روی سرور **محلی** در x-ui یک ورودی بسازید:

| فیلد | مقدار |
| --- | --- |
| پروتکل | `dokodemo-door` |
| پورت | `8443` |
| آدرس مقصد | `a.b.c.d` |
| پورت مقصد | `8443` |
| شبکه | `tcp,udp` |

همین تنظیم در پیکربندی Xray:

```json title="سرور محلی"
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

کاربران همان کانفیگ سرور اصلی را نگه می‌دارند و فقط آدرس را به سرور محلی تغییر می‌دهند. اگر در ورودی سرور اصلی **External Proxy** تعریف کنید، سابسکریپشن این کار را خودش می‌کند.

!!! note "نکته"
    اگر سرور محلی در قوانینش آدرس‌های خصوصی یا بعضی کشورها را مسدود می‌کند، مطمئن شوید آی‌پی سرور اصلی بین آن‌ها نیست.

## ۵. زنجیرهٔ هسته‌ها { #5-a-chain-of-cores }

<div class="flow"><span>کاربر<br><small>خروجی</small></span><span>سرور محلی<br><small>ورودی، قوانین، خروجی</small></span><span>سرور اصلی<br><small>ورودی، خروجی</small></span><span>اینترنت</span></div>

هر هسته دو سمت دارد. **ورودی** ترافیک را می‌گیرد و **خروجی** آن را می‌فرستد. اگر خروجی یک سرور را به ورودی سرور بعدی وصل کنید، زنجیره ساخته می‌شود. کاربران روی سرور محلی تعریف می‌شوند. بین دو سرور می‌توانید پروتکل دیگری بگذارید تا الگوی ترافیک عوض شود. با قوانین مسیریابی هم سایت‌های داخلی مستقیم از سرور محلی بیرون می‌روند.

![زنجیرهٔ xray](xray-chain.png){ .diagram }

در هر دو پنل:

1. روی سرور **اصلی** یک ورودی مثل VLESS + REALITY با یک کاربر بسازید و لینکش را کپی کنید.
2. روی سرور **محلی** صفحهٔ **خروجی‌ها** را باز کنید، خروجی تازه بسازید و لینک را بچسبانید. برچسب را `next` بگذارید.
3. خروجی را تست کنید.
4. روی سرور محلی قانونی بسازید که ورودی کاربران را به `next` بفرستد.
5. **بالای** آن، قانونی برای سایت‌های داخلی با خروجی `direct` بگذارید.

خروجی در پیکربندی Xray:

```json title="سرور محلی"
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

!!! warning "VLESS بدون رمزنگاری دیگر ممکن نیست"
    راهنماهای قدیمی بین دو سرور `security` را `none` می‌گذاشتند. نسخه‌های جدید Xray این را برای آدرس عمومی قبول نمی‌کنند. از REALITY، TLS یا رمزنگاری VLESS استفاده کنید.

روی سرور اصلی [فقط آی‌پی سرور محلی](firewall.md#between-a-local-and-a-foreign-server) را مجاز کنید.

اگر ارتباط بین دو سرور از سمت داخل قطع می‌شود، [تانل معکوس](reverse.md) را امتحان کنید.
