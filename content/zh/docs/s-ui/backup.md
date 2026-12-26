---
title: 备份与故障排除
description: 备份、迁移和修复 s-ui
---

# 备份与故障排除

## 备份

在面板中：**主页 → 备份与恢复 → 下载备份**。排除图表数据和变更数据可大幅减小文件，且不会丢失任何设置。

也可以在面板运行时通过命令行备份：

```bash
/usr/local/s-ui/sui backup -output /root/s-ui-$(date +%F).db -exclude changes,stats
```

要每晚执行，请用 `crontab -e` 添加。在 cron 中，`%` 必须写成 `\%`：

```bash
0 4 * * * /usr/local/s-ui/sui backup -output /root/s-ui-$(date +\%F).db -exclude changes,stats
```

该文件包含所有用户的密钥。证书不在其中，因此还要复制 `/root/cert` 和 `/root/cert-CF`。

## 恢复或迁移到新服务器

1. 在新服务器上安装**相同或更新的版本**。
2. 将证书复制到相同路径。
3. **主页 → 备份与恢复 → 恢复备份**。
4. 面板使用备份中的地址和登录信息重启，请用它们登录。
5. 将域名的 DNS 记录改为新 IP。

如果备份中的某个证书无法在新服务器上加载，面板会关闭该服务的 HTTPS 并提示你。请在**设置**中填写新路径。

只恢复你自己的备份。恢复后，需重新设置 DERP 服务的 `config_path`。

## 面板打不开

```bash
s-ui status
/usr/local/s-ui/sui uri
/usr/local/s-ui/sui setting -show
s-ui log
ss -tlnp | grep sui
```

如果设置中填写了**域名**，面板不会响应 IP 或其他名称的访问。

### 证书错误导致无法访问

```bash
/usr/local/s-ui/sui setting -clearCert
systemctl restart s-ui
```

然后用 `http` 打开面板，最好通过 [SSH 隧道](../security/https.md#ssh-隧道)。

## 内核无法启动

查看**主页 → 日志**中的最后几行。常见原因：

| 提示信息 | 解决办法 |
| --- | --- |
| `address already in use` | 端口被其他程序占用。用 `ss -tlnp` 或 `ss -ulnp` 查找 |
| 找不到证书文件 | 在 **TLS 设置**中更正路径。在 Docker 中路径以 `/app/cert` 开头 |
| `rule-set not found` | 某条规则使用了已删除的规则集 |
| 规则集无法下载 | 服务器访问不到该地址。换一个地址，或指定下载出站 |

如果内核保持停止且没有错误，请检查**维护**模式是否已关闭。

## 登录被锁定

密码错误 10 次后，请等待 10 分钟。如果忘记密码，请通过[命令行](manage.md#程序自身的选项)设置新密码。

## 报告缺陷

在 [GitHub issues](https://github.com/alireza0/s-ui/issues) 中写明 `sui -v` 的输出、操作系统以及日志中的相关部分。请先删除 IP、域名、UUID 和密钥。
