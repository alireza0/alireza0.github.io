---
title: مدیریت از خط فرمان
description: منوی اسکریپت x-ui، دستورهای آن و گزینه‌های خود برنامه
---

# مدیریت x-ui از خط فرمان

## منو

دستور `x-ui` را تنها اجرا کنید تا منو باز شود.

| شماره | کار |
| --- | --- |
| 1 تا 4 | نصب، به‌روزرسانی، نصب نسخهٔ قدیمی، حذف |
| 5 | بازنشانی نام کاربری و رمز |
| 6 | بازنشانی مسیر پنل |
| 7 | بازنشانی تنظیمات پنل |
| 8 | تعیین پورت |
| 9 | نمایش تنظیمات و آدرس فعلی |
| 10 تا 12 | شروع، توقف و ری‌استارت پنل |
| 13 | ری‌استارت Xray به‌تنهایی |
| 14 و 15 | وضعیت، گزارش‌ها |
| 16 و 17 | روشن و خاموش کردن اجرای خودکار |
| 18 | گواهی SSL: گرفتن، ابطال، تمدید، نمایش، تنظیم برای پنل |
| 19 | گواهی SSL از طریق کلادفلر |
| 20 | فایروال (ufw) |
| 21 | BBR |
| 22 | به‌روزرسانی فایل‌های جغرافیایی |
| 23 | تست سرعت |

## دستورهای مستقیم

```bash
x-ui start          # شروع
x-ui stop           # توقف
x-ui restart        # ری‌استارت پنل و Xray
x-ui restart-xray   # ری‌استارت Xray
x-ui status         # وضعیت
x-ui settings       # اطلاعات ورود و آدرس
x-ui log            # گزارش‌ها
x-ui enable         # اجرا با روشن شدن سیستم
x-ui disable        # عدم اجرای خودکار
x-ui update         # ارتقا
x-ui install        # نصب
x-ui uninstall      # حذف
```

## گزینه‌های خود برنامه { #the-programs-own-options }

این دستورها وقتی پنل باز نمی‌شود هم کار می‌کنند. بعد از تغییر، پنل را ری‌استارت کنید.

```bash
cd /usr/local/x-ui
./x-ui setting -show                              # نمایش تنظیمات
./x-ui setting -port 20530                        # پورت
./x-ui setting -webBasePath /abc123/              # مسیر
./x-ui setting -username me -password 'secret'    # ورود
./x-ui setting -reset                             # برگشت به پیش‌فرض
./x-ui uri                                        # آدرس پنل
./x-ui cert -webCert /root/cert/example.com/fullchain.pem \
            -webCertKey /root/cert/example.com/privkey.pem
systemctl restart x-ui
```

گزینه‌های ربات تلگرام: `-enabletgbot`، `-tgbottoken`، `-tgbotchatid`، `-tgbotRuntime` و `-tgbotproxy`.

در داکر همین گزینه‌ها را داخل کانتینر اجرا کنید:

```bash
docker exec -it x-ui ./x-ui setting -show
```

## متغیرهای محیطی

| متغیر | پیش‌فرض | کاربرد |
| --- | --- | --- |
| `XUI_LOG_LEVEL` | `info` | یکی از `debug`، `info`، `warn` یا `error` |
| `XUI_DEBUG` | `false` | حالت اشکال‌زدایی |
| `XUI_BIN_FOLDER` | `bin` | پوشهٔ Xray و فایل‌های جغرافیایی |
| `XUI_DB_FOLDER` | `/etc/x-ui` | پوشهٔ دیتابیس |
