---
title: Settings
description: x-ui panel settings
---

# Panel settings

Press **Save** and then **Restart Panel** after a change. Until the restart, the old values stay active.

## General

| Setting | Default | Advice |
| --- | --- | --- |
| Listen IP | empty (all) | `127.0.0.1` if you open the panel through an SSH tunnel or nginx |
| Listen Domain | empty | With a domain set, the panel does not answer to the bare IP |
| Listen Port | `54321` | A random port. Not `54321` |
| URI Path | `/` | A long random path that begins and ends with `/` |
| Public / Private Key Path | empty | The certificate files. Both are needed for HTTPS |
| Session Duration | `0` | In minutes. `0` means until the browser closes |
| Pagination Size | `0` | Rows per page. `0` turns paging off |
| Remark Model | `-ieo` | Which parts appear in a config's name: inbound, email, other |
| Expiration / Traffic notification | `0` | Marks clients that are close to the limit |
| Time Zone | `Asia/Tehran` | Affects the resets, the reports and the expiry dates |
| Periodic Traffic Reset | empty | Resets every client on a schedule: `@monthly` or a cron expression |
| Block IPs after Client Removal | off | Cuts connected users off at once when they are removed or run out |
| Outbound Test URL | Google 204 | The page used for testing outbounds |

!!! warning "Before you restart"
    Write down the new address, and open the new port in the firewall. If you make a mistake, fix it from the [command line](manage.md#the-programs-own-options).

## Authentication

Change the username and password here. You need the current ones. Use a long password that you do not use anywhere else.

## Other tabs

- [Telegram bot](telegram.md)
- [Subscription and Subscription Json](subscription.md)
