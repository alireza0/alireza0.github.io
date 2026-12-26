---
title: Telegram bot
description: Set up the x-ui Telegram bot for reports, backups and user queries
---

# Telegram bot

The bot sends reports and backups to you, and lets users see their own usage.

## Setup

1. Create a bot with [@BotFather](https://t.me/BotFather) and copy the token.
2. Get your numeric ID from [@userinfobot](https://t.me/userinfobot).
3. In **Panel Settings → Telegram Bot**, enter the token and the ID, then turn the bot on.
4. Save and restart the panel.
5. Send `/start` to the bot.

Separate several admin IDs with commas. To post in a topic of a supergroup, add the topic's number: `-1001234567890:42`.

If the server cannot reach Telegram, fill in **Bot Proxy**, for example `socks5://127.0.0.1:1080`.

## Settings

| Setting | Meaning |
| --- | --- |
| Notify Only | The bot sends reports but answers nobody |
| Notification Time | Report schedule: `@daily`, `@every 8h` or a cron expression |
| Database Backup | Attaches the database and Xray's `config.json` to each report |
| Login Notification | Reports each login attempt, with its IP and time |
| CPU Load Notification | Warns when the load passes this percentage |
| Expiration / Traffic notification | Warns when a client is close to the limit. In **General** |
| Telegram Bot Language | The language of the bot's messages |

!!! tip
    If you do not use the commands, turn on **Notify Only**. A reply to a stranger reveals that the server runs a panel.

!!! warning
    The backup file contains every user's keys and the panel's settings. Send it only to a private chat.

## Commands

| Command | Who | Result |
| --- | --- | --- |
| `/start`, `/help` | Everyone | Menu |
| `/status` | Everyone | Whether the bot works |
| `/id` | Everyone | The sender's Telegram ID |
| `/usage EMAIL` | Admin | A client's usage |
| `/inbound REMARK` | Admin | An inbound with its clients |
| `/usage UUID` or `/usage PASSWORD` | User | Their own usage |

The admin's menu also has buttons for system usage, a backup, the inbounds, clients that are running out, and online clients.

If you put a user's Telegram ID or username in the client's **Telegram ID** field, the **Get Usage** button shows the usage without typing the key. The user's Telegram account needs a username for this.
