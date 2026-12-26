---
title: 连接面板
description: 通过证书、nginx 或 SSH 隧道安全地打开面板
---

# 连接面板

没有 HTTPS 时，链路上的任何人都能读取你发给面板的内容，包括密码和用户密钥。请在输入任何敏感信息**之前**先保护好连接。

| 方式 | 需要域名 | 适用场景 |
| --- | --- | --- |
| [SSH 隧道](#ssh-隧道) | 否 | 首次登录，或只有你使用面板时。最安全 |
| [在面板中配置证书](#在面板中配置证书) | 是 | 常用方式 |
| [在面板前加 nginx](#在面板前加-nginx) | 是 | 服务器上已运行 nginx 时 |
| [CDN](#cdn) | 是 | 面板不能暴露服务器 IP 时 |

## SSH 隧道

在**你自己的电脑**上运行以下命令，将端口替换为面板端口。

```bash
ssh -N -L 8000:127.0.0.1:54321 root@SERVER_IP
```

命令运行期间，打开 `http://127.0.0.1:8000/` 并在后面接上面板路径。流量在 SSH 内传输。

之后你可以对互联网关闭面板：在设置中将监听地址设为 `127.0.0.1` 并重启。此后只能通过隧道访问。

如果面板已配置证书，请改为打开 `https://127.0.0.1:8000/`。浏览器会警告名称不匹配，这在此处是正常的。如果面板中设置了**域名**，需先清空它，此方式才可用。

## 在面板中配置证书

1. 将域名解析到服务器，并放行端口 `80`。
2. 从脚本菜单申请证书：

    === "x-ui"

        `x-ui` → **18** → **1**。然后 **18** → **5** 将路径设置到面板。

    === "s-ui"

        `s-ui` → **19** → **1**。然后：

        ```bash
        /usr/local/s-ui/sui setting \
          -certFile /root/cert/example.com/fullchain.pem \
          -keyFile /root/cert/example.com/privkey.pem
        ```

3. 重启面板，用 `https://DOMAIN:PORT/PATH/` 打开。

如果端口 `80` 不可用，或域名位于 Cloudflare 之后，请使用 Cloudflare 菜单项：x-ui 中为 **19**，s-ui 中为 **20**。对 s-ui，请创建仅含 `Zone:DNS:Edit` 权限的 API 令牌。x-ui 要求提供账户的 Global API Key。

证书会自动续期。使用普通方式时，续期时端口 `80` 也必须开放。

!!! note "证书是公开的"
    每张证书的名称都会出现在公开日志中。不要使用 `panel` 或 `vpn` 之类的名称。

## 在面板前加 nginx

面板在 `127.0.0.1` 上监听且不配置证书，由 nginx 处理 HTTPS。下面的示例针对端口 `54321`、路径 `/abc123/` 的 x-ui：

```nginx
server {
    listen 443 ssl;
    server_name example.com;

    ssl_certificate     /etc/letsencrypt/live/example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/example.com/privkey.pem;

    location /abc123/ {
        proxy_pass http://127.0.0.1:54321;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        client_max_body_size 100m;
    }

    location / {
        root /var/www/html;
    }
}
```

- nginx 和面板中的路径必须一致。
- `client_max_body_size` 用于恢复较大的备份。
- 对 s-ui，使用端口 `2095` 及其路径。在面板的**面板 URI** 中填写公开地址。如果 nginx 运行在另一台机器上，将其 IP 添加到**受信代理**。
- 订阅服务需要单独的 `location`，例如指向端口 `2096`。然后在订阅设置中填写其公开地址。

## CDN

开启 Cloudflare 代理时，面板端口必须是 [CDN 接受的端口](../general/protocols.md#使用-cdn)，SSL 模式必须为 **Full (strict)**。此时 CDN 公司可以看到面板流量。SSH 隧道没有这个问题。

## 配置成功之后

- 修改默认端口、路径和登录信息。
- 如果你的 IP 固定，在[防火墙](firewall.md)中只允许自己访问面板端口。
- 设置会话时长，在公用电脑上记得退出登录。
