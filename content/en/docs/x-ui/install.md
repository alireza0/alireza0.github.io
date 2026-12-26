---
title: Installation
description: Install, upgrade and remove x-ui
---

# Installing x-ui

You need a Linux server and root access. The supported architectures are amd64, arm64, armv7 and 386. [Prepare the server](../general/server.md) first.

## Quick install

```bash
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/x-ui/master/install.sh)
```

The script asks whether you want to choose the port and login yourself. Whatever you leave out gets a random value, including the username, password and path. To see them again:

```bash
x-ui settings
```

!!! warning "Before the first login"
    Without a certificate, everyone on the way can read the panel's traffic. [Set up HTTPS or an SSH tunnel](../security/https.md) before you type the password.

## Install without questions

Useful for automation. Any variable you leave out gets a random value.

```bash
XUI_NONINTERACTIVE=1 XUI_USERNAME=me XUI_PASSWORD='a-long-password' \
XUI_PANEL_PORT=20530 XUI_WEB_BASE_PATH=abc123 \
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/x-ui/master/install.sh)
```

These values apply only while the panel still has the default `admin` login. They do not change an existing setup.

## Docker

```bash
curl -fsSL https://get.docker.com | sh
mkdir x-ui && cd x-ui
```

```yaml title="docker-compose.yml"
services:
  x-ui:
    image: alireza7/x-ui
    container_name: x-ui
    network_mode: host
    cap_add:
      - NET_ADMIN
    environment:
      XRAY_VMESS_AEAD_FORCED: "false"
    volumes:
      - ./db/:/etc/x-ui/
      - ./cert/:/root/cert/
    restart: unless-stopped
```

```bash
docker compose up -d
```

- The panel opens on port `54321` with `admin` / `admin`. **Change both the login and the path right away.**
- `network_mode: host` lets every new inbound work without mapping its port.
- `NET_ADMIN` is needed for the IP limit.

## Windows

Download the Windows file from the [releases page](https://github.com/alireza0/x-ui/releases) and run it. The panel opens at `http://localhost:54321` with `admin` / `admin`. The management script and the IP limit work only on Linux.

## Upgrade

Take a [backup](backup.md) first.

=== "Script"

    ```bash
    x-ui update
    ```

=== "Docker"

    ```bash
    docker compose pull && docker compose up -d
    ```

The upgrade keeps your settings and users.

!!! warning "Upgrading to 1.16"
    - It needs Xray-core **26.11.9** or newer. The package already includes a suitable version. Do not switch to an older one on the Overview page.
    - `allowInsecure` is gone. For outbounds with a self-signed certificate, use **Pinned Peer Cert** or **Verify Peer Cert By Name**.
    - The panel does not save a configuration that Xray refuses. If saving fails, read the message. It names the wrong field.

## Install a specific version

```bash
VERSION=1.8.0 && bash <(curl -Ls "https://raw.githubusercontent.com/alireza0/x-ui/$VERSION/install.sh") $VERSION
```

A newer database may not work with an older version. Restore a backup that was made with that version.

## Files

| Path | Content |
| --- | --- |
| `/etc/x-ui/x-ui.db` | Database: settings, inbounds, clients |
| `/usr/local/x-ui/` | The program and Xray |
| `/usr/bin/x-ui` | Management script |
| `/root/cert/` | Certificates made by the script |

## Uninstall

```bash
x-ui uninstall
```

!!! danger
    This also deletes `/etc/x-ui`, including the database. Copy the backup off the server first.
