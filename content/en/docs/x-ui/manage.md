---
title: Command line
description: The x-ui script menu, its commands and the program's own options
---

# Managing x-ui from the command line

## The menu

Run `x-ui` without anything else to open the menu.

| Number | Action |
| --- | --- |
| 1 – 4 | Install, update, install an older version, uninstall |
| 5 | Reset the username and password |
| 6 | Reset the panel's path |
| 7 | Reset the panel's settings |
| 8 | Set the port |
| 9 | Show the current settings and address |
| 10 – 12 | Start, stop, restart the panel |
| 13 | Restart Xray only |
| 14, 15 | State, logs |
| 16, 17 | Turn automatic start on or off |
| 18 | SSL certificates: get, revoke, renew, show, set for the panel |
| 19 | SSL certificate through Cloudflare |
| 20 | Firewall (ufw) |
| 21 | BBR |
| 22 | Update the geo files |
| 23 | Speed test |

## Direct commands

```bash
x-ui start          # start
x-ui stop           # stop
x-ui restart        # restart the panel and Xray
x-ui restart-xray   # restart Xray only
x-ui status         # state
x-ui settings       # login information and address
x-ui log            # logs
x-ui enable         # start with the system
x-ui disable        # do not start with the system
x-ui update         # upgrade
x-ui install        # install
x-ui uninstall      # remove
```

## The program's own options

These also work when the panel does not open. Restart the panel after a change.

```bash
cd /usr/local/x-ui
./x-ui setting -show                              # show the settings
./x-ui setting -port 20530                        # port
./x-ui setting -webBasePath /abc123/              # path
./x-ui setting -username me -password 'secret'    # login
./x-ui setting -reset                             # back to the defaults
./x-ui uri                                        # the panel's address
./x-ui cert -webCert /root/cert/example.com/fullchain.pem \
            -webCertKey /root/cert/example.com/privkey.pem
systemctl restart x-ui
```

Telegram bot options: `-enabletgbot`, `-tgbottoken`, `-tgbotchatid`, `-tgbotRuntime` and `-tgbotproxy`.

In Docker, run the same options inside the container:

```bash
docker exec -it x-ui ./x-ui setting -show
```

## Environment variables

| Variable | Default | Use |
| --- | --- | --- |
| `XUI_LOG_LEVEL` | `info` | `debug`, `info`, `warn` or `error` |
| `XUI_DEBUG` | `false` | Debug mode |
| `XUI_BIN_FOLDER` | `bin` | Folder of Xray and the geo files |
| `XUI_DB_FOLDER` | `/etc/x-ui` | Folder of the database |
