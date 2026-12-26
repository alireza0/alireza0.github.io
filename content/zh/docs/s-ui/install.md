---
title: 安装
description: 安装、升级和卸载 s-ui
---

# 安装 s-ui

你需要一台服务器和 root 权限。请先[准备服务器](../general/server.md)。

| 系统 | 架构 |
| --- | --- |
| Linux | amd64、arm64、armv7、armv6、armv5、386、s390x |
| Windows | amd64、arm64 |

## Linux

```bash
bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/main/install.sh)
```

如需使用其他安装语言，将 `SUI_LANG` 设为 `en`、`fa`、`ru`、`vi`、`zhcn` 或 `zhtw`：

```bash
SUI_LANG=fa bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/main/install.sh)
```

脚本会询问是否要修改设置。在新服务器上回答否，会生成随机的用户名和密码。如果回答是但没有修改管理员登录信息，新服务器会保留 `admin` / `admin`：请立即修改。密码以哈希形式存储，所以请记下来。再次查看用户名和访问地址：

```bash
/usr/local/s-ui/sui admin -show
/usr/local/s-ui/sui uri
```

若未修改，默认值如下：

| | 端口 | 路径 |
| --- | --- | --- |
| 面板 | `2095` | `/app/` |
| 订阅 | `2096` | `/sub/` |

!!! warning "首次登录之前"
    没有证书时，链路上的任何人都能读取面板流量。请在输入密码之前[配置 HTTPS 或 SSH 隧道](../security/https.md)。

## Alpine

Alpine 没有 `bash` 和 `curl`，请先安装。脚本会配置 OpenRC 服务。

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

- 使用 `network_mode: host` 时，每个新入站立即生效。如果改用 `ports`，需添加 `2095`、`2096` 以及**每个**入站的端口，Hysteria2 和 TUIC 还要加 `/udp`。
- 首次登录为 `admin` / `admin`。**请立即修改。**
- 容器内证书位于 `/app/cert`，请在面板中填写该路径。

## Windows

1. 从[发行页面](https://github.com/alireza0/s-ui/releases/latest)下载 Windows 版本文件并解压。
2. **以管理员身份**运行 `install-windows.bat` 并按提示操作。
3. 打开 `http://localhost:2095/app/`。

## 升级

请先[备份](backup.md)。

=== "在面板中"

    有新版本时面板会提示。点击**立即更新**。此方式适用于使用 systemd 的安装，不适用于 Docker。

=== "脚本"

    ```bash
    s-ui update
    ```

=== "Docker"

    ```bash
    docker compose pull && docker compose up -d
    ```

!!! warning "升级到 1.7.0"
    - 路由规则、DNS 服务器和 DNS 规则迁移到数据库中的新位置。如果回退到旧版本，旧版本**看不到它们**。请保留备份。
    - 1.6.12 之前的版本存在后来才修复的安全问题，不要继续使用。
    - 通过 `config` 对象写入规则或 DNS 的脚本必须修改。参见 [API](api.md#规则与-dns)。

## 安装指定版本

```bash
VERSION=v1.7.0 && bash <(curl -Ls https://raw.githubusercontent.com/alireza0/s-ui/$VERSION/install.sh) $VERSION
```

## 文件

| 路径 | 内容 |
| --- | --- |
| `/usr/local/s-ui/db/s-ui.db` | 数据库 |
| `/usr/local/s-ui/sui` | 程序本体，内置 sing-box |
| `/usr/bin/s-ui` | 管理脚本 |
| `/root/cert/`、`/root/cert-CF/` | 脚本生成的证书 |
| `/etc/sing-box/self.crt`、`self.key` | 脚本生成的自签名证书 |

## 卸载

```bash
s-ui uninstall
```

!!! danger
    这会同时删除数据库。请先把备份复制到服务器之外。
