---
title: Backup and troubleshooting
description: Back up, move and repair x-ui
---

# Backup and troubleshooting

## Backup

Everything is in one file, `/etc/x-ui/x-ui.db`. Ways to copy it:

- In the panel: **Overview → Backup & Restore → Get Backup**
- Every day with the [Telegram bot](telegram.md)
- With the [API](api.md#nightly-backup)
- By hand:

```bash
systemctl stop x-ui
cp /etc/x-ui/x-ui.db /root/x-ui-$(date +%F).db
systemctl start x-ui
```

The file contains all users' keys. Certificates are not in it, so copy `/root/cert` as well.

## Move to a new server

1. Get a backup from the old server.
2. Install the **same version or a newer one** on the new server.
3. Copy the certificates to the same paths.
4. **Overview → Backup & Restore → Restore**.
5. The old address, port and login are active again. Sign in with them.
6. Change the domain's DNS record to the new IP. Users who connect by domain do not have to do anything.

## The panel does not open

```bash
x-ui status
x-ui settings
x-ui log
ss -tlnp | grep x-ui
```

The last command shows the port that is really in use.

### A wrong certificate locked you out

Remove the certificate's paths, then restart:

```bash
/usr/local/x-ui/x-ui cert -webCert "" -webCertKey ""
systemctl restart x-ui
```

Then open the panel with `http`, preferably through an [SSH tunnel](../security/https.md#ssh-tunnel).

## Xray does not start

The reason is on the Overview page and in `x-ui log`. Common causes:

| Message | Fix |
| --- | --- |
| `address already in use` | Another program has this port. Find it with `ss -tlnp` |
| Certificate file not found | The path is wrong or the certificate was not renewed |
| A `geosite` or `geoip` list not found | Update the geo files (menu item **22**), or correct the list's name |
| An error about `reverse`, `portals` or `bridges` | The old reverse method was removed. Use [VLESS reverse](../security/reverse.md) |
| An error about `allowInsecure` | Remove it and pin the certificate instead |

## IP limit does not work

- `nft list table inet xui` must show the panel's table.
- In Docker, check `NET_ADMIN`.
- See [the notes on the IP limit](inbounds.md#ip-limit).

## Report a bug

Write the panel and Xray versions, the operating system and the relevant part of the log in [GitHub issues](https://github.com/alireza0/x-ui/issues). Remove IPs, domains, UUIDs and keys first.
