---
title: مدیریت از خط فرمان
description: منوی اسکریپت s-ui، دستورهای آن و گزینه‌های خود برنامه
---

# مدیریت s-ui از خط فرمان

## منو

دستور `s-ui` را تنها اجرا کنید تا منو باز شود.

| شماره | کار |
| --- | --- |
| 1 تا 4 | نصب، به‌روزرسانی، نصب نسخهٔ دلخواه، حذف |
| 5 تا 7 | بازنشانی یا تعیین ورود مدیر، نمایش نام کاربری |
| 8 تا 10 | بازنشانی، تعیین یا نمایش تنظیمات پنل |
| 11 تا 13 | شروع، توقف، ری‌استارت |
| 14 و 15 | وضعیت، گزارش‌ها |
| 16 و 17 | روشن و خاموش کردن اجرای خودکار |
| 18 | BBR |
| 19 | گواهی SSL: گرفتن، ابطال، تمدید، خودامضا |
| 20 | گواهی SSL از طریق کلادفلر |

## دستورهای مستقیم

```bash
s-ui start        # شروع
s-ui stop         # توقف
s-ui restart      # ری‌استارت
s-ui status       # وضعیت
s-ui log          # گزارش‌ها
s-ui enable       # اجرا با روشن شدن سیستم
s-ui disable      # عدم اجرای خودکار
s-ui update       # ارتقا
```

## گزینه‌های خود برنامه { #the-programs-own-options }

اسکریپت دستورهای `admin` و `setting` را منتقل نمی‌کند. خود برنامهٔ `sui` را اجرا کنید. بعد از تغییر، سرویس را ری‌استارت کنید.

```bash
cd /usr/local/s-ui
./sui -v                                          # نسخهٔ پنل و sing-box
./sui uri                                         # آدرس پنل
./sui admin -show                                 # نمایش نام کاربری
./sui admin -username me -password 'secret'       # تعیین اطلاعات ورود
./sui setting -show                               # نمایش تنظیمات
./sui setting -port 20950 -path /abc123/          # پورت و مسیر پنل
./sui setting -subPort 20960 -subPath /xyz789/    # پورت و مسیر سابسکریپشن
./sui setting -certFile /root/cert/example.com/fullchain.pem \
              -keyFile /root/cert/example.com/privkey.pem
./sui setting -clearCert                          # حذف گواهی و برگشت به http
systemctl restart s-ui
```

دستور `./sui admin -reset` نام کاربری را به `admin` برمی‌گرداند و رمز تازه می‌پرسد. با `-yes` چیزی نمی‌پرسد و اطلاعات ورود `admin` / `admin` می‌شود.

!!! danger "خطر"
    دستور `./sui setting -reset` **همهٔ** تنظیمات را پاک می‌کند، از جمله مسیر گواهی‌ها و پیکربندی پایهٔ هسته. قوانین مسیریابی، سرورها و قوانین DNS هم به حالت پیش‌فرض برمی‌گردند. اول [پشتیبان بگیرید](backup.md).

پشتیبان‌گیری از خط فرمان:

```bash
./sui backup -output /root/s-ui-$(date +%F).db -exclude changes,stats
```

در داکر:

```bash
docker exec -it s-ui ./sui admin -show
```

## متغیرهای محیطی

| متغیر | پیش‌فرض | کاربرد |
| --- | --- | --- |
| `SUI_LOG_LEVEL` | `info` | یکی از `debug`، `info`، `warn` یا `error` |
| `SUI_DEBUG` | `false` | حالت اشکال‌زدایی |
| `SUI_DB_FOLDER` | `db` | پوشهٔ دیتابیس |
| `SUI_UID` و `SUI_GID` | خالی (root) | فقط داکر: اجرای پنل با این کاربر. ورودی TUN و پورت پنل کمتر از 1024 به root نیاز دارند |
