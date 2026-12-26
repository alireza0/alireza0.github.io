---
title: 命令行
description: s-ui 脚本菜单、命令以及程序自身的选项
---

# 通过命令行管理 s-ui

## 菜单

不带任何参数运行 `s-ui` 即可打开菜单。

| 编号 | 操作 |
| --- | --- |
| 1 – 4 | 安装、更新、安装指定版本、卸载 |
| 5 – 7 | 重置或设置管理员登录信息、显示用户名 |
| 8 – 10 | 重置、设置或显示面板设置 |
| 11 – 13 | 启动、停止、重启 |
| 14、15 | 状态、日志 |
| 16、17 | 开启或关闭开机自启 |
| 18 | BBR |
| 19 | SSL 证书：申请、吊销、续期、自签名 |
| 20 | 通过 Cloudflare 申请 SSL 证书 |

## 直接命令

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

## 程序自身的选项

脚本不会传递 `admin` 和 `setting`。请直接运行 `sui` 程序。修改后重启服务。

```bash
cd /usr/local/s-ui
./sui -v                                          # panel and sing-box versions
./sui uri                                         # the panel's address
./sui admin -show                                 # show the username
./sui admin -username me -password 'secret'       # set the login
./sui setting -show                               # show the settings
./sui setting -port 20950 -path /abc123/          # panel port and path
./sui setting -subPort 20960 -subPath /xyz789/    # subscription port and path
./sui setting -certFile /root/cert/example.com/fullchain.pem \
              -keyFile /root/cert/example.com/privkey.pem
./sui setting -clearCert                          # remove the certificate, back to http
systemctl restart s-ui
```

`./sui admin -reset` 将用户名重置为 `admin` 并要求输入新密码。加上 `-yes` 则不再询问，登录信息变为 `admin` / `admin`。

!!! danger
    `./sui setting -reset` 会删除**所有**设置，包括证书路径和内核的基础配置。路由规则、DNS 服务器和 DNS 规则也会恢复默认。请先[备份](backup.md)。

通过命令行备份：

```bash
./sui backup -output /root/s-ui-$(date +%F).db -exclude changes,stats
```

在 Docker 中：

```bash
docker exec -it s-ui ./sui admin -show
```

## 环境变量

| 变量 | 默认值 | 用途 |
| --- | --- | --- |
| `SUI_LOG_LEVEL` | `info` | `debug`、`info`、`warn` 或 `error` |
| `SUI_DEBUG` | `false` | 调试模式 |
| `SUI_DB_FOLDER` | `db` | 数据库所在目录 |
| `SUI_UID`、`SUI_GID` | 空（root） | 仅 Docker：以该用户身份运行面板。TUN 入站以及低于 1024 的面板端口需要 root |
