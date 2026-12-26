---
title: Installation
description: Install, upgrade and remove s-ui
---

# Installing s-ui

You need a server and root access. [Prepare the server](../general/server.md) first.

| System | Architectures |
| --- | --- |
| Linux | amd64, arm64, armv7, armv6, armv5, 386, s390x |
| Windows | amd64, arm64 |

## Linux

```bash
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/main/install.sh)
```

For another installer language, set `SUI_LANG` to `en`, `fa`, `ru`, `vi`, `zhcn` or `zhtw`:

```bash
SUI_LANG=fa bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/main/install.sh)
```

The script asks whether you want to change the settings. If you answer no on a new server, it makes a random username and password. If you answer yes but do not change the admin login, a new server keeps `admin` / `admin`: change it at once. The password is stored hashed, so write it down. To see the username and the address again:

```bash
/usr/local/s-ui/sui admin -show
/usr/local/s-ui/sui uri
```

Default values, if you do not change them:

| | Port | Path |
| --- | --- | --- |
| Panel | `2095` | `/app/` |
| Subscription | `2096` | `/sub/` |

!!! warning "Before the first login"
    Without a certificate, everyone on the way can read the panel's traffic. [Set up HTTPS or an SSH tunnel](../security/https.md) before you type the password.

## Alpine

Alpine has no `bash` or `curl`, so install them first. The script sets up an OpenRC service.

```bash
apk add bash curl
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/main/install.sh)
rc-service s-ui status
```

## Docker

```yaml title="docker-compose.yml"
services:
  s-ui:
    image: alireza7/s-ui
    container_name: s-ui
    hostname: s-ui
    network_mode: host
    volumes:
      - ./db:/app/db
      - ./cert:/app/cert
    restart: unless-stopped
```

```bash
mkdir s-ui && cd s-ui     # put docker-compose.yml here
docker compose up -d
```

- With `network_mode: host` every new inbound works at once. If you use `ports` instead, add `2095`, `2096` and the port of **each** inbound, and add `/udp` for Hysteria2 and TUIC.
- The first login is `admin` / `admin`. **Change it right away.**
- Inside the container, certificates are in `/app/cert`. Enter that path in the panel.

## Windows

1. Download the Windows file from the [releases page](https://github.com/alireza0/s-ui/releases/latest) and extract it.
2. Run `install-windows.bat` **as administrator** and follow the steps.
3. Open `http://localhost:2095/app/`.

## Upgrade

Take a [backup](backup.md) first.

=== "In the panel"

    When a new version is out, the panel shows it. Press **Update now**. This works for installations with systemd, not in Docker.

=== "Script"

    ```bash
    s-ui update
    ```

=== "Docker"

    ```bash
    docker compose pull && docker compose up -d
    ```

!!! warning "Upgrading to 1.7.0"
    - Routing rules, DNS servers and DNS rules move to a new place in the database. If you go back to an older version, it **does not see them**. Keep the backup.
    - Versions before 1.6.12 have security problems that were fixed later. Do not stay on them.
    - Scripts that wrote rules or DNS through the `config` object must change. See [API](api.md#rules-and-dns).

## Install a specific version

```bash
VERSION=v1.7.0 && bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/$VERSION/install.sh) $VERSION
```

## Files

| Path | Content |
| --- | --- |
| `/usr/local/s-ui/db/s-ui.db` | Database |
| `/usr/local/s-ui/sui` | The program. sing-box is built into it |
| `/usr/bin/s-ui` | Management script |
| `/root/cert/`, `/root/cert-CF/` | Certificates made by the script |
| `/etc/sing-box/self.crt`, `self.key` | Self-signed certificate made by the script |

## Uninstall

```bash
s-ui uninstall
```

!!! danger
    This also deletes the database. Copy the backup off the server first.
