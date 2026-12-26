---
title: نرم‌افزارهای کاربر
description: روی هر دستگاه کدام نرم‌افزار را نصب کنیم و هر کدام چه سابسکریپشنی می‌گیرد
---

# نرم‌افزارهای کاربر

نرم‌افزار را فقط از صفحهٔ خود پروژه یا فروشگاه رسمی بگیرید. نسخه‌های تقلبی با نام مشابه زیاد است.

| نرم‌افزار | سیستم‌عامل | هسته | بهترین نوع سابسکریپشن |
| --- | --- | --- | --- |
| [v2rayNG](https://github.com/2dust/v2rayNG) | اندروید | Xray | لینک |
| [v2rayN](https://github.com/2dust/v2rayN) | ویندوز، لینوکس، مک | Xray و sing-box | لینک |
| [Hiddify](https://github.com/hiddify/hiddify-app) | اندروید، iOS، ویندوز، مک، لینوکس | sing-box | لینک |
| [sing-box](https://sing-box.sagernet.org/clients/) | اندروید، iOS، مک | sing-box | JSON سینگ‌باکس (s-ui) |
| [Throne](https://github.com/throneproj/Throne) | ویندوز، لینوکس، مک | sing-box | لینک |
| [Clash Verge Rev](https://github.com/clash-verge-rev/clash-verge-rev) | ویندوز، مک، لینوکس | mihomo | Clash (s-ui) |
| [FlClash](https://github.com/concord-net/FlClash) | اندروید، ویندوز، مک، لینوکس | mihomo | Clash (s-ui) |
| [Clash Meta for Android](https://github.com/MetaCubeX/ClashMetaForAndroid) | اندروید | mihomo | Clash (s-ui) |

توسعهٔ NekoRay و NekoBox اندروید متوقف شده است. کاربران آن‌ها را به یکی از نرم‌افزارهای بالا منتقل کنید.

## چه چیزی به کاربر بدهیم

**لینک سابسکریپشن** بدهید، نه کانفیگ تکی. وقتی آدرسی را عوض می‌کنید یا ورودی تازه‌ای می‌سازید، کاربر فقط باید به‌روزرسانی را بزند.

- x-ui: `https://DOMAIN:2096/sub/SUB_ID`. [سابسکریپشن در x-ui](../x-ui/subscription.md) را ببینید.
- s-ui: `https://DOMAIN:2096/sub/CLIENT_NAME`. [سابسکریپشن در s-ui](../s-ui/subscription.md) را ببینید.

## اگر قابلیتی در نرم‌افزار کار نکرد

- **XHTTP، رمزنگاری VLESS** و دیگر قابلیت‌های تازهٔ Xray فقط در نرم‌افزارهایی کار می‌کنند که هستهٔ Xray جدید دارند. نسخهٔ رسمی sing-box از XHTTP پشتیبانی نمی‌کند.
- **Hysteria2، TUIC و AnyTLS** به هسته و نسخهٔ نرم‌افزار بستگی دارند.
- پیش از تغییر سرور، نرم‌افزار را به‌روز کنید.

## سایت‌های داخلی را مستقیم باز کنید

از کاربران بخواهید سایت‌های داخلی را در نرم‌افزار روی **مستقیم** (direct) بگذارند. آن سایت‌ها سریع‌تر باز می‌شوند و سرور شما ترافیک را دوباره به داخل کشور نمی‌فرستد. [مسیریابی امن](../security/routing.md) را ببینید.
