---
title: فالبک
description: چند سرویس و یک سایت واقعی پشت یک پورت در Xray
---

# فالبک

فالبک قابلیت Xray است، پس این صفحه برای **x-ui** است. یک ورودی روی پورت `443` گوش می‌دهد. اگر بازدیدکننده کاربر معتبر باشد، اتصال ادامه پیدا می‌کند. اگر نباشد، Xray آن را **بدون تغییر** به سرویس دیگری، مثلاً یک سایت واقعی، می‌فرستد.

<div class="flow"><span>بازدیدکننده</span><span>Xray روی 443<br><small>TLS + VLESS یا Trojan</small></span><span>کاربر معتبر: اینترنت<br>مسیر <code>/ws</code>: ورودی داخلی<br>بقیه: وب‌سایت</span></div>

## به چه دردی می‌خورد

1. **یک پورت برای همه چیز.** ترافیک روی پورت شناخته‌شده‌ای مثل `443` کمتر از چند پورت غیرعادی جلب توجه می‌کند.
2. **جواب به کاوش فعال.** رباتی که وصل می‌شود یک سایت معمولی با گواهی معتبر می‌بیند.
3. **چند پروتکل کنار هم.** هر مسیر به ورودی خودش می‌رود.

## شرایط

- ورودی اصلی باید **VLESS یا Trojan** روی **TCP (RAW)** و با **TLS** باشد.
- سرویس‌های پشت آن باید **بدون TLS** باشند، چون ورودی اصلی TLS را باز کرده است.
- انتخاب بر اساس مسیر فقط با HTTP/1.1 کار می‌کند. در ALPN ورودی اصلی `h2` را بردارید و `http/1.1` را نگه دارید. WebSocket و HTTPUpgrade برای مسیرها مناسب‌اند.

!!! note "REALITY خودش این کار را می‌کند"
    در REALITY بازدیدکنندهٔ ناشناس به سایت مقصد فرستاده می‌شود، پس معمولاً به فالبک نیاز ندارید.

## نمونه

VLESS با Vision روی `443`، VLESS روی WebSocket با مسیر `/ws` و یک سایت nginx برای بقیه.

### ۱. وب‌سایت

nginx باید فقط داخل سرور گوش بدهد:

```nginx title="/etc/nginx/conf.d/fallback.conf"
server {
    listen 127.0.0.1:8080;
    server_name _;
    root /var/www/html;
}
```

یک سایت معمولی در `/var/www/html` بگذارید. صفحهٔ پیش‌فرض nginx مشکوک است.

### ۲. ورودی داخلی

در x-ui یک ورودی VLESS بسازید: **آدرس آی‌پی** `127.0.0.1`، پورت `10001`، WebSocket با مسیر `/ws` و امنیت **هیچ**.

### ۳. ورودی اصلی

یک ورودی VLESS روی `443` با TCP (RAW)، TLS و گواهی خودتان، ALPN برابر `http/1.1` و Flow برابر `xtls-rprx-vision` برای کاربران بسازید. در بخش **Fallbacks** دو ردیف اضافه کنید:

| Path | Dest |
| --- | --- |
| `/ws` | `10001` |
| خالی | `8080` |

ردیف‌های دارای مسیر اول می‌آیند. ردیف بدون مسیر برای بقیه است. عدد تنها یعنی پورتی روی همین سرور.

همین تنظیم در پیکربندی Xray:

```json title="ورودی‌ها"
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

### ۴. لینک ورودی داخلی

لینک خود ورودی داخلی به `127.0.0.1` و بدون TLS اشاره می‌کند، پس به درد کاربر نمی‌خورد. در آن یک **External Proxy** با TLS، دامنه و پورت `443` تعریف کنید.

اگر در **آدرس آی‌پی** به‌جای آدرس `@name` بنویسید، x-ui خودش ورودی اصلی را پیدا می‌کند و در سابسکریپشن لینک درست می‌سازد. در ورودی اصلی هم **Dest** را `@name` بگذارید. این روش فقط در لینوکس کار می‌کند.

## آزمایش

```bash
curl -I https://example.com/       # وب‌سایت باید جواب بدهد
curl -I https://example.com/ws     # خطای ورودی داخلی، نه وب‌سایت
```

## nginx در جلو

می‌توانید nginx را روی `443` بگذارید تا یک مسیر را به Xray بفرستد. این روش وقتی خوب است که سرور از قبل سایت دارد. در این حالت Vision را از دست می‌دهید، چون nginx لایهٔ TLS را باز می‌کند.

تصویر حالت‌های ترکیبی، فالبک پشت پراکسی و پراکسی پشت فالبک:

![فالبک پشت پراکسی](proxy-fallback.png){ .diagram }

![پراکسی پشت فالبک](fallback-proxy.png){ .diagram }

برای مطالعهٔ بیشتر، [فالبک در مستندات Xray](https://xtls.github.io/en/config/features/fallback.html) را بخوانید.
