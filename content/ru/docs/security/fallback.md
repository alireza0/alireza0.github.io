---
title: Fallback
description: Несколько сервисов и настоящий сайт за одним портом в Xray
---

# Fallback

Fallback — это функция Xray, поэтому страница относится к **x-ui**. Одно входящее слушает порт `443`. Если посетитель — действительный пользователь, соединение идёт дальше. Если нет, Xray передаёт его **без изменений** другому сервису, например настоящему сайту.

<div class="flow"><span>Посетитель</span><span>Xray на 443<br><small>TLS + VLESS или Trojan</small></span><span>Действительный пользователь → интернет<br>Путь <code>/ws</code> → внутреннее входящее<br>Всё остальное → сайт</span></div>

## Для чего это нужно

1. **Один порт на всё.** Трафик на известном порту вроде `443` привлекает меньше внимания, чем несколько необычных портов.
2. **Ответ на активное зондирование.** Подключившийся бот видит обычный сайт с действительным сертификатом.
3. **Несколько протоколов вместе.** Каждый путь ведёт в своё входящее.

## Условия

- Основное входящее должно быть **VLESS или Trojan** поверх **TCP (RAW)** с **TLS**.
- У сервисов за ним **не должно быть TLS**, так как основное входящее его уже сняло.
- Выбор по пути работает только с HTTP/1.1. Уберите `h2` из ALPN основного входящего и оставьте `http/1.1`. Для путей подходят WebSocket и HTTPUpgrade.

!!! note "REALITY делает это сам"
    При REALITY незнакомые посетители передаются на сайт-цель, поэтому fallback обычно не нужен.

## Пример

VLESS с Vision на `443`, VLESS поверх WebSocket на пути `/ws` и сайт на nginx для всех остальных.

### 1. Сайт

Пусть nginx слушает только внутри сервера:

```nginx title="/etc/nginx/conf.d/fallback.conf"
server {
    listen 127.0.0.1:8080;
    server_name _;
    root /var/www/html;
}
```

Положите в `/var/www/html` обычный на вид сайт. Стандартная страница nginx выглядит подозрительно.

### 2. Внутреннее входящее

В x-ui создайте входящее VLESS: **Прослушиваемый IP** `127.0.0.1`, порт `10001`, WebSocket с путём `/ws`, безопасность **none**.

### 3. Основное входящее

Создайте входящее VLESS на `443`, TCP (RAW), TLS с вашим сертификатом, ALPN `http/1.1`, flow `xtls-rprx-vision` для пользователей. В разделе **Fallbacks** добавьте две строки:

| Путь | Dest |
| --- | --- |
| `/ws` | `10001` |
| пусто | `8080` |

Строки с путём идут первыми. Строка без пути — для всего остального. Одно число означает порт на этом же сервере.

То же в конфигурации Xray:

```json title="Входящие"
{
  "inbounds": [
    {
      "tag": "main",
      "port": 443,
      "protocol": "vless",
      "settings": {
        "clients": [
          { "id": "b831381d-6324-4d53-ad4f-8cda48b30811", "flow": "xtls-rprx-vision" }
        ],
        "decryption": "none",
        "fallbacks": [
          { "path": "/ws", "dest": 10001 },
          { "dest": 8080 }
        ]
      },
      "streamSettings": {
        "network": "raw",
        "security": "tls",
        "tlsSettings": {
          "alpn": ["http/1.1"],
          "certificates": [
            {
              "certificateFile": "/root/cert/example.com/fullchain.pem",
              "keyFile": "/root/cert/example.com/privkey.pem"
            }
          ]
        }
      }
    },
    {
      "tag": "inner-ws",
      "listen": "127.0.0.1",
      "port": 10001,
      "protocol": "vless",
      "settings": {
        "clients": [{ "id": "5783a3e7-e373-51cd-8642-c83782b807c5" }],
        "decryption": "none"
      },
      "streamSettings": {
        "network": "ws",
        "wsSettings": { "path": "/ws" }
      }
    }
  ],
  "outbounds": [{ "protocol": "freedom", "tag": "direct" }]
}
```

### 4. Ссылка внутреннего входящего

Собственная ссылка внутреннего входящего указывает на `127.0.0.1` без TLS, поэтому пользователи не смогут ею пользоваться. Добавьте ему **Внешний прокси** с TLS, доменом и портом `443`.

Если написать в **Прослушиваемый IP** `@name` вместо адреса, x-ui сам найдёт основное входящее и сделает правильную ссылку в подписке. В основном входящем укажите `@name` и в **Dest**. Это работает только в Linux.

## Проверка

```bash
curl -I https://example.com/       # the website must answer
curl -I https://example.com/ws     # an error from the inner inbound, not the website
```

## Вариант с nginx впереди

Можно поставить на `443` nginx и передавать путь в Xray. Это удобно, когда на сервере уже есть сайты. Но тогда вы теряете Vision, потому что TLS снимает nginx.

Подробнее: [Fallback в документации Xray](https://xtls.github.io/en/config/features/fallback.html).
