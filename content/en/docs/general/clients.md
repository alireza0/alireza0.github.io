---
title: Client apps
description: Which app to install on each device, and which subscription format it takes
---

# Client apps

Get apps only from the project's own page or an official store. Copies with similar names are common.

| App | Platforms | Core | Best subscription format |
| --- | --- | --- | --- |
| [v2rayNG](https://github.com/2dust/v2rayNG) | Android | Xray | Links |
| [v2rayN](https://github.com/2dust/v2rayN) | Windows, Linux, macOS | Xray, sing-box | Links |
| [Hiddify](https://github.com/hiddify/hiddify-app) | Android, iOS, Windows, macOS, Linux | sing-box | Links |
| [sing-box](https://sing-box.sagernet.org/clients/) | Android, iOS, macOS | sing-box | sing-box JSON (s-ui) |
| [Throne](https://github.com/throneproj/Throne) | Windows, Linux, macOS | sing-box | Links |
| [Clash Verge Rev](https://github.com/clash-verge-rev/clash-verge-rev) | Windows, macOS, Linux | mihomo | Clash (s-ui) |
| [FlClash](https://github.com/concord-net/FlClash) | Android, Windows, macOS, Linux | mihomo | Clash (s-ui) |
| [Clash Meta for Android](https://github.com/MetaCubeX/ClashMetaForAndroid) | Android | mihomo | Clash (s-ui) |

NekoRay and NekoBox for Android are no longer maintained. Move their users to one of the apps above.

## What to send a user

Send the **subscription link**, not single configs. When you change an address or add an inbound, the user only needs to refresh.

- x-ui: `https://DOMAIN:2096/sub/SUB_ID`. See [Subscription in x-ui](../x-ui/subscription.md).
- s-ui: `https://DOMAIN:2096/sub/CLIENT_NAME`. See [Subscription in s-ui](../s-ui/subscription.md).

## If a feature does not work in an app

- **XHTTP, VLESS encryption** and other new Xray features work only in apps with a recent Xray core. The official sing-box does not support XHTTP.
- **Hysteria2, TUIC and AnyTLS** depend on the app's core and version.
- Update the app before you change the server.

## Send local sites directly

Ask users to set local websites to **direct** in the app. The site then opens faster, and your server does not send traffic back into the country. See [Routing for safety](../security/routing.md).
