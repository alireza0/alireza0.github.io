---
title: تانل معکوس
description: سرور خارج به سرور داخلی وصل می‌شود، با روش جدید VLESS reverse
---

# تانل معکوس

در زنجیرهٔ معمولی، سرور داخلی **B** به سرور خارجی **C** وصل می‌شود. فیلترینگ اغلب همین جهت را مختل می‌کند. در تانل معکوس **C به B وصل می‌شود** و ترافیک کاربران از همان اتصال برمی‌گردد.

<div class="flow"><span>کاربر A</span><span>سرور داخلی B</span><span>سرور خارجی C</span><span>اینترنت</span></div>

- سرور **C** اتصال به **B** را باز می‌کند و نگه می‌دارد.
- کاربران به **B** وصل می‌شوند و B ترافیکشان را از همان اتصال باز به C می‌فرستد.
- سرور **C** به پورت باز نیاز ندارد و اغلب حتی وقتی آی‌پی آن از داخل بسته است هم کار می‌کند.
- اگر شبکه در هر دو جهت قطع شود، این روش هم از کار می‌افتد.

!!! danger "روش قدیمی حذف شده است"
    راهنماهای قبلی، از جمله نسخهٔ قدیمی همین صفحه، از `reverse` با `portals` و `bridges` استفاده می‌کردند. Xray فعلی با آن پیکربندی اجرا نمی‌شود. **VLESS reverse** جای آن را گرفته که ساده‌تر هم هست.

## چطور کار می‌کند

کلمهٔ `reverse` در دو جا می‌آید:

| سرور | کجا | نتیجه |
| --- | --- | --- |
| B (داخلی) | روی یک **کاربر** از ورودی VLESS | یک **خروجی** تازه با این برچسب در B پیدا می‌شود |
| C (خارجی) | روی یک **خروجی** VLESS | سرور C به B وصل می‌شود و یک **ورودی** تازه با این برچسب در C پیدا می‌شود |

کاربری که `reverse` دارد فقط برای تانل است. آن را به کسی ندهید.

## راه‌اندازی در x-ui

روی هر دو سرور x-ui لازم دارید.

### سرور B (داخلی)

1. یک ورودی VLESS برای تانل بسازید، مثلاً روی پورت `8443` با **REALITY**.
2. در آن یک کاربر با Flow برابر `xtls-rprx-vision` بسازید و در **برچسب معکوس** بنویسید `reverse-out`.
3. لینک این کاربر را کپی کنید.
4. ورودی کاربران را مثل همیشه بسازید، مثلاً روی پورت `443`.
5. در **مسیریابی** قانونی اضافه کنید: تگ ورودی = ورودی کاربران، تگ خروجی = `reverse-out`.
6. اولین خروجی همان `direct` یا `blocked` بماند. وگرنه ترافیک بدون قانون ممکن است وارد تانل شود.

### سرور C (خارجی)

1. **خروجی‌ها ← افزودن خروجی** را بزنید و لینک سرور B را بچسبانید.
2. در **برچسب معکوس** بنویسید `reverse-in`.
3. یک خروجی دیگر بسازید: پروتکل `freedom` با برچسب `tunnel-exit`. **قوانین نهایی** را روشن کنید و یک قانون اضافه کنید: اقدام `allow`، شبکه `tcp,udp`، آدرس `!geoip:private`.
4. در **مسیریابی** قانونی اضافه کنید: تگ ورودی = `reverse-in`، تگ خروجی = `tunnel-exit`.
5. ذخیره کنید و Xray را ری‌استارت کنید.

!!! warning "مرحلهٔ ۳ را جا نیندازید"
    خروجی `freedom` برای ترافیکی که از تانل معکوس می‌آید **همهٔ** مقصدها را می‌بندد، مگر اینکه قانونی اجازه دهد. بدون این قانون تانل وصل می‌شود ولی هیچ سایتی باز نمی‌شود.

سرور C خودش به B وصل می‌شود. لازم نیست برچسب دو طرف یکی باشد.

## همین تنظیم در پیکربندی Xray

=== "سرور B (داخلی)"

    ```json
    {
      "inbounds": [
        {
          "tag": "tunnel-in",
          "port": 8443,
          "protocol": "vless",
          "settings": {
            "clients": [
              {
                "id": "ac04551d-6ebf-4685-86e2-17c12491f7f4",
                "flow": "xtls-rprx-vision",
                "reverse": { "tag": "reverse-out" }
              }
            ],
            "decryption": "none"
          },
          "streamSettings": {
            "network": "raw",
            "security": "reality",
            "realitySettings": {
              "target": "www.example.com:443",
              "serverNames": ["www.example.com"],
              "privateKey": "PRIVATE_KEY",
              "shortIds": ["SHORT_ID"]
            }
          }
        },
        {
          "tag": "users-in",
          "port": 443,
          "protocol": "vless",
          "settings": {
            "clients": [
              { "id": "e8758aff-d830-4d08-a59e-271df65b995a", "flow": "xtls-rprx-vision" }
            ],
            "decryption": "none"
          },
          "streamSettings": {
            "network": "raw",
            "security": "reality",
            "realitySettings": {
              "target": "www.example.com:443",
              "serverNames": ["www.example.com"],
              "privateKey": "PRIVATE_KEY",
              "shortIds": ["SHORT_ID"]
            }
          }
        }
      ],
      "outbounds": [{ "protocol": "freedom", "tag": "direct" }],
      "routing": {
        "rules": [
          { "inboundTag": ["users-in"], "outboundTag": "reverse-out" }
        ]
      }
    }
    ```

=== "سرور C (خارجی)"

    ```json
    {
      "outbounds": [
        { "protocol": "freedom", "tag": "direct" },
        {
          "protocol": "freedom",
          "tag": "tunnel-exit",
          "settings": {
            "finalRules": [
              { "action": "allow", "network": "tcp,udp", "ip": ["!geoip:private"] }
            ]
          }
        },
        {
          "tag": "to-b",
          "protocol": "vless",
          "settings": {
            "address": "ADDRESS_OF_B",
            "port": 8443,
            "id": "ac04551d-6ebf-4685-86e2-17c12491f7f4",
            "encryption": "none",
            "flow": "xtls-rprx-vision",
            "reverse": { "tag": "reverse-in" }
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
      ],
      "routing": {
        "rules": [
          { "inboundTag": ["reverse-in"], "outboundTag": "tunnel-exit" }
        ]
      }
    }
    ```

بخش `finalRules` در C اینترنت عمومی را برای تانل باز می‌کند، ولی شبکهٔ داخلی C را نه. نسخه‌های بعدی Xray نام این بخش را `firewall` گذاشته‌اند.

## سایت‌های داخلی

روی B **بالای** قانون کاربران، قانونی بگذارید که سایت‌های داخلی را به `direct` بفرستد. در این صورت ترافیک آن‌ها بیهوده به خارج نمی‌رود و برنمی‌گردد.

## اگر کار نکرد

| بررسی | چطور |
| --- | --- |
| باز بودن پورت تانل در B | از C: `nc -vz ADDRESS_OF_B 8443` |
| برقرار بودن اتصال | روی C: خروجی `ss -tn 'dport = :8443'` باید `ESTAB` نشان دهد |
| نسخه‌ها | هر دو سرور را به‌روز کنید. نسخه‌های قدیمی VLESS reverse ندارند |
| قانون کاربران | روی B باید به برچسب معکوس همان کاربر تانل اشاره کند |
| تانل وصل است ولی چیزی باز نمی‌شود | روی C بخش **قوانین نهایی** را ببینید. پیام `target blocked by a finalrule` در گزارش یعنی قانون وجود ندارد. بعد قانون `reverse-in` را بررسی کنید |
| بلافاصله بعد از ری‌استارت کار نمی‌کند | حدود ده ثانیه صبر کنید تا C وصل شود |

برای چند تانل، به کاربران تانل در B برچسب **یکسان** بدهید. Xray از هر اتصالی که برقرار باشد استفاده می‌کند، پس اگر یک سرور از کار بیفتد دیگری جایش را می‌گیرد.

نمونه‌های بیشتر: [VLESS reverse در مستندات Xray](https://xtls.github.io/en/document/level-2/vless_reverse.html).
