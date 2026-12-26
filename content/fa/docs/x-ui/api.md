---
title: API
description: API پنل x-ui با نمونه‌های آماده
---

# API

ورودی‌ها، کاربران، خروجی‌ها، قوانین مسیریابی و کارهای سرور از راه API هم در دسترس‌اند. تنظیمات پنل و الگوی Xray جزو آن نیستند. مرجع کامل نسخهٔ شما در صفحهٔ **مستندات API** پنل است. همان مرجع به‌صورت فایل OpenAPI در `xui/API/openapi.json` هم هست.

## ورود

API از نشست ورود استفاده می‌کند. در این نمونه‌ها آدرس پنل `https://example.com:20530/abc123/` است.

```bash
BASE='https://example.com:20530/abc123'

curl -c cookies.txt -X POST "$BASE/login" \
  --data-urlencode 'username=me' \
  --data-urlencode 'password=secret'

curl -b cookies.txt "$BASE/xui/API/inbounds/"
```

فایل `cookies.txt` را خصوصی نگه دارید و بعد از استفاده پاک کنید.

همهٔ جواب‌ها یک شکل دارند. `success` را بررسی کنید، نه فقط کد HTTP را.

```json
{ "success": true, "msg": "", "obj": null }
```

## مسیرهای اصلی

همه با `xui/API/` شروع می‌شوند.

| متد | مسیر | کاربرد |
| --- | --- | --- |
| GET | `inbounds/` | همهٔ ورودی‌ها |
| GET | `inbounds/get/:id` | یک ورودی |
| POST | `inbounds/add`، `inbounds/update/:id`، `inbounds/del/:id` | افزودن، ویرایش، حذف |
| POST | `inbounds/addClient` | افزودن کاربر |
| POST | `inbounds/updateClient/:clientId` | ویرایش کاربر |
| POST | `inbounds/:id/delClient/:clientId` | حذف کاربر |
| GET | `inbounds/getClientTraffics/:email` | ترافیک یک کاربر |
| POST | `inbounds/:id/resetClientTraffic/:email` | ریست ترافیک یک کاربر |
| POST | `inbounds/onlines` | کاربران آنلاین |
| GET | `outbounds/` | همهٔ خروجی‌ها |
| POST | `outbounds/test` | تست خروجی |
| GET | `routing/` | همهٔ قوانین |
| POST | `routing/save` | ذخیرهٔ قوانین |
| GET | `server/status` | وضعیت سرور |
| GET | `server/getDb` | دریافت دیتابیس |
| POST | `server/importDB` | بازیابی دیتابیس |
| POST | `server/restartXrayService` | ری‌استارت Xray |

`:clientId` به پروتکل بستگی دارد: در VLESS و VMess شناسهٔ UUID، در Trojan رمز، در Hysteria رمز احراز و در Shadowsocks، WireGuard و MASQUE ایمیل.

## افزودن کاربر

`settings` یک **رشتهٔ** JSON است، نه شیء. زمان به میلی‌ثانیه و ترافیک به بایت است. این نمونه کاربری با ۵۰ گیگابایت به ورودی `1` اضافه می‌کند:

```bash
curl -b cookies.txt -X POST "$BASE/xui/API/inbounds/addClient" \
  -H 'Content-Type: application/json' \
  -d '{
    "id": 1,
    "settings": "{\"clients\":[{\"id\":\"b831381d-6324-4d53-ad4f-8cda48b30811\",\"email\":\"ali\",\"flow\":\"xtls-rprx-vision\",\"totalGB\":53687091200,\"expiryTime\":0,\"limitIp\":2,\"enable\":true,\"subId\":\"ali-7f3k\"}]}"
  }'
```

## پشتیبان شبانه { #nightly-backup }

```bash
curl -fsS -b cookies.txt "$BASE/xui/API/server/getDb" -o "x-ui-$(date +%F).db"
```
