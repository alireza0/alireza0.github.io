---
title: Установка
description: Установка, обновление и удаление s-ui
---

# Установка s-ui

Нужны сервер и права root. Сначала [подготовьте сервер](../general/server.md).

| Система | Архитектуры |
| --- | --- |
| Linux | amd64, arm64, armv7, armv6, armv5, 386, s390x |
| Windows | amd64, arm64 |

## Linux

```bash
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/main/install.sh)
```

Чтобы выбрать другой язык установщика, задайте `SUI_LANG` равным `en`, `fa`, `ru`, `vi`, `zhcn` или `zhtw`:

```bash
SUI_LANG=fa bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/main/install.sh)
```

Скрипт спрашивает, хотите ли вы изменить настройки. Если на новом сервере ответить «нет», он создаст случайные имя пользователя и пароль. Если ответить «да», но не менять логин администратора, на новом сервере останется `admin` / `admin`: смените его сразу. Пароль хранится в виде хеша, поэтому запишите его. Чтобы снова посмотреть имя пользователя и адрес:

```bash
/usr/local/s-ui/sui admin -show
/usr/local/s-ui/sui uri
```

Значения по умолчанию, если вы их не меняли:

| | Порт | Путь |
| --- | --- | --- |
| Панель | `2095` | `/app/` |
| Подписка | `2096` | `/sub/` |

!!! warning "Перед первым входом"
    Без сертификата любой на пути может читать трафик панели. [Настройте HTTPS или SSH-туннель](../security/https.md), прежде чем вводить пароль.

## Alpine

В Alpine нет `bash` и `curl`, поэтому сначала установите их. Скрипт настраивает службу OpenRC.

```bash
apk add bash curl
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/main/install.sh)
rc-service s-ui status
```

## Docker

```yaml title="docker-compose.yml"
services:
  s-ui:
    image: alireza7/s-ui
    container_name: s-ui
    hostname: s-ui
    network_mode: host
    volumes:
      - ./db:/app/db
      - ./cert:/app/cert
    restart: unless-stopped
```

```bash
mkdir s-ui && cd s-ui     # put docker-compose.yml here
docker compose up -d
```

- С `network_mode: host` каждое новое входящее работает сразу. Если вместо этого используете `ports`, добавьте `2095`, `2096` и порт **каждого** входящего, а для Hysteria2 и TUIC — `/udp`.
- Первый вход: `admin` / `admin`. **Сразу смените его.**
- Внутри контейнера сертификаты лежат в `/app/cert`. Этот путь и указывайте в панели.

## Windows

1. Скачайте файл для Windows со [страницы релизов](https://github.com/alireza0/s-ui/releases/latest) и распакуйте его.
2. Запустите `install-windows.bat` **от имени администратора** и следуйте шагам.
3. Откройте `http://localhost:2095/app/`.

## Обновление

Сначала сделайте [резервную копию](backup.md).

=== "В панели"

    Когда выходит новая версия, панель сообщает об этом. Нажмите **Обновить**. Это работает для установок с systemd, но не в Docker.

=== "Скрипт"

    ```bash
    s-ui update
    ```

=== "Docker"

    ```bash
    docker compose pull && docker compose up -d
    ```

!!! warning "Обновление до 1.7.0"
    - Правила маршрутизации, DNS-серверы и правила DNS переезжают в новое место базы данных. Если вернуться на старую версию, она **их не увидит**. Сохраните резервную копию.
    - В версиях до 1.6.12 есть проблемы безопасности, исправленные позже. Не оставайтесь на них.
    - Скрипты, записывавшие правила или DNS через объект `config`, нужно изменить. См. [API](api.md#правила-и-dns).

## Установка конкретной версии

```bash
VERSION=v1.7.0 && bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/$VERSION/install.sh) $VERSION
```

## Файлы

| Путь | Содержимое |
| --- | --- |
| `/usr/local/s-ui/db/s-ui.db` | База данных |
| `/usr/local/s-ui/sui` | Программа. sing-box встроен в неё |
| `/usr/bin/s-ui` | Скрипт управления |
| `/root/cert/`, `/root/cert-CF/` | Сертификаты, созданные скриптом |
| `/etc/sing-box/self.crt`, `self.key` | Самоподписанный сертификат, созданный скриптом |

## Удаление

```bash
s-ui uninstall
```

!!! danger "Опасно"
    Удаляется и база данных. Сначала скопируйте резервную копию с сервера.
