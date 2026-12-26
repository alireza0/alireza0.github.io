---
title: 安装
description: 安装、升级和卸载 x-ui
---

# 安装 x-ui

你需要一台 Linux 服务器和 root 权限。支持的架构有 amd64、arm64、armv7、armv6、armv5、386 和 s390x。请先[准备服务器](../general/server.md)。

## 快速安装

```bash
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/x-ui/main/install.sh)
```

全新安装时，脚本只询问你是否要自行指定端口。用户名、密码和路径会随机生成；如果你不指定端口，端口也会随机生成。再次查看这些信息：

```bash
x-ui settings
```

!!! warning "首次登录之前"
    没有证书时，链路上的任何人都能读取面板流量。请在输入密码之前[配置 HTTPS 或 SSH 隧道](../security/https.md)。

## 免交互安装

适用于自动化部署。未提供的变量会使用随机值。

```bash
XUI_NONINTERACTIVE=1 XUI_USERNAME=me XUI_PASSWORD='a-long-password' \
XUI_PANEL_PORT=20530 XUI_WEB_BASE_PATH=abc123 \
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/x-ui/main/install.sh)
```

这些值仅在面板仍使用默认的 `admin` 登录时生效，不会改动已有的配置。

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

同一镜像也发布在 `ghcr.io/alireza0/x-ui`。

- 面板监听端口 `54321`，登录为 `admin` / `admin`。**请立即修改登录信息和路径。**
- `network_mode: host` 让每个新建的入站无需映射端口即可使用。
- IP 限制功能需要 `NET_ADMIN`。

## Windows

从[发行页面](https://github.com/alireza0/x-ui/releases)下载 `x-ui-windows-amd64.zip`，解压后运行 `xui-release.exe`。面板地址为 `http://localhost:54321`，登录为 `admin` / `admin`。管理脚本和 IP 限制仅在 Linux 上可用。

## 升级

请先[备份](backup.md)。

=== "脚本"

    ```bash
    x-ui update
    ```

=== "Docker"

    ```bash
    docker compose pull && docker compose up -d
    ```

升级会保留你的设置和用户。

!!! warning "升级到 1.16"
    - 需要 Xray-core **26.11.9** 或更新版本。安装包已包含合适的版本。不要在概述页面切换到更旧的版本。
    - `allowInsecure` 已被移除。对使用自签名证书的出站，请使用**固定 Peer 证书**或**按名称验证 Peer 证书**。
    - 面板不会保存 Xray 拒绝的配置。如果保存失败，请阅读提示信息，它会指出出错的字段。

## 安装指定版本

```bash
VERSION=1.8.0 && bash <(curl -Ls "https://raw.githubusercontent.com/alireza0/x-ui/$VERSION/install.sh") $VERSION
```

有些版本名以 `v` 开头，例如 `v1.15.0`。请按照[发行页面](https://github.com/alireza0/x-ui/releases)上显示的名称原样填写。

较新版本的数据库可能无法在旧版本上使用。请恢复用该版本制作的备份。

## 文件

| 路径 | 内容 |
| --- | --- |
| `/etc/x-ui/x-ui.db` | 数据库：设置、入站、客户端 |
| `/usr/local/x-ui/` | 程序和 Xray |
| `/usr/bin/x-ui` | 管理脚本 |
| `/root/cert/` | 脚本生成的证书 |

## 卸载

```bash
x-ui uninstall
```

!!! danger
    这会同时删除 `/etc/x-ui`，包括数据库。请先把备份复制到服务器之外。
