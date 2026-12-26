---
title: 客户端软件
description: 各类设备应安装哪款软件，以及它使用哪种订阅格式
---

# 客户端软件

只从项目自己的页面或官方应用商店获取软件。名称相似的仿冒版本很常见。

| 软件 | 平台 | 内核 | 最佳订阅格式 |
| --- | --- | --- | --- |
| [v2rayNG](https://github.com/2dust/v2rayNG) | Android | Xray | 链接 |
| [v2rayN](https://github.com/2dust/v2rayN) | Windows、Linux、macOS | Xray、sing-box | 链接 |
| [Hiddify](https://github.com/hiddify/hiddify-app) | Android、iOS、Windows、macOS、Linux | sing-box | 链接 |
| [sing-box](https://sing-box.sagernet.org/clients/) | Android、iOS、macOS | sing-box | sing-box JSON（s-ui） |
| [Throne](https://github.com/throneproj/Throne) | Windows、Linux、macOS | sing-box | 链接 |
| [Clash Verge Rev](https://github.com/clash-verge-rev/clash-verge-rev) | Windows、macOS、Linux | mihomo | Clash（s-ui） |
| [FlClash](https://github.com/concord-net/FlClash) | Android、Windows、macOS、Linux | mihomo | Clash（s-ui） |
| [Clash Meta for Android](https://github.com/MetaCubeX/ClashMetaForAndroid) | Android | mihomo | Clash（s-ui） |

NekoRay 和 NekoBox for Android 已停止维护。请让其用户改用上述软件之一。

## 发给用户什么

发送**订阅链接**，而不是单个配置。当你修改地址或添加入站时，用户只需刷新即可。

- x-ui：`https://DOMAIN:2096/sub/SUB_ID`。参见 [x-ui 订阅](../x-ui/subscription.md)。
- s-ui：`https://DOMAIN:2096/sub/CLIENT_NAME`。参见 [s-ui 订阅](../s-ui/subscription.md)。

## 某功能在软件中无法使用时

- **XHTTP、VLESS 加密**及其他 Xray 新功能仅在内置较新 Xray 内核的软件中可用。官方 sing-box 不支持 XHTTP。
- **Hysteria2、TUIC 和 AnyTLS** 取决于软件的内核及版本。
- 在修改服务器之前先更新客户端软件。

## 本地网站直连

请让用户在客户端中将本地网站设为**直连**。这样网站打开更快，你的服务器也不会把流量再发回国内。参见[安全路由](../security/routing.md)。
