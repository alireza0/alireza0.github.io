---
title: Backup and troubleshooting
description: Back up, move and repair s-ui
---

# Backup and troubleshooting

## Backup

In the panel: **Home → Backup & Restore → Download Backup**. Leaving out the graphs and changes makes the file much smaller and loses no settings.

From the command line, also while the panel is running:

```bash
/usr/local/s-ui/sui backup -output /root/s-ui-$(date +%F).db -exclude changes,stats
```

To do this every night, add it with `crontab -e`. In cron, `%` must be written as `\%`:

```bash
0 4 * * * /usr/local/s-ui/sui backup -output /root/s-ui-$(date +\%F).db -exclude changes,stats
```

The file contains all users' keys. Certificates are not in it, so copy `/root/cert` and `/root/cert-CF` as well.

## Restore, or move to a new server

1. Install the **same version or a newer one** on the new server.
2. Copy the certificates to the same paths.
3. **Home → Backup & Restore → Restore Backup**.
4. The panel restarts with the backup's address and login. Sign in with those.
5. Change the domain's DNS record to the new IP.

If a certificate from the backup cannot be loaded on the new server, the panel turns HTTPS off for that service and tells you. Set the new paths in **Settings**.

Restore only your own backups. After a restore, set the `config_path` of a DERP service again.

## The panel does not open

```bash
s-ui status
/usr/local/s-ui/sui uri
/usr/local/s-ui/sui setting -show
s-ui log
ss -tlnp | grep sui
```

If **Domain** is set in the settings, the panel does not answer to the IP or another name.

### A wrong certificate locked you out

```bash
/usr/local/s-ui/sui setting -clearCert
systemctl restart s-ui
```

Then open the panel with `http`, preferably through an [SSH tunnel](../security/https.md#ssh-tunnel).

## The core does not start

Read the last lines on **Home → Logs**. Common causes:

| Message | Fix |
| --- | --- |
| `address already in use` | Another program has this port. Find it with `ss -tlnp` or `ss -ulnp` |
| Certificate file not found | Correct the path on **TLS Settings**. In Docker it begins with `/app/cert` |
| `rule-set not found` | A rule uses a rule-set that was deleted |
| A rule-set cannot be downloaded | The server cannot reach the address. Choose another one, or a download outbound |

If the core stays stopped without an error, check that **Maintenance** is off.

## Sign-in is locked

After 10 wrong passwords, wait 10 minutes. If you forgot the password, set a new one from the [command line](manage.md#the-programs-own-options).

## Report a bug

Write the output of `sui -v`, the operating system and the relevant part of the log in [GitHub issues](https://github.com/alireza0/s-ui/issues). Remove IPs, domains, UUIDs and keys first.
