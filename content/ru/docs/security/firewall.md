---
title: Файрвол
description: Открывайте только нужные порты и не подпускайте зондирование
---

# Файрвол

## Зачем это нужно

Чтобы распознать прокси-серверы, боты подключаются к ним, имитируют прокси-протоколы и изучают ответы. Это называется активным зондированием. Многие зонды, замеченные в Иране, идут с адресов Telecommunication Infrastructure Company (AS49666), но есть и другие источники. Поэтому блокировка адресов помогает, но не заменяет [REALITY](../general/protocols.md#reality) или [fallback](fallback.md), которые отвечают зонду как настоящий сайт.

!!! danger "Не заблокируйте себя"
    Разрешите SSH до включения файрвола. Держите открытым второе окно SSH и знайте, как попасть в консоль провайдера.

## Основы с ufw

Откройте SSH, панель, подписку и входящие — и больше ничего. Замените номера на свои.

```bash
apt install -y ufw
ufw allow 22/tcp comment 'SSH'
ufw allow 20530/tcp comment 'panel'
ufw allow 2096/tcp comment 'subscription'
ufw allow 443/tcp comment 'VLESS'
ufw allow 8443/udp comment 'Hysteria2'
ufw default deny incoming
ufw enable
ufw status numbered
```

В x-ui то же делает пункт меню **20**. Hysteria2, TUIC и WireGuard требуют **udp**.

!!! note "Docker"
    Порты, опубликованные через `ports:` в Docker, обходят ufw. Используйте `network_mode: host` или ограничьте порт в файрволе провайдера.

## Ситуации, требующие внимания

### Между локальным и зарубежным сервером

Когда пользователи подключаются к местному серверу, а он пересылает на зарубежный, до сервисных портов зарубежного должен доставать только местный. Здесь `a.b.c.d` — местный сервер:

```bash
ufw delete allow 443/tcp
ufw allow from a.b.c.d to any port 443 proto tcp
```

То же через `iptables`, если вы не используете ufw:

```bash
iptables -A INPUT ! -s a.b.c.d -p tcp --dport 443 -j DROP
apt install -y iptables-persistent
netfilter-persistent save
```

Если у сервера есть IPv6, закройте порт и там через `ip6tables`. ufw делает и то и другое.

### С обратным туннелем

В [обратном туннеле](reverse.md) соединение устанавливает зарубежный сервер. Открытые входящие ему вовсе не нужны, только SSH.

### За CDN

Разрешите порт `443` только с адресов CDN. Тогда никто не найдёт сервер сканированием IP. Cloudflare публикует свой список на [cloudflare.com/ips](https://www.cloudflare.com/ips/):

```bash
for ip in $(curl -fsS https://www.cloudflare.com/ips-v4) $(curl -fsS https://www.cloudflare.com/ips-v6); do
  ufw allow from "$ip" to any port 443 proto tcp
done
```

Затем удалите общее правило для `443`. Повторяйте, когда список меняется.

### Все пользователи у одного провайдера

Если все ваши пользователи сидят у одного интернет-провайдера, можно разрешить только его диапазоны адресов.

### По странам

Можно разрешить входящие только из страны ваших пользователей, а панель — только извне неё. Тогда вы открываете панель через VPN, а местные зонды её не видят.

В списке страны тысячи диапазонов. Не добавляйте их по одному. Используйте один из вариантов:

- **Файрвол провайдера:** у многих облачных провайдеров есть правило по странам. Оно не тратит ресурсы вашего сервера.
- **nftables с набором (set):** набор из тысяч диапазонов работает быстро.

```bash
#!/bin/bash
# Allow port 443 only from Iran. Other ports are not touched.
set -euo pipefail
list=$(curl -fsS https://www.ipdeny.com/ipblocks/data/aggregated/ir-aggregated.zone | paste -sd, -)
[ -n "$list" ]

nft -f - <<EOF
table inet country
delete table inet country
table inet country {
  set ir4 {
    type ipv4_addr
    flags interval
    elements = { $list }
  }
  chain input {
    type filter hook input priority -10; policy accept;
    ct state established,related accept
    tcp dport 443 ip saddr != @ir4 drop
    tcp dport 443 meta nfproto ipv6 drop
  }
}
EOF
```

Чтобы удалить: `nft delete table inet country`. После перезагрузки таблица исчезает, поэтому запускайте скрипт при загрузке, если хотите её сохранить. Списки стран не бывают точными, и часть пользователей может остаться за бортом.

## Блокировка адресов зондирования

Актуальные диапазоны AS49666 здесь:

1. [отчёт bgp.he.net](https://bgp.he.net/AS49666#_prefixes)
2. [запрос RIPE NCC](https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS49666)

!!! warning "Внимание"
    Трафик между местным и зарубежным сервером может идти с адресов из этих диапазонов. После блокировки проверьте связь между своими серверами.

## Проверка снаружи

С другого компьютера:

```bash
nmap -Pn -p 1-65535 SERVER_IP
```

В списке должны быть только открытые вами порты. Сканирование портов может нарушать правила сети, поэтому сканируйте только свой сервер.
