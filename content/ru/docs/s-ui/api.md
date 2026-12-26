---
title: API
description: API s-ui с токеном и рабочими примерами
---

# API

API под `apiv2` рассчитан на скрипты. Вместо входа он использует токен.

## Токен

1. Откройте **Администраторы**, затем **Токены API**.
2. Создайте токен и укажите, сколько дней он действует.
3. Скопируйте его. Он показывается только один раз.

Токен имеет все права своего администратора. Храните его как пароль.

```bash
SUI='https://example.com:2095/app/apiv2'
TOKEN='your-token'

curl -s -H "Token: $TOKEN" "$SUI/clients"
```

Все ответы имеют такой вид. **Ошибки тоже приходят с HTTP 200**, поэтому проверяйте `success`.

```json
{ "success": true, "msg": "", "obj": null }
```

## Чтение

| Путь | Результат |
| --- | --- |
| `clients`, `inbounds` | Все или один через `?id=7`. В списке всех клиентов нет `config` и `links` |
| `outbounds`, `endpoints`, `services`, `tls` | Все объекты этого вида |
| `rules`, `dnsservers`, `dnsrules` | Правила маршрутизации, DNS-серверы и правила DNS |
| `config`, `settings` | Базовая конфигурация ядра, настройки панели |
| `onlines` | Что сейчас онлайн |
| `sessions?resource=user&tag=ali` | Открытые соединения клиента |
| `stats?resource=user&tag=ali&limit=100` | История трафика за последние `limit` часов |
| `status?r=cpu,mem,net,sys,sbd` | Состояние сервера и ядра |
| `logs?c=50&l=warning` | Последние строки журнала |
| `changes?k=clients&c=20` | Журнал изменений |
| `keypairs?k=reality` | Новые ключи. Также `tls`, `ech`, `wireguard` и другие |
| `checkOutbound?tag=germany` | Проверка исходящего |
| `getdb?exclude=stats,changes` | Файл базы данных |

## Запись

Всё записывается через `POST save` с тремя полями:

| Поле | Значение |
| --- | --- |
| `object` | `clients`, `tls`, `inbounds`, `outbounds`, `endpoints`, `services`, `rules`, `dnsservers`, `dnsrules`, `config` или `settings` |
| `action` | `new`, `edit` или `del`. У `clients` есть также `addbulk`, `editbulk` и `delbulk`; у `rules` и `dnsrules` — `addbulk`, `replace` и `sort`. Для `settings`: `set` |
| `data` | JSON |

### Добавить клиента

Объём задаётся в байтах, срок — в Unix-секундах. `0` — без ограничений.

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  --data-urlencode 'object=clients' \
  --data-urlencode 'action=new' \
  --data-urlencode 'data={"enable":true,"name":"ali-7f3k","inbounds":[1,2],"links":[],"volume":53687091200,"expiry":0,"config":{"vless":{"name":"ali-7f3k","uuid":"b831381d-6324-4d53-ad4f-8cda48b30811","flow":"xtls-rprx-vision"}}}'
```

`links` обязателен, даже если пуст. В `config` нужен раздел для каждого протокола, которым пользуется клиент.

Чтобы изменить объект, сначала прочитайте его (клиента — с `?id=7`), измените и отправьте **весь объект** с `action=edit`.

### Удаление

Вид `data` зависит от объекта:

| Объект | `data` | Пример |
| --- | --- | --- |
| `clients`, `tls` | число | `data=7` |
| `inbounds`, `outbounds`, `endpoints`, `services`, `dnsservers` | тег в виде JSON-строки | `data="vless-in"` |
| `rules`, `dnsrules` | число | `data=3` |

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  -d 'object=clients' -d 'action=del' -d 'data=7'

curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  -d 'object=inbounds' -d 'action=del' --data-urlencode 'data="vless-in"'
```

### Правила и DNS

Начиная с 1.7.0 каждое правило — отдельный объект. `config`, содержащий `route.rules`, `dns.servers` или `dns.rules`, отклоняется.

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  --data-urlencode 'object=rules' \
  --data-urlencode 'action=new' \
  --data-urlencode 'data={"name":"block-smtp","rule":{"port":[25],"action":"reject"}}'
```

### Настройки

Значения всегда строки, отправляются только изменяемые.

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  --data-urlencode 'object=settings' \
  --data-urlencode 'action=set' \
  --data-urlencode 'data={"subUpdates":"6","subShowInfo":"true"}'
```

## Другие действия

| Путь (POST) | Параметр | Назначение |
| --- | --- | --- |
| `restartSb` | – | Перезапустить ядро |
| `restartApp` | – | Перезапустить панель. Соединение может оборваться |
| `maintenance` | `enable=true` или `false` | Держать ядро остановленным или запустить его |
| `closeSessions` | `u=ali` | Отключить клиента |
| `resetTraffic` | – | Обнулить расход **всех** клиентов |
| `linkConvert` | `link=vless://…` | Превратить ссылку в исходящее |
| `subConvert` | `link=https://…` | Прочитать исходящие из ссылки подписки |
| `delChanges` | – | Удалить весь журнал изменений |
| `importdb` | `db` (файл) | **Заменить** базу данных |

## Полезные скрипты

Клиенты, израсходовавшие объём:

```bash
curl -s -H "Token: $TOKEN" "$SUI/clients" \
  | jq -r '.obj.clients[] | select(.volume > 0 and (.up + .down) >= .volume) | .name'
```

Ночная резервная копия:

```bash
curl -fsS -H "Token: $TOKEN" "$SUI/getdb?exclude=stats,changes" -o "s-ui-$(date +%F).db"
```
