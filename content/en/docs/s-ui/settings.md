---
title: Settings
description: s-ui panel settings
---

# Settings

A new address, port, path or certificate takes effect after a restart: save, then press **Restart App**. Write down the new address and open the port in the firewall first.

## Interface

| Setting | Default | Advice |
| --- | --- | --- |
| Address | empty (all) | `127.0.0.1` if you open the panel through an SSH tunnel or nginx |
| Port | `2095` | A random port |
| Base URI | `/app/` | A long random path |
| Domain | empty | If set, requests with another name or the bare IP are refused |
| SSL Key / Certificate Path | empty | Both are needed for HTTPS |
| Panel URI | empty | The public address, when the panel is behind nginx |
| Trusted Proxies | this server only | Proxies whose `X-Forwarded-For` header is believed. Add nginx's address if it runs on another machine |
| Session Maximum Age | `0` | In minutes. `0` means until the browser closes |
| Traffic Maximum Age | `30` | Days to keep the chart data |
| Traffic Sample Interval | `60` | In seconds. A larger number makes a smaller database |
| Reset All Traffic | empty | Cron expression. `0 0 1 * *` is the first day of each month |
| Changes Log | on | Records what admins change |
| Changes Maximum Age | `0` | Days to keep the log. `0` keeps everything |
| Timezone Location | `Asia/Tehran` | Affects the scheduled resets. Ignored on Windows |

!!! danger "Traffic Maximum Age"
    `0` does not mean unlimited. It stops recording **and deletes all existing chart data**.

The subscription tabs are explained in [Subscription](subscription.md).

## Admins

On the **Admins** page you change the login, read the change log and create [API](api.md) tokens. After 10 wrong passwords, sign-in is locked for 10 minutes.

## Basics

The core's general options: log level, NTP and the Clash API. The default outbound and the default DNS resolver are on the [Rules](routing.md) page. Do not open the Clash API to the internet. If you need it, listen on `127.0.0.1` and set a secret.

## Maintenance

**Stop Core** on the Settings page starts maintenance mode: it stops the core and keeps it stopped, for example while you move to another server. Without it, the panel starts a stopped core again after a few seconds. Users cannot connect until you press **Start Core**.
