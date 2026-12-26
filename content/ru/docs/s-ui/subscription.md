---
title: Подписка
description: Ссылки подписки, вывод JSON и Clash и шаблоны в s-ui
---

# Подписка

Служба подписки включена с самого начала. У неё свои порт, путь и сертификат, поэтому пользователям никогда не нужен адрес панели.

## Ссылка

```text
https://DOMAIN:2096/sub/CLIENT_NAME
```

Конец ссылки — это **имя** клиента. Отключённый клиент или неверное имя получают `400`.

## Форматы

Один адрес отдаёт несколько форматов:

| Адрес | Вывод |
| --- | --- |
| `…/sub/NAME` | Выбирается по запрашивающему приложению. Обычные ссылки, если приложение неизвестно |
| `…/sub/NAME?format=json` | Полная конфигурация sing-box |
| `…/sub/NAME?format=clash` | Конфигурация Clash / Mihomo |
| `…/sub/NAME?format=happ` | Для приложения Happ |

Без `format` панель распознаёт официальные приложения sing-box, приложения Clash и Mihomo и Happ. Все остальные приложения, включая Hiddify, получают ссылки. Если приложение получает не тот вывод, добавьте `format` к ссылке.

## Настройки

**Настройки → Подписка**

| Настройка | По умолчанию | Значение |
| --- | --- | --- |
| Порт / Путь по умолчанию | `2096`, `/sub/` | Замените путь на трудно угадываемый |
| Домен | пусто | Если задан, другие имена и голый IP отклоняются |
| Сертификат и ключ | пусто | Для `https` нужны оба |
| URI подписки | пусто | Публичный адрес, когда служба стоит за nginx или CDN |
| Время автоматического обновления | `12` | Часы между обновлениями в приложении |
| Включить кодирование | вкл. | Base64 для формата ссылок. Оставьте включённым |
| Включить информацию о клиенте | выкл. | Добавляет к именам остаток объёма и дней |
| Примечание клиента в именах узлов | вкл. | Ставит имя клиента перед именем каждого конфига |
| Дополнительные HTTP-заголовки | пусто | Дополнительные заголовки, по одному `Name: value` в строке |

## Шаблон JSON

Вкладка **JSON подписка** определяет содержимое вывода sing-box помимо серверов. По возможности пользуйтесь формой.

!!! warning "Шаблон — не полная конфигурация sing-box"
    Пишите `rules`, `rule_set` и `final` на **верхнем уровне**, а не внутри `route`. Неизвестные ключи панель молча игнорирует.

Этот шаблон отправляет иранские сайты и частные адреса напрямую и блокирует рекламу:

```json title="Шаблон"
{
  "rules": [
    { "action": "sniff" },
    { "protocol": "dns", "action": "hijack-dns" },
    { "ip_is_private": true, "action": "route", "outbound": "direct" },
    { "rule_set": "category-ads", "action": "reject" },
    { "rule_set": ["geosite-ir", "geoip-ir"], "action": "route", "outbound": "direct" }
  ],
  "rule_set": [
    {
      "type": "remote",
      "tag": "geosite-ir",
      "format": "binary",
      "url": "https://raw.githubusercontent.com/Chocolate4U/Iran-sing-box-rules/rule-set/geosite-ir.srs"
    },
    {
      "type": "remote",
      "tag": "geoip-ir",
      "format": "binary",
      "url": "https://raw.githubusercontent.com/Chocolate4U/Iran-sing-box-rules/rule-set/geoip-ir.srs"
    },
    {
      "type": "remote",
      "tag": "category-ads",
      "format": "binary",
      "url": "https://raw.githubusercontent.com/Chocolate4U/Iran-sing-box-rules/rule-set/geosite-category-ads-all.srs"
    }
  ],
  "final": "proxy"
}
```

- Панель создаёт исходящие `proxy` (ручной выбор), `auto` (самое быстрое) и `direct`. Эти имена можно использовать в правилах.
- Если вы пишете `rules`, правила по умолчанию **не** добавляются. Не забудьте `sniff`.
- `inbounds` в шаблоне полностью заменяет входящие по умолчанию.

Проверяйте результат той же версией sing-box, что у ваших пользователей:

```bash
curl -o config.json "https://DOMAIN:2096/sub/NAME?format=json"
sing-box check -c config.json
```

## Шаблон Clash

Вкладка **Clash подписка** принимает обычную конфигурацию Clash. Панель добавляет в неё серверы вместе с группами `Proxy` и `Auto`.

```yaml title="Шаблон"
mixed-port: 7890
mode: rule
log-level: info

dns:
  enable: true
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  nameserver:
    - https://1.1.1.1/dns-query

proxy-groups:
  - name: Germany
    type: url-test
    filter: "(?i)de|germany"
    url: http://www.gstatic.com/generate_204
    interval: 300

rules:
  - GEOIP,Private,DIRECT
  - GEOSITE,category-ads-all,REJECT
  - GEOSITE,category-ir,DIRECT
  - GEOIP,IR,DIRECT
  - MATCH,Proxy
```

- `filter` помещает в группу серверы с подходящими именами.
- **Отключить группы по умолчанию** убирает `Proxy` и `Auto`. Тогда все группы, названные в правилах, должны быть в вашем шаблоне.
- С **Поддержка 'all'** слово `all` в `proxies` группы означает все серверы.
- **Включить UDP по умолчанию** добавляет серверам `udp: true`. Без этого Mihomo держит UDP выключенным.

## Если не работает

| Проблема | Причина |
| --- | --- |
| `400` | Неверное имя или клиент отключён |
| Список пуст | Клиенту не выбрано ни одного входящего |
| В Clash нет Snell, Naive или ShadowTLS | Вывод Clash их пропускает. Используйте JSON |
| `rule-set not found` в приложении | `rule_set` записан внутри `route` |
| Ничего не открывается | Порт подписки закрыт в файрволе |
