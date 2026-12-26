---
title: 安全须知
description: 如何避免服务器被识别和封锁
---

# 安全须知

代理服务器面临两种威胁：有人进入面板，或过滤系统识别出服务器并封锁其 IP。本节各页面涵盖这两方面。

<div class="cards" markdown="span">
<a href="https/"><span>:material-shield-lock:</span><strong>连接面板</strong><span>证书、nginx 和 SSH 隧道</span></a>
<a href="firewall/"><span>:material-wall:</span><strong>防火墙</strong><span>只开放必需端口，阻挡探测</span></a>
<a href="fallback/"><span>:material-swap-horizontal:</span><strong>回落</strong><span>在 443 端口运行多个服务和一个真实网站</span></a>
<a href="chains/"><span>:material-link-variant:</span><strong>代理链</strong><span>CDN、中转服务器和多级内核</span></a>
<a href="reverse/"><span>:material-source-branch:</span><strong>反向隧道</strong><span>由境外服务器连接本地服务器</span></a>
<a href="routing/"><span>:material-routes:</span><strong>安全路由</strong><span>服务器不应向外发送的流量</span></a>
</div>

## 检查清单

- [ ] 面板只能通过 HTTPS 或 SSH 隧道访问
- [ ] 面板端口和路径不是默认值，密码足够长且唯一
- [ ] SSH 只接受密钥登录
- [ ] 防火墙只放行实际使用的端口
- [ ] 没有任何入站在缺少 TLS、REALITY 或加密的情况下运行
- [ ] 路由规则中屏蔽了私有地址和 BitTorrent
- [ ] 订阅路径和 ID 难以猜测
- [ ] 服务器之外有近期的备份
- [ ] 面板和内核保持最新
