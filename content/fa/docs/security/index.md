---
title: نکات امنیتی
description: برای اینکه سرور شما شناسایی و فیلتر نشود چه کارهایی باید کرد
---

# نکات امنیتی

دو خطر سرور پراکسی را تهدید می‌کند: کسی وارد پنل شود، یا سیستم فیلترینگ و ربات‌هایش سرور را بشناسند و آی‌پی آن را ببندند. صفحه‌های این بخش هر دو را پوشش می‌دهند.

<div class="cards" markdown="span">
<a href="https/"><span>:material-shield-lock:</span><strong>اتصال به پنل</strong><span>گواهی، nginx و تانل SSH</span></a>
<a href="firewall/"><span>:material-wall:</span><strong>فایروال</strong><span>فقط پورت‌های لازم باز باشد</span></a>
<a href="fallback/"><span>:material-swap-horizontal:</span><strong>فالبک</strong><span>چند سرویس و یک سایت واقعی روی پورت 443</span></a>
<a href="chains/"><span>:material-link-variant:</span><strong>زنجیره پراکسی‌ها</strong><span>CDN، سرور واسطه و چند هسته</span></a>
<a href="reverse/"><span>:material-source-branch:</span><strong>تانل معکوس</strong><span>سرور خارج به سرور داخلی وصل می‌شود</span></a>
<a href="routing/"><span>:material-routes:</span><strong>مسیریابی امن</strong><span>چه چیزهایی نباید از سرور بیرون برود</span></a>
</div>

## چک‌لیست

- [ ] پنل فقط با HTTPS یا از تانل SSH باز می‌شود
- [ ] پورت و مسیر پنل پیش‌فرض نیست و رمز آن بلند و منحصربه‌فرد است
- [ ] SSH فقط با کلید باز می‌شود
- [ ] فایروال فقط پورت‌های در حال استفاده را باز گذاشته است
- [ ] هیچ ورودی‌ای بدون TLS، REALITY یا رمزنگاری نیست
- [ ] آدرس‌های خصوصی و بیت‌تورنت در قوانین مسدود شده‌اند
- [ ] مسیر و شناسه‌های سابسکریپشن قابل حدس نیستند
- [ ] یک پشتیبان تازه بیرون از سرور دارید
- [ ] پنل و هسته به‌روز هستند
