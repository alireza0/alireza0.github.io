---
title: Командная строка
description: Меню скрипта x-ui, его команды и собственные параметры программы
---

# Управление x-ui из командной строки

## Меню

Запустите `x-ui` без параметров, чтобы открыть меню.

| Номер | Действие |
| --- | --- |
| 1 – 4 | Установить, обновить, установить старую версию, удалить |
| 5 | Сбросить имя пользователя и пароль |
| 6 | Сбросить путь панели |
| 7 | Сбросить настройки панели |
| 8 | Задать порт |
| 9 | Показать текущие настройки и адрес |
| 10 – 12 | Запустить, остановить, перезапустить панель |
| 13 | Перезапустить только Xray |
| 14, 15 | Состояние, логи |
| 16, 17 | Включить или отключить автозапуск |
| 18 | SSL-сертификаты: получить, отозвать, обновить, показать, задать для панели |
| 19 | SSL-сертификат через Cloudflare |
| 20 | Файрвол (ufw) |
| 21 | BBR |
| 22 | Обновить geo-файлы |
| 23 | Тест скорости |

## Прямые команды

```bash
x-ui start          # start
x-ui stop           # stop
x-ui restart        # restart the panel and Xray
x-ui restart-xray   # restart Xray only
x-ui status         # state
x-ui settings       # login information and address
x-ui log            # logs
x-ui enable         # start with the system
x-ui disable        # do not start with the system
x-ui update         # upgrade
x-ui install        # install
x-ui uninstall      # remove
```

## Собственные параметры программы

Они работают и тогда, когда панель не открывается. После изменения перезапустите панель.

```bash
cd /usr/local/x-ui
./x-ui setting -show                              # show the settings
./x-ui setting -port 20530                        # port
./x-ui setting -webBasePath /abc123/              # path
./x-ui setting -username me -password 'secret'    # login
./x-ui setting -reset                             # back to the defaults
./x-ui uri                                        # the panel's address
./x-ui cert -webCert /root/cert/example.com/fullchain.pem \
            -webCertKey /root/cert/example.com/privkey.pem
systemctl restart x-ui
```

Параметры Telegram-бота: `-enabletgbot`, `-tgbottoken`, `-tgbotchatid`, `-tgbotRuntime` и `-tgbotproxy`.

В Docker запускайте те же параметры внутри контейнера:

```bash
docker exec -it x-ui ./x-ui setting -show
```

## Переменные окружения

| Переменная | По умолчанию | Назначение |
| --- | --- | --- |
| `XUI_LOG_LEVEL` | `info` | `debug`, `info`, `warn` или `error` |
| `XUI_DEBUG` | `false` | Режим отладки |
| `XUI_BIN_FOLDER` | `bin` | Папка Xray и geo-файлов |
| `XUI_DB_FOLDER` | `/etc/x-ui` | Папка базы данных |
