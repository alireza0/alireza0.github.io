---
title: API
description: API توکنی s-ui با نمونه‌های آماده
---

# API

رابط `apiv2` برای اسکریپت‌ها ساخته شده و به‌جای ورود از توکن استفاده می‌کند.

## توکن

1. صفحهٔ **ادمین‌ها** و سپس **توکن‌های API** را باز کنید.
2. توکن بسازید و تعداد روز اعتبارش را تعیین کنید.
3. کپی کنید. فقط یک بار نشان داده می‌شود.

توکن همهٔ اختیارهای مدیر خود را دارد. مثل رمز از آن نگهداری کنید.

```bash
SUI='https://example.com:2095/app/apiv2'
TOKEN='your-token'

curl -s -H "Token: $TOKEN" "$SUI/clients"
```

همهٔ جواب‌ها این شکل را دارند. **خطاها هم با HTTP 200 برمی‌گردند**، پس `success` را بررسی کنید.

```json
{ "success": true, "msg": "", "obj": null }
```

## خواندن

| مسیر | نتیجه |
| --- | --- |
| `clients` و `inbounds` | همه، یا یکی با `?id=7`. فهرست همهٔ کاربران `config` و `links` ندارد |
| `outbounds`، `endpoints`، `services`، `tls` | همهٔ موارد از این نوع |
| `rules`، `dnsservers`، `dnsrules` | قوانین مسیریابی، سرورها و قوانین DNS |
| `config` و `settings` | پیکربندی پایهٔ هسته، تنظیمات پنل |
| `onlines` | موارد آنلاین |
| `sessions?resource=user&tag=ali` | اتصال‌های باز یک کاربر |
| `stats?resource=user&tag=ali&limit=100` | تاریخچهٔ ترافیک در `limit` ساعت گذشته |
| `status?r=cpu,mem,net,sys,sbd` | وضعیت سرور و هسته |
| `logs?c=50&l=warning` | آخرین خط‌های گزارش |
| `changes?k=clients&c=20` | لاگ تغییرات |
| `keypairs?k=reality` | کلید تازه. همچنین `tls`، `ech`، `wireguard` و غیره |
| `checkOutbound?tag=germany` | تست خروجی |
| `getdb?exclude=stats,changes` | فایل دیتابیس |

## نوشتن

همه چیز با `POST save` و سه فیلد نوشته می‌شود:

| فیلد | مقدار |
| --- | --- |
| `object` | `clients`، `tls`، `inbounds`، `outbounds`، `endpoints`، `services`، `rules`، `dnsservers`، `dnsrules`، `config` یا `settings` |
| `action` | `new`، `edit` یا `del`. برای `clients` همچنین `addbulk`، `editbulk` و `delbulk`؛ برای `rules` و `dnsrules` همچنین `addbulk`، `replace` و `sort`. برای `settings`: `set` |
| `data` | JSON |

### افزودن کاربر

حجم به بایت و انقضا به ثانیهٔ یونیکس است. `0` یعنی نامحدود.

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  --data-urlencode 'object=clients' \
  --data-urlencode 'action=new' \
  --data-urlencode 'data={"enable":true,"name":"ali-7f3k","inbounds":[1,2],"links":[],"volume":53687091200,"expiry":0,"config":{"vless":{"name":"ali-7f3k","uuid":"b831381d-6324-4d53-ad4f-8cda48b30811","flow":"xtls-rprx-vision"}}}'
```

`links` حتی وقتی خالی است لازم است. `config` برای هر پروتکلی که کاربر استفاده می‌کند یک بخش لازم دارد.

برای ویرایش، اول شیء را بخوانید (کاربر را با `?id=7`)، تغییر دهید و **کل آن** را با `action=edit` بفرستید.

### حذف

شکل `data` به نوع شیء بستگی دارد:

| شیء | `data` | نمونه |
| --- | --- | --- |
| `clients` و `tls` | شماره | `data=7` |
| `inbounds`، `outbounds`، `endpoints`، `services`، `dnsservers` | برچسب، به‌صورت رشتهٔ JSON | `data="vless-in"` |
| `rules` و `dnsrules` | شماره | `data=3` |

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  -d 'object=clients' -d 'action=del' -d 'data=7'

curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  -d 'object=inbounds' -d 'action=del' --data-urlencode 'data="vless-in"'
```

### قوانین و DNS { #rules-and-dns }

از 1.7.0 هر قانون یک شیء جداست. `config` اگر شامل `route.rules`، `dns.servers` یا `dns.rules` باشد رد می‌شود.

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  --data-urlencode 'object=rules' \
  --data-urlencode 'action=new' \
  --data-urlencode 'data={"name":"block-smtp","rule":{"port":[25],"action":"reject"}}'
```

### تنظیمات

مقدارها همیشه رشته هستند و فقط چیزی را که تغییر می‌کند می‌فرستید.

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  --data-urlencode 'object=settings' \
  --data-urlencode 'action=set' \
  --data-urlencode 'data={"subUpdates":"6","subShowInfo":"true"}'
```

## کارهای دیگر

| مسیر (POST) | پارامتر | کاربرد |
| --- | --- | --- |
| `restartSb` | – | ری‌استارت هسته |
| `restartApp` | – | ری‌استارت پنل. ممکن است اتصال قطع شود |
| `maintenance` | `enable=true` یا `false` | متوقف نگه داشتن هسته یا اجرای آن |
| `closeSessions` | `u=ali` | قطع اتصال یک کاربر |
| `resetTraffic` | – | صفر کردن مصرف **همهٔ** کاربران |
| `linkConvert` | `link=vless://…` | تبدیل لینک به خروجی |
| `subConvert` | `link=https://…` | خواندن خروجی‌های یک لینک سابسکریپشن |
| `delChanges` | – | پاک کردن کل لاگ تغییرات |
| `importdb` | `db` (فایل) | **جایگزینی** دیتابیس |

## اسکریپت‌های مفید

کاربرانی که حجمشان تمام شده است:

```bash
curl -s -H "Token: $TOKEN" "$SUI/clients" \
  | jq -r '.obj.clients[] | select(.volume > 0 and (.up + .down) >= .volume) | .name'
```

پشتیبان شبانه:

```bash
curl -fsS -H "Token: $TOKEN" "$SUI/getdb?exclude=stats,changes" -o "s-ui-$(date +%F).db"
```
