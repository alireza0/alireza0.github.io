---
title: Command line
description: The s-ui script menu, its commands and the program's own options
---

# Managing s-ui from the command line

## The menu

Run `s-ui` without anything else to open the menu.

| Number | Action |
| --- | --- |
| 1 – 4 | Install, update, install a chosen version, uninstall |
| 5 – 7 | Reset, set or show the admin login |
| 8 – 10 | Reset, set or show the panel settings |
| 11 – 13 | Start, stop, restart |
| 14, 15 | State, logs |
| 16, 17 | Turn automatic start on or off |
| 18 | BBR |
| 19 | SSL certificates: get, revoke, renew, self-signed |
| 20 | SSL certificate through Cloudflare |

## Direct commands

```bash
s-ui start        # start
s-ui stop         # stop
s-ui restart      # restart
s-ui status       # state
s-ui log          # logs
s-ui enable       # start with the system
s-ui disable      # do not start with the system
s-ui update       # upgrade
```

## The program's own options

The script does not pass on `admin` and `setting`. Run the `sui` program itself. Restart the service after a change.

```bash
cd /usr/local/s-ui
./sui -v                                          # panel and sing-box versions
./sui uri                                         # the panel's address
./sui admin -show                                 # show the login
./sui admin -username me -password 'secret'       # set the login
./sui setting -show                               # show the settings
./sui setting -port 20950 -path /abc123/          # panel port and path
./sui setting -subPort 20960 -subPath /xyz789/    # subscription port and path
./sui setting -certFile /root/cert/example.com/fullchain.pem \
              -keyFile /root/cert/example.com/privkey.pem
./sui setting -clearCert                          # remove the certificate, back to http
systemctl restart s-ui
```

`-reset` after `admin` or `setting` brings back the defaults.

Backup from the command line:

```bash
./sui backup -output /root/s-ui-$(date +%F).db -exclude changes,stats
```

In Docker:

```bash
docker exec -it s-ui ./sui admin -show
```

## Environment variables

| Variable | Default | Use |
| --- | --- | --- |
| `SUI_LOG_LEVEL` | `info` | `debug`, `info`, `warn` or `error` |
| `SUI_DEBUG` | `false` | Debug mode |
| `SUI_DB_FOLDER` | `db` | Folder of the database |
