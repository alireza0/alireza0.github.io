---
title: Установка
description: Установка, обновление и удаление x-ui
---

# Установка x-ui

Нужны сервер с Linux и права root. Поддерживаемые архитектуры: amd64, arm64, armv7, armv6, armv5, 386 и s390x. Сначала [подготовьте сервер](../general/server.md).

## Быстрая установка

```bash
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/x-ui/main/install.sh)
```

При новой установке скрипт спрашивает только, хотите ли вы сами выбрать порт. Имя пользователя, пароль и путь получают случайные значения, как и порт, если вы его не выбрали. Чтобы посмотреть их снова:

```bash
x-ui settings
```

!!! warning "Перед первым входом"
    Без сертификата любой на пути может читать трафик панели. [Настройте HTTPS или SSH-туннель](../security/https.md), прежде чем вводить пароль.

## Установка без вопросов

Удобно для автоматизации. Любая не заданная переменная получит случайное значение.

```bash
XUI_NONINTERACTIVE=1 XUI_USERNAME=me XUI_PASSWORD='a-long-password' \
XUI_PANEL_PORT=20530 XUI_WEB_BASE_PATH=abc123 \
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/x-ui/main/install.sh)
```

Эти значения применяются только пока в панели остаётся стандартный логин `admin`. Существующую настройку они не меняют.

## Docker

```bash
curl -fsSL https://get.docker.com | sh
mkdir x-ui && cd x-ui
```

```yaml title="docker-compose.yml"
services:
  x-ui:
    image: alireza7/x-ui
    container_name: x-ui
    network_mode: host
    cap_add:
      - NET_ADMIN
    environment:
      XRAY_VMESS_AEAD_FORCED: "false"
    volumes:
      - ./db/:/etc/x-ui/
      - ./cert/:/root/cert/
    restart: unless-stopped
```

```bash
docker compose up -d
```

Тот же образ публикуется и как `ghcr.io/alireza0/x-ui`.

- Панель открывается на порту `54321` с логином `admin` / `admin`. **Сразу смените и логин, и путь.**
- `network_mode: host` позволяет каждому новому входящему работать без проброса порта.
- `NET_ADMIN` нужен для лимита IP.

## Windows

Скачайте `x-ui-windows-amd64.zip` со [страницы релизов](https://github.com/alireza0/x-ui/releases), распакуйте и запустите `xui-release.exe`. Панель открывается по адресу `http://localhost:54321` с логином `admin` / `admin`. Скрипт управления и лимит IP работают только в Linux.

## Обновление

Сначала сделайте [резервную копию](backup.md).

=== "Скрипт"

    ```bash
    x-ui update
    ```

=== "Docker"

    ```bash
    docker compose pull && docker compose up -d
    ```

При обновлении настройки и пользователи сохраняются.

!!! warning "Обновление до 1.16"
    - Требуется Xray-core **26.11.9** или новее. В пакете уже есть подходящая версия. Не переключайтесь на более старую на странице «Обзор».
    - `allowInsecure` больше нет. Для исходящих с самоподписанным сертификатом используйте **Закреплённый Peer Cert** или **Проверка Peer Cert по имени**.
    - Панель не сохраняет конфигурацию, которую отвергает Xray. Если сохранить не удаётся, прочитайте сообщение: в нём названо неверное поле.

## Установка конкретной версии

```bash
VERSION=1.8.0 && bash <(curl -Ls "https://raw.githubusercontent.com/alireza0/x-ui/$VERSION/install.sh") $VERSION
```

Некоторые названия версий начинаются с `v`, например `v1.15.0`. Пишите название точно так, как на [странице релизов](https://github.com/alireza0/x-ui/releases).

Новая база данных может не работать со старой версией. Восстановите резервную копию, сделанную на этой версии.

## Файлы

| Путь | Содержимое |
| --- | --- |
| `/etc/x-ui/x-ui.db` | База данных: настройки, входящие, клиенты |
| `/usr/local/x-ui/` | Программа и Xray |
| `/usr/bin/x-ui` | Скрипт управления |
| `/root/cert/` | Сертификаты, созданные скриптом |

## Удаление

```bash
x-ui uninstall
```

!!! danger "Опасно"
    Удаляется и `/etc/x-ui`, включая базу данных. Сначала скопируйте резервную копию с сервера.
