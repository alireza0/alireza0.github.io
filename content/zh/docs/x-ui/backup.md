---
title: 备份与故障排除
description: 备份、迁移和修复 x-ui
---

# 备份与故障排除

## 备份

所有内容都在一个文件中：`/etc/x-ui/x-ui.db`。复制方法：

- 在面板中：**概述 → 备份 → 备份**
- 每天通过 [Telegram 机器人](telegram.md)
- 通过 [API](api.md#每晚备份)
- 手动：

```bash
systemctl stop x-ui
cp /etc/x-ui/x-ui.db /root/x-ui-$(date +%F).db
systemctl start x-ui
```

该文件包含所有用户的密钥。证书不在其中，因此还要复制 `/root/cert`。

## 迁移到新服务器

1. 从旧服务器获取备份。
2. 在新服务器上安装**相同或更新的版本**。
3. 将证书复制到相同路径。
4. **概述 → 备份 → 恢复**。
5. 原来的地址、端口和登录信息重新生效，请用它们登录。
6. 将域名的 DNS 记录改为新 IP。通过域名连接的用户无需任何操作。

## 面板打不开

```bash
x-ui status
x-ui settings
x-ui log
ss -tlnp | grep x-ui
```

最后一条命令显示实际使用的端口。

### 证书错误导致无法访问

移除证书路径后重启：

```bash
/usr/local/x-ui/x-ui cert -webCert "" -webCertKey ""
systemctl restart x-ui
```

然后用 `http` 打开面板，最好通过 [SSH 隧道](../security/https.md#ssh-隧道)。

## Xray 无法启动

原因可在概述页面和 `x-ui log` 中看到。常见原因：

| 提示信息 | 解决办法 |
| --- | --- |
| `address already in use` | 端口被其他程序占用。用 `ss -tlnp` 查找 |
| 找不到证书文件 | 路径错误或证书未续期 |
| 找不到某个 `geosite` 或 `geoip` 列表 | 更新 geo 文件（菜单项 **22**），或更正列表名称 |
| 关于 `reverse`、`portals` 或 `bridges` 的错误 | 旧的反向代理方式已移除，请使用 [VLESS 反向代理](../security/reverse.md) |
| 关于 `allowInsecure` 的错误 | 删除它，改为固定证书 |

## IP 限制不起作用

- `nft list table inet xui` 必须能显示面板的表。
- 在 Docker 中，检查 `NET_ADMIN`。
- 参阅 [IP 限制的说明](inbounds.md#ip-限制)。

## 报告缺陷

在 [GitHub issues](https://github.com/alireza0/x-ui/issues) 中写明面板和 Xray 的版本、操作系统以及日志中的相关部分。请先删除 IP、域名、UUID 和密钥。
