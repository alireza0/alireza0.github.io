---
title: 常见问题
description: 常见故障以及如何查找原因
---

# 常见问题

## 面板打不开

1. 确认它正在运行：`x-ui status` 或 `s-ui status`。
2. 检查访问地址。端口和路径必须都正确，包括末尾的 `/`。x-ui 运行 `x-ui settings`，s-ui 运行 `/usr/local/s-ui/sui uri`。
3. 检查用的是 `http` 还是 `https`。设置证书后，面板只响应 `https`。
4. 检查服务器和服务商两侧的防火墙。
5. 查看日志：`x-ui log` 或 `s-ui log`。

如果错误的证书路径导致无法访问，请参见 [x-ui](../x-ui/backup.md#证书错误导致无法访问) 或 [s-ui](../s-ui/backup.md#证书错误导致无法访问)。

## 忘记了用户名或密码

x-ui：运行 `x-ui`，选 **5**。s-ui：运行 `s-ui`，选 **6**，或者：

=== "x-ui"

    ```bash
    /usr/local/x-ui/x-ui setting -username NEW_USER -password 'NEW_PASSWORD'
    systemctl restart x-ui
    ```

=== "s-ui"

    ```bash
    /usr/local/s-ui/sui admin -username NEW_USER -password 'NEW_PASSWORD'
    systemctl restart s-ui
    ```

## 用户能连接，但打不开任何网站

- 查看面板首页的内核状态。如果内核已停止，日志会说明原因。
- 检查用户的流量和到期时间。
- 检查服务器时钟（`timedatectl`），对 VMess 尤其重要。
- 确认服务器本身能访问互联网：`curl -I https://www.google.com`。
- 查找是否有路由规则屏蔽了目标。
- 使用 REALITY 时，核对两端的公钥、short ID 和服务器名称。刷新订阅通常即可解决。

## 某个运营商可用，另一个不可用

不同运营商的过滤策略不同。请依次尝试：换一种协议（用 TCP 代替 UDP 或反之）、换端口、为 REALITY 换一个服务器名称、使用 CDN，最后是[经本地服务器中转](../security/chains.md)。

## 服务器 IP 被封

- 如果有域名，把服务放到 CDN 之后。
- 使用[反向隧道](../security/reverse.md)，由境外服务器主动发起连接。
- 更换 IP，但要先消除原因。请阅读[安全须知](../security/index.md)，否则新地址同样会被封。

## 速度很慢

- 开启 [BBR](server.md#4-开启-bbr)。
- 测试服务器自身的速度。在 x-ui 中是菜单项 **23**。
- 如果存在丢包，尝试 Hysteria2。
- 使用 Vision 时关闭 Mux；使用 WebSocket 时分别开启和关闭各试一次。

## 已用流量与服务商统计不一致

服务商会统计双向流量，还包括系统更新、面板和隧道开销。在中转服务器上，每个字节进一次、出一次。服务商的数字约为面板的两倍是正常的。

## 能从 x-ui 迁移到 s-ui 吗？

没有直接的转换工具。两者的数据库和内核配置不同。可以用不同端口同时安装两者，在新面板中创建用户，再通过新的订阅链接逐步迁移。
