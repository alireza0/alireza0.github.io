---
title: API
description: API x-ui с рабочими примерами
---

# API

Входящие, клиенты, исходящие, правила маршрутизации и действия с сервером доступны и через API. Настройки панели и шаблон Xray в него не входят. Полный справочник для вашей версии — на странице **Документация API** в панели. Тот же справочник доступен как файл OpenAPI по адресу `xui/API/openapi.json`.

## Вход

API использует сессию входа. В этих примерах адрес панели — `https://example.com:20530/abc123/`.

```bash
BASE='https://example.com:20530/abc123'

curl -c cookies.txt -X POST "$BASE/login" \
  --data-urlencode 'username=me' \
  --data-urlencode 'password=secret'

curl -b cookies.txt "$BASE/xui/API/inbounds/"
```

Не раскрывайте `cookies.txt` и удалите его после использования.

Все ответы имеют один вид. Проверяйте `success`, а не только HTTP-код.

```json
{ "success": true, "msg": "", "obj": null }
```

## Основные маршруты

Все начинаются с `xui/API/`.

| Метод | Путь | Назначение |
| --- | --- | --- |
| GET | `inbounds/` | Все входящие |
| GET | `inbounds/get/:id` | Одно входящее |
| POST | `inbounds/add`, `inbounds/update/:id`, `inbounds/del/:id` | Добавить, изменить, удалить |
| POST | `inbounds/addClient` | Добавить клиента |
| POST | `inbounds/updateClient/:clientId` | Изменить клиента |
| POST | `inbounds/:id/delClient/:clientId` | Удалить клиента |
| GET | `inbounds/getClientTraffics/:email` | Трафик клиента |
| POST | `inbounds/:id/resetClientTraffic/:email` | Обнулить трафик клиента |
| POST | `inbounds/onlines` | Клиенты онлайн |
| GET | `outbounds/` | Все исходящие |
| POST | `outbounds/test` | Проверить исходящее |
| GET | `routing/` | Все правила |
| POST | `routing/save` | Сохранить правила |
| GET | `server/status` | Состояние сервера |
| GET | `server/getDb` | Скачать базу данных |
| POST | `server/importDB` | Восстановить базу данных |
| POST | `server/restartXrayService` | Перезапустить Xray |

`:clientId` зависит от протокола: UUID для VLESS и VMess, пароль для Trojan, пароль аутентификации для Hysteria и email для Shadowsocks, WireGuard и MASQUE.

## Добавление клиента

`settings` — это JSON-**строка**, а не объект. Время задаётся в миллисекундах, трафик — в байтах. Пример добавляет клиента с 50 ГБ во входящее `1`:

```bash
curl -b cookies.txt -X POST "$BASE/xui/API/inbounds/addClient" \
  -H 'Content-Type: application/json' \
  -d '{
    "id": 1,
    "settings": "{\"clients\":[{\"id\":\"b831381d-6324-4d53-ad4f-8cda48b30811\",\"email\":\"ali\",\"flow\":\"xtls-rprx-vision\",\"totalGB\":53687091200,\"expiryTime\":0,\"limitIp\":2,\"enable\":true,\"subId\":\"ali-7f3k\"}]}"
  }'
```

## Ночная резервная копия

```bash
curl -fsS -b cookies.txt "$BASE/xui/API/server/getDb" -o "x-ui-$(date +%F).db"
```
