---
title: Подготовка сервера
description: Что сделать на новом сервере перед установкой панели
---

# Подготовка сервера

Эти шаги рассчитаны на новый сервер с Debian или Ubuntu. Выполняйте их под `root`.

## 1. Обновите систему

```bash
apt update && apt upgrade -y
apt install -y curl ca-certificates
```

Если обновилось ядро, перезагрузите сервер.

## 2. Настройте часы

VMess отклоняет соединения, когда часы расходятся более чем примерно на 90 секунд, а TLS тоже требует правильной даты.

```bash
timedatectl set-ntp true
timedatectl
```

В выводе должно быть `System clock synchronized: yes`.

## 3. Защитите SSH

Скопируйте на сервер свой ключ со своего компьютера:

```bash
ssh-copy-id root@SERVER_IP
```

Убедитесь, что вход по ключу работает. Затем создайте этот файл, чтобы отключить вход по паролю:

```bash title="/etc/ssh/sshd_config.d/00-keys-only.conf"
PasswordAuthentication no
PermitRootLogin prohibit-password
```

```bash
sshd -t && systemctl reload ssh
```

!!! warning "Внимание"
    Не закрывайте текущее окно SSH, пока во втором окне не выполнен успешный вход.

## 4. Включите BBR

BBR обычно повышает скорость на длинных или «теряющих» маршрутах. В обоих скриптах управления есть пункт меню для него: **21** в `x-ui`, **18** в `s-ui`. Вручную:

```bash
cat > /etc/sysctl.d/99-bbr.conf <<'EOF'
net.core.default_qdisc = fq
net.ipv4.tcp_congestion_control = bbr
EOF
sysctl --system
sysctl net.ipv4.tcp_congestion_control
```

Последняя команда должна вывести `bbr`.

## 5. Направьте домен на сервер

Создайте запись `A` (и `AAAA`, если у сервера есть IPv6) с адресом сервера. Домен нужен для доверенного сертификата и для CDN. REALITY он не нужен.

Для первого сертификата отключите прокси CDN (серое облако в Cloudflare) или используйте метод DNS, который есть в меню обеих панелей.

## 6. Получите сертификат

Это делают скрипты панелей:

| | Пункт меню | Файлы |
| --- | --- | --- |
| x-ui | **18** управление SSL | `/root/cert/<domain>/fullchain.pem` и `privkey.pem` |
| x-ui, DNS Cloudflare | **19** SSL через Cloudflare | `/root/cert/` |
| s-ui | **19** управление SSL | `/root/cert/<domain>/fullchain.pem` и `privkey.pem` |
| s-ui, DNS Cloudflare | **20** SSL через Cloudflare | `/root/cert-CF/<domain>/` |

Обычному методу нужен открытый и свободный порт `80`. Методу Cloudflare — нет, поэтому он работает и за CDN.

!!! warning "Внимание"
    Пункт **19** в x-ui очищает `/root/cert` перед записью новых файлов. Если у вас там лежат другие сертификаты, сначала скопируйте их в другое место.

## 7. Откройте порты

Откройте только SSH, панель, порт подписки и ваши входящие. См. [Файрвол](../security/firewall.md). Если у провайдера есть свой файрвол в панели управления, откройте порты и там.
