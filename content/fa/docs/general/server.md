---
title: آماده‌سازی سرور
description: کارهایی که پیش از نصب پنل روی سرور تازه انجام می‌دهید
---

# آماده‌سازی سرور

این مراحل برای سرور تازهٔ Debian یا Ubuntu است. دستورها را با کاربر `root` اجرا کنید.

## ۱. به‌روزرسانی

```bash
apt update && apt upgrade -y
apt install -y curl ca-certificates
```

اگر هستهٔ سیستم‌عامل به‌روز شد، سرور را ری‌استارت کنید.

## ۲. تنظیم ساعت

VMess وقتی اختلاف ساعت‌ها بیشتر از حدود ۹۰ ثانیه باشد اتصال را رد می‌کند. TLS هم به تاریخ درست نیاز دارد.

```bash
timedatectl set-ntp true
timedatectl
```

در خروجی باید `System clock synchronized: yes` دیده شود.

## ۳. امن کردن SSH

کلید خود را از کامپیوتر خودتان به سرور بفرستید:

```bash
ssh-copy-id root@SERVER_IP
```

مطمئن شوید با کلید وارد می‌شوید. سپس این فایل را بسازید تا ورود با رمز بسته شود:

```bash title="/etc/ssh/sshd_config.d/00-keys-only.conf"
PasswordAuthentication no
PermitRootLogin prohibit-password
```

```bash
sshd -t && systemctl reload ssh
```

!!! warning "هشدار"
    پنجرهٔ SSH فعلی را نبندید تا وقتی که با یک پنجرهٔ دوم با موفقیت وارد شده باشید.

## ۴. فعال کردن BBR { #4-turn-on-bbr }

BBR معمولاً سرعت را در مسیرهای طولانی یا پر از اختلال بهتر می‌کند. منوی هر دو اسکریپت این گزینه را دارد: **21** در `x-ui` و **18** در `s-ui`. روش دستی:

```bash
cat > /etc/sysctl.d/99-bbr.conf <<'EOF'
net.core.default_qdisc = fq
net.ipv4.tcp_congestion_control = bbr
EOF
sysctl --system
sysctl net.ipv4.tcp_congestion_control
```

دستور آخر باید `bbr` را نشان دهد.

## ۵. اتصال دامنه به سرور

یک رکورد `A` با آی‌پی سرور بسازید (و اگر سرور IPv6 دارد، رکورد `AAAA`). دامنه برای گواهی معتبر و استفاده از CDN لازم است. REALITY به دامنه نیاز ندارد.

برای گرفتن اولین گواهی، پراکسی CDN را خاموش کنید (ابر خاکستری در کلادفلر) یا از روش DNS استفاده کنید که در منوی هر دو پنل هست.

## ۶. گرفتن گواهی { #6-get-a-certificate }

اسکریپت پنل‌ها این کار را انجام می‌دهد:

| | گزینهٔ منو | فایل‌ها |
| --- | --- | --- |
| x-ui | **18** مدیریت SSL | `/root/cert/<domain>/fullchain.pem` و `privkey.pem` |
| x-ui با DNS کلادفلر | **19** Cloudflare SSL | `/root/cert/` |
| s-ui | **19** مدیریت SSL | `/root/cert/<domain>/fullchain.pem` و `privkey.pem` |
| s-ui با DNS کلادفلر | **20** Cloudflare SSL | `/root/cert-CF/<domain>/` |

روش معمولی به پورت `80` باز و آزاد نیاز دارد. روش کلادفلر نیاز ندارد و پشت CDN هم کار می‌کند.

!!! warning "هشدار"
    گزینهٔ **19** در x-ui پیش از نوشتن فایل‌های جدید، پوشهٔ `/root/cert` را خالی می‌کند. اگر گواهی دیگری آنجا دارید، اول در جای دیگری کپی کنید.

## ۷. باز کردن پورت‌ها

فقط SSH، پنل، پورت سابسکریپشن و ورودی‌ها را باز کنید. صفحهٔ [فایروال](../security/firewall.md) را ببینید. اگر شرکت ارائه‌دهندهٔ سرور فایروال جداگانه دارد، پورت‌ها را آنجا هم باز کنید.
