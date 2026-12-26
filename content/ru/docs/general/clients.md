---
title: Клиентские приложения
description: Какое приложение установить на каждое устройство и какой формат подписки оно принимает
---

# Клиентские приложения

Скачивайте приложения только со страницы самого проекта или из официального магазина. Копии с похожими названиями встречаются часто.

| Приложение | Платформы | Ядро | Лучший формат подписки |
| --- | --- | --- | --- |
| [v2rayNG](https://github.com/2dust/v2rayNG) | Android | Xray | Ссылки |
| [v2rayN](https://github.com/2dust/v2rayN) | Windows, Linux, macOS | Xray, sing-box | Ссылки |
| [Hiddify](https://github.com/hiddify/hiddify-app) | Android, iOS, Windows, macOS, Linux | sing-box | Ссылки |
| [sing-box](https://sing-box.sagernet.org/clients/) | Android, iOS, macOS | sing-box | sing-box JSON (s-ui) |
| [Throne](https://github.com/throneproj/Throne) | Windows, Linux, macOS | sing-box | Ссылки |
| [Clash Verge Rev](https://github.com/clash-verge-rev/clash-verge-rev) | Windows, macOS, Linux | mihomo | Clash (s-ui) |
| [FlClash](https://github.com/concord-net/FlClash) | Android, Windows, macOS, Linux | mihomo | Clash (s-ui) |
| [Clash Meta for Android](https://github.com/MetaCubeX/ClashMetaForAndroid) | Android | mihomo | Clash (s-ui) |

NekoRay и NekoBox для Android больше не поддерживаются. Переведите их пользователей на одно из приложений выше.

## Что отправлять пользователю

Отправляйте **ссылку подписки**, а не отдельные конфиги. Когда вы меняете адрес или добавляете входящее, пользователю достаточно обновить подписку.

- x-ui: `https://DOMAIN:2096/sub/SUB_ID`. См. [Подписка в x-ui](../x-ui/subscription.md).
- s-ui: `https://DOMAIN:2096/sub/CLIENT_NAME`. См. [Подписка в s-ui](../s-ui/subscription.md).

## Если функция не работает в приложении

- **XHTTP, шифрование VLESS** и другие новые функции Xray работают только в приложениях со свежим ядром Xray. Официальный sing-box не поддерживает XHTTP.
- **Hysteria2, TUIC и AnyTLS** зависят от ядра приложения и его версии.
- Обновите приложение, прежде чем менять что-то на сервере.

## Направляйте местные сайты напрямую

Попросите пользователей настроить в приложении местные сайты на **direct**. Тогда сайт открывается быстрее, а ваш сервер не отправляет трафик обратно в страну. См. [Безопасная маршрутизация](../security/routing.md).
