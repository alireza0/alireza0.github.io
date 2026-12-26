---
title: نصب
description: نصب، ارتقا و حذف x-ui
---

# نصب x-ui

یک سرور لینوکس با دسترسی root لازم دارید. معماری‌های amd64، arm64، armv7، armv6، armv5، 386 و s390x پشتیبانی می‌شوند. اول [سرور را آماده کنید](../general/server.md).

## نصب سریع

```bash
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/x-ui/main/install.sh)
```

در نصب تازه، اسکریپت فقط می‌پرسد که آیا می‌خواهید پورت را خودتان انتخاب کنید. نام کاربری، رمز و مسیر تصادفی ساخته می‌شوند و اگر پورتی انتخاب نکنید، پورت هم تصادفی است. برای دیدن دوبارهٔ آن‌ها:

```bash
x-ui settings
```

!!! warning "پیش از اولین ورود"
    بدون گواهی، هر کسی در میان راه می‌تواند ترافیک پنل را بخواند. پیش از وارد کردن رمز، [HTTPS یا تانل SSH](../security/https.md) را راه بیندازید.

## نصب بدون پرسش

برای نصب خودکار مناسب است. هر متغیری که ننویسید مقدار تصادفی می‌گیرد.

```bash
XUI_NONINTERACTIVE=1 XUI_USERNAME=me XUI_PASSWORD='a-long-password' \
XUI_PANEL_PORT=20530 XUI_WEB_BASE_PATH=abc123 \
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/x-ui/main/install.sh)
```

این مقدارها فقط وقتی اعمال می‌شوند که ورود پنل هنوز `admin` پیش‌فرض باشد. تنظیمات پنل موجود عوض نمی‌شود.

## داکر

```bash
curl -fsSL https://get.docker.com | sh
mkdir x-ui && cd x-ui
```

```yaml title="docker-compose.yml"
services:
  x-ui:
    image: alireza7/x-ui
    container_name: x-ui
    network_mode: host
    cap_add:
      - NET_ADMIN
    environment:
      XRAY_VMESS_AEAD_FORCED: "false"
    volumes:
      - ./db/:/etc/x-ui/
      - ./cert/:/root/cert/
    restart: unless-stopped
```

```bash
docker compose up -d
```

همین ایمیج با نام `ghcr.io/alireza0/x-ui` هم منتشر می‌شود.

- پنل روی پورت `54321` با `admin` / `admin` باز می‌شود. **همان لحظه رمز و مسیر را عوض کنید.**
- با `network_mode: host` هر ورودی تازه بدون تعریف پورت کار می‌کند.
- `NET_ADMIN` برای محدودیت IP لازم است.

## ویندوز

فایل `x-ui-windows-amd64.zip` را از [صفحهٔ نسخه‌ها](https://github.com/alireza0/x-ui/releases) بگیرید، از حالت فشرده خارج کنید و `xui-release.exe` را اجرا کنید. پنل در `http://localhost:54321` با `admin` / `admin` باز می‌شود. اسکریپت مدیریت و محدودیت IP فقط در لینوکس کار می‌کنند.

## ارتقا

اول [پشتیبان بگیرید](backup.md).

=== "اسکریپت"

    ```bash
    x-ui update
    ```

=== "داکر"

    ```bash
    docker compose pull && docker compose up -d
    ```

ارتقا تنظیمات و کاربران را نگه می‌دارد.

!!! warning "ارتقا به 1.16"
    - به Xray-core نسخهٔ **26.11.9** یا جدیدتر نیاز دارد. نسخهٔ مناسب داخل بسته هست. از صفحهٔ نمای کلی به نسخهٔ قدیمی‌تر نروید.
    - گزینهٔ `allowInsecure` حذف شده است. برای خروجی‌هایی که گواهی خودامضا دارند از **گواهی Peer ثابت** یا **تأیید گواهی Peer با نام** استفاده کنید.
    - پنل پیکربندی‌ای را که Xray قبول نکند ذخیره نمی‌کند. اگر ذخیره نشد، پیام را بخوانید. نام فیلد اشتباه در آن هست.

## نصب یک نسخهٔ مشخص

```bash
VERSION=1.8.0 && bash <(curl -Ls "https://raw.githubusercontent.com/alireza0/x-ui/$VERSION/install.sh") $VERSION
```

نام بعضی نسخه‌ها با `v` شروع می‌شود، مثل `v1.15.0`. نام را دقیقاً همان‌طور بنویسید که در [صفحهٔ نسخه‌ها](https://github.com/alireza0/x-ui/releases) آمده است.

دیتابیس جدیدتر ممکن است با نسخهٔ قدیمی کار نکند. پشتیبانی را بازیابی کنید که با همان نسخه گرفته شده باشد.

## فایل‌ها

| مسیر | محتوا |
| --- | --- |
| `/etc/x-ui/x-ui.db` | دیتابیس: تنظیمات، ورودی‌ها، کاربران |
| `/usr/local/x-ui/` | برنامه و Xray |
| `/usr/bin/x-ui` | اسکریپت مدیریت |
| `/root/cert/` | گواهی‌هایی که اسکریپت گرفته است |

## حذف

```bash
x-ui uninstall
```

!!! danger "خطر"
    این کار پوشهٔ `/etc/x-ui` و دیتابیس را هم پاک می‌کند. اول پشتیبان را به بیرون از سرور منتقل کنید.
