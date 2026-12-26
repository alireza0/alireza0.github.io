---
title: Командная строка
description: Меню скрипта s-ui, его команды и собственные параметры программы
---

# Управление s-ui из командной строки

## Меню

Запустите `s-ui` без параметров, чтобы открыть меню.

| Номер | Действие |
| --- | --- |
| 1 – 4 | Установить, обновить, установить выбранную версию, удалить |
| 5 – 7 | Сбросить или задать логин администратора, показать имя пользователя |
| 8 – 10 | Сбросить, задать или показать настройки панели |
| 11 – 13 | Запустить, остановить, перезапустить |
| 14, 15 | Состояние, логи |
| 16, 17 | Включить или отключить автозапуск |
| 18 | BBR |
| 19 | SSL-сертификаты: получить, отозвать, обновить, самоподписанный |
| 20 | SSL-сертификат через Cloudflare |

## Прямые команды

```bash
s-ui start        # start
s-ui stop         # stop
s-ui restart      # restart
s-ui status       # state
s-ui log          # logs
s-ui enable       # start with the system
s-ui disable      # do not start with the system
s-ui update       # upgrade
```

## Собственные параметры программы

Скрипт не передаёт дальше `admin` и `setting`. Запускайте саму программу `sui`. После изменения перезапустите службу.

```bash
cd /usr/local/s-ui
./sui -v                                          # panel and sing-box versions
./sui uri                                         # the panel's address
./sui admin -show                                 # show the username
./sui admin -username me -password 'secret'       # set the login
./sui setting -show                               # show the settings
./sui setting -port 20950 -path /abc123/          # panel port and path
./sui setting -subPort 20960 -subPath /xyz789/    # subscription port and path
./sui setting -certFile /root/cert/example.com/fullchain.pem \
              -keyFile /root/cert/example.com/privkey.pem
./sui setting -clearCert                          # remove the certificate, back to http
systemctl restart s-ui
```

`./sui admin -reset` возвращает имя пользователя `admin` и запрашивает новый пароль. С `-yes` он не спрашивает, и логином становится `admin` / `admin`.

!!! danger "Опасно"
    `./sui setting -reset` удаляет **все** настройки, включая пути к сертификатам и базовую конфигурацию ядра. Правила маршрутизации, DNS-серверы и правила DNS тоже возвращаются к значениям по умолчанию. Сначала сделайте [резервную копию](backup.md).

Резервная копия из командной строки:

```bash
./sui backup -output /root/s-ui-$(date +%F).db -exclude changes,stats
```

В Docker:

```bash
docker exec -it s-ui ./sui admin -show
```

## Переменные окружения

| Переменная | По умолчанию | Назначение |
| --- | --- | --- |
| `SUI_LOG_LEVEL` | `info` | `debug`, `info`, `warn` или `error` |
| `SUI_DEBUG` | `false` | Режим отладки |
| `SUI_DB_FOLDER` | `db` | Папка базы данных |
| `SUI_UID`, `SUI_GID` | пусто (root) | Только Docker: запускать панель от этого пользователя. Для входящих TUN и порта панели ниже 1024 нужен root |
