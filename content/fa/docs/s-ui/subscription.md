---
title: سابسکریپشن
description: لینک سابسکریپشن، خروجی JSON و Clash و الگوها در s-ui
---

# سابسکریپشن

سرویس سابسکریپشن از ابتدا روشن است. پورت، مسیر و گواهی جداگانه دارد، پس کاربران هیچ‌وقت به آدرس پنل نیاز ندارند.

## لینک

```text
https://DOMAIN:2096/sub/CLIENT_NAME
```

انتهای لینک **نام** کاربر است. کاربر غیرفعال یا نام اشتباه خطای `400` می‌گیرد.

## قالب‌ها

یک آدرس چند خروجی می‌دهد:

| آدرس | خروجی |
| --- | --- |
| `…/sub/NAME` | بر اساس نرم‌افزار درخواست‌کننده. اگر ناشناس باشد، لینک معمولی |
| `…/sub/NAME?format=json` | پیکربندی کامل sing-box |
| `…/sub/NAME?format=clash` | پیکربندی Clash / Mihomo |
| `…/sub/NAME?format=happ` | برای نرم‌افزار Happ |

بدون `format`، پنل نرم‌افزارهای رسمی sing-box، نرم‌افزارهای Clash و Mihomo، و Happ را می‌شناسد. بقیه، از جمله Hiddify، لینک می‌گیرند. اگر نرم‌افزاری خروجی اشتباه گرفت، `format` را به لینک اضافه کنید.

## تنظیمات

**پیکربندی ← سابسکریپشن**

| گزینه | پیش‌فرض | معنی |
| --- | --- | --- |
| پورت و مسیر | `2096` و `/sub/` | مسیر را به چیزی تغییر دهید که حدس زدنش سخت باشد |
| دامنه | خالی | اگر تعیین شود، نام‌های دیگر و آی‌پی تنها رد می‌شوند |
| گواهی و کلید | خالی | برای `https` هر دو لازم‌اند |
| آدرس نهایی سابسکریپشن | خالی | آدرس عمومی، وقتی سرویس پشت nginx یا CDN است |
| زمان بروزرسانی خودکار | `12` | فاصلهٔ به‌روزرسانی در نرم‌افزار به ساعت |
| رمزگذاری | روشن | خروجی Base64 برای لینک‌ها. روشن بماند |
| نمایش اطلاعات کاربر | خاموش | حجم و روز باقی‌مانده را به نام‌ها اضافه می‌کند |
| نام مستعار کاربر در نام نودها | روشن | نام کاربر را اول نام هر کانفیگ می‌گذارد |
| هدرهای سفارشی HTTP | خالی | هدرهای اضافه، هر خط یک `Name: value` |

## الگوی JSON { #json-template }

تب **سابسکریپشن JSON** تعیین می‌کند خروجی sing-box به‌جز سرورها چه چیزی داشته باشد. تا جایی که می‌شود از فرم استفاده کنید.

!!! warning "الگو یک پیکربندی کامل sing-box نیست"
    `rules`، `rule_set` و `final` را در **بالاترین سطح** بنویسید، نه داخل `route`. پنل کلیدهایی را که نشناسد بدون پیام نادیده می‌گیرد.

این الگو سایت‌های ایرانی و آدرس‌های خصوصی را مستقیم باز می‌کند و تبلیغات را می‌بندد:

```json title="الگو"
{
  "rules": [
    { "action": "sniff" },
    { "protocol": "dns", "action": "hijack-dns" },
    { "ip_is_private": true, "action": "route", "outbound": "direct" },
    { "rule_set": "category-ads", "action": "reject" },
    { "rule_set": ["geosite-ir", "geoip-ir"], "action": "route", "outbound": "direct" }
  ],
  "rule_set": [
    {
      "type": "remote",
      "tag": "geosite-ir",
      "format": "binary",
      "url": "https://raw.githubusercontent.com/Chocolate4U/Iran-sing-box-rules/rule-set/geosite-ir.srs"
    },
    {
      "type": "remote",
      "tag": "geoip-ir",
      "format": "binary",
      "url": "https://raw.githubusercontent.com/Chocolate4U/Iran-sing-box-rules/rule-set/geoip-ir.srs"
    },
    {
      "type": "remote",
      "tag": "category-ads",
      "format": "binary",
      "url": "https://raw.githubusercontent.com/Chocolate4U/Iran-sing-box-rules/rule-set/geosite-category-ads-all.srs"
    }
  ],
  "final": "proxy"
}
```

- خروجی‌های `proxy` (انتخاب دستی)، `auto` (سریع‌ترین) و `direct` را خود پنل می‌سازد. می‌توانید در قوانین از این نام‌ها استفاده کنید.
- وقتی `rules` را بنویسید، قوانین پیش‌فرض **اضافه نمی‌شوند**. `sniff` را فراموش نکنید.
- `inbounds` در الگو کاملاً جای ورودی‌های پیش‌فرض را می‌گیرد.

نتیجه را با همان نسخهٔ sing-box که کاربران دارند آزمایش کنید:

```bash
curl -o config.json "https://DOMAIN:2096/sub/NAME?format=json"
sing-box check -c config.json
```

## الگوی Clash

تب **سابسکریپشن CLASH** یک پیکربندی معمولی Clash می‌گیرد. پنل سرورها و گروه‌های `Proxy` و `Auto` را به آن اضافه می‌کند.

```yaml title="الگو"
mixed-port: 7890
mode: rule
log-level: info

dns:
  enable: true
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  nameserver:
    - https://1.1.1.1/dns-query

proxy-groups:
  - name: Germany
    type: url-test
    filter: "(?i)de|germany"
    url: http://www.gstatic.com/generate_204
    interval: 300

rules:
  - GEOIP,Private,DIRECT
  - GEOSITE,category-ads-all,REJECT
  - GEOSITE,category-ir,DIRECT
  - GEOIP,IR,DIRECT
  - MATCH,Proxy
```

- `filter` سرورهایی را که نامشان با آن بخواند در گروه می‌گذارد.
- **غیرفعال‌سازی گروه‌های پیش‌فرض** گروه‌های `Proxy` و `Auto` را حذف می‌کند. در این حالت هر گروهی که در قوانین آمده باید در الگوی شما باشد.
- با **پشتیبانی از 'all'**، کلمهٔ `all` در `proxies` یک گروه یعنی همهٔ سرورها.
- **فعال‌سازی پیش‌فرض UDP** به سرورها `udp: true` اضافه می‌کند. بدون آن Mihomo از UDP استفاده نمی‌کند.

## اگر کار نکرد

| مشکل | علت |
| --- | --- |
| خطای `400` | نام اشتباه است یا کاربر غیرفعال است |
| فهرست خالی است | برای کاربر ورودی انتخاب نشده است |
| Snell، Naive یا ShadowTLS در Clash نیست | خروجی Clash آن‌ها را ندارد. از JSON استفاده کنید |
| خطای `rule-set not found` در نرم‌افزار | `rule_set` داخل `route` نوشته شده است |
| هیچ چیز باز نمی‌شود | پورت سابسکریپشن در فایروال بسته است |
