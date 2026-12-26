---
title: Заметки о безопасности
description: Как не дать обнаружить и заблокировать сервер
---

# Заметки о безопасности

Прокси-серверу угрожают две вещи: кто-то получает доступ к панели или система фильтрации распознаёт сервер и блокирует его IP. Страницы этого раздела разбирают обе.

<div class="cards" markdown="span">
<a href="https/"><span>:material-shield-lock:</span><strong>Подключение к панели</strong><span>Сертификат, nginx и SSH-туннель</span></a>
<a href="firewall/"><span>:material-wall:</span><strong>Файрвол</strong><span>Открыть только нужное и отсечь зондирование</span></a>
<a href="fallback/"><span>:material-swap-horizontal:</span><strong>Fallback</strong><span>Несколько сервисов и настоящий сайт на порту 443</span></a>
<a href="chains/"><span>:material-link-variant:</span><strong>Цепочки прокси</strong><span>CDN, ретранслятор и несколько ядер</span></a>
<a href="reverse/"><span>:material-source-branch:</span><strong>Обратный туннель</strong><span>Зарубежный сервер подключается к местному</span></a>
<a href="routing/"><span>:material-routes:</span><strong>Безопасная маршрутизация</strong><span>Что сервер не должен отправлять наружу</span></a>
</div>

## Чек-лист

- [ ] Панель открывается только по HTTPS или через SSH-туннель
- [ ] Порт и путь панели не стандартные, пароль длинный и уникальный
- [ ] SSH принимает только ключи
- [ ] Файрвол пропускает только используемые порты
- [ ] Ни одно входящее не работает без TLS, REALITY или шифрования
- [ ] Частные адреса и BitTorrent заблокированы в правилах маршрутизации
- [ ] Путь и ID подписки трудно угадать
- [ ] Есть свежая резервная копия вне сервера
- [ ] Панель и ядро обновлены
