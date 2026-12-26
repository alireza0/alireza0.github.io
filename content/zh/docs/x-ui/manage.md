---
title: 命令行
description: x-ui 脚本菜单、命令以及程序自身的选项
---

# 通过命令行管理 x-ui

## 菜单

不带任何参数运行 `x-ui` 即可打开菜单。

| 编号 | 操作 |
| --- | --- |
| 1 – 4 | 安装、更新、安装旧版本、卸载 |
| 5 | 重置用户名和密码 |
| 6 | 重置面板路径 |
| 7 | 重置面板设置 |
| 8 | 设置端口 |
| 9 | 显示当前设置和访问地址 |
| 10 – 12 | 启动、停止、重启面板 |
| 13 | 仅重启 Xray |
| 14、15 | 状态、日志 |
| 16、17 | 开启或关闭开机自启 |
| 18 | SSL 证书：申请、吊销、续期、查看、应用到面板 |
| 19 | 通过 Cloudflare 申请 SSL 证书 |
| 20 | 防火墙（ufw） |
| 21 | BBR |
| 22 | 更新 geo 文件 |
| 23 | 测速 |

## 直接命令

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

## 程序自身的选项

当面板打不开时这些命令同样有效。修改后请重启面板。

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

Telegram 机器人选项：`-enabletgbot`、`-tgbottoken`、`-tgbotchatid`、`-tgbotRuntime` 和 `-tgbotproxy`。

在 Docker 中，需在容器内执行同样的选项：

```bash
docker exec -it x-ui ./x-ui setting -show
```

## 环境变量

| 变量 | 默认值 | 用途 |
| --- | --- | --- |
| `XUI_LOG_LEVEL` | `info` | `debug`、`info`、`warn` 或 `error` |
| `XUI_DEBUG` | `false` | 调试模式 |
| `XUI_BIN_FOLDER` | `bin` | Xray 和 geo 文件所在目录 |
| `XUI_DB_FOLDER` | `/etc/x-ui` | 数据库所在目录 |
