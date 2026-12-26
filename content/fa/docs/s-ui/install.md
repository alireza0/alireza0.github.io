---
title: نصب
description: نصب، ارتقا و حذف s-ui
---

# نصب s-ui

یک سرور با دسترسی root لازم دارید. اول [سرور را آماده کنید](../general/server.md).

| سیستم | معماری |
| --- | --- |
| لینوکس | amd64، arm64، armv7، armv6، armv5، 386، s390x |
| ویندوز | amd64، arm64 |

## لینوکس

```bash
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/main/install.sh)
```

برای تغییر زبان نصب، متغیر `SUI_LANG` را یکی از `en`، `fa`، `ru`، `vi`، `zhcn` یا `zhtw` بگذارید:

```bash
SUI_LANG=fa bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/main/install.sh)
```

اسکریپت می‌پرسد که آیا می‌خواهید تنظیمات را تغییر دهید. اگر روی سرور تازه جواب منفی بدهید، نام کاربری و رمز تصادفی می‌سازد. اگر جواب مثبت بدهید ولی اطلاعات ورود مدیر را عوض نکنید، روی سرور تازه همان `admin` / `admin` می‌ماند؛ فوراً عوضش کنید. رمز به‌صورت هش ذخیره می‌شود، پس آن را یادداشت کنید. برای دیدن دوبارهٔ نام کاربری و آدرس:

```bash
/usr/local/s-ui/sui admin -show
/usr/local/s-ui/sui uri
```

مقدارهای پیش‌فرض، اگر عوضشان نکنید:

| | پورت | مسیر |
| --- | --- | --- |
| پنل | `2095` | `/app/` |
| سابسکریپشن | `2096` | `/sub/` |

!!! warning "پیش از اولین ورود"
    بدون گواهی، هر کسی در میان راه می‌تواند ترافیک پنل را بخواند. پیش از وارد کردن رمز، [HTTPS یا تانل SSH](../security/https.md) را راه بیندازید.

## آلپاین

آلپاین `bash` و `curl` ندارد، پس اول آن‌ها را نصب کنید. اسکریپت سرویس OpenRC می‌سازد.

```bash
apk add bash curl
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/main/install.sh)
rc-service s-ui status
```

## داکر

```yaml title="docker-compose.yml"
services:
  s-ui:
    image: alireza7/s-ui
    container_name: s-ui
    hostname: s-ui
    network_mode: host
    volumes:
      - ./db:/app/db
      - ./cert:/app/cert
    restart: unless-stopped
```

```bash
mkdir s-ui && cd s-ui     # فایل docker-compose.yml را اینجا بگذارید
docker compose up -d
```

- با `network_mode: host` هر ورودی تازه فوراً کار می‌کند. اگر به‌جای آن از `ports` استفاده می‌کنید، `2095`، `2096` و پورت **تک‌تک** ورودی‌ها را اضافه کنید و برای Hysteria2 و TUIC عبارت `/udp` را هم بنویسید.
- اولین ورود `admin` / `admin` است. **همان لحظه عوضش کنید.**
- داخل کانتینر گواهی‌ها در `/app/cert` هستند. همین مسیر را در پنل وارد کنید.

## ویندوز

1. فایل ویندوز را از [صفحهٔ نسخه‌ها](https://github.com/alireza0/s-ui/releases/latest) بگیرید و باز کنید.
2. فایل `install-windows.bat` را **به‌عنوان Administrator** اجرا کنید و مراحل را پیش بروید.
3. آدرس `http://localhost:2095/app/` را باز کنید.

## ارتقا

اول [پشتیبان بگیرید](backup.md).

=== "در پنل"

    وقتی نسخهٔ تازه‌ای منتشر شود، پنل آن را نشان می‌دهد. **به‌روزرسانی** را بزنید. این روش برای نصب‌های systemd است و در داکر کار نمی‌کند.

=== "اسکریپت"

    ```bash
    s-ui update
    ```

=== "داکر"

    ```bash
    docker compose pull && docker compose up -d
    ```

!!! warning "ارتقا به 1.7.0"
    - قوانین مسیریابی، سرورهای DNS و قوانین DNS در دیتابیس جابه‌جا می‌شوند. اگر به نسخهٔ قدیمی‌تر برگردید، آن نسخه **آن‌ها را نمی‌بیند**. پشتیبان را نگه دارید.
    - نسخه‌های پیش از 1.6.12 مشکل امنیتی دارند که بعداً رفع شده است. روی آن‌ها نمانید.
    - اسکریپت‌هایی که قوانین یا DNS را از طریق شیء `config` می‌نوشتند باید تغییر کنند. [API](api.md#rules-and-dns) را ببینید.

## نصب یک نسخهٔ مشخص

```bash
VERSION=v1.7.0 && bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/$VERSION/install.sh) $VERSION
```

## فایل‌ها

| مسیر | محتوا |
| --- | --- |
| `/usr/local/s-ui/db/s-ui.db` | دیتابیس |
| `/usr/local/s-ui/sui` | برنامه. sing-box داخل آن است |
| `/usr/bin/s-ui` | اسکریپت مدیریت |
| `/root/cert/` و `/root/cert-CF/` | گواهی‌هایی که اسکریپت گرفته است |
| `/etc/sing-box/self.crt` و `self.key` | گواهی خودامضایی که اسکریپت ساخته است |

## حذف

```bash
s-ui uninstall
```

!!! danger "خطر"
    این کار دیتابیس را هم پاک می‌کند. اول پشتیبان را به بیرون از سرور منتقل کنید.
