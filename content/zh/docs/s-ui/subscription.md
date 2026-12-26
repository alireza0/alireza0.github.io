---
title: 订阅
description: s-ui 中的订阅链接、JSON 与 Clash 输出以及模板
---

# 订阅

订阅服务默认开启。它有独立的端口、路径和证书，因此用户永远不需要知道面板地址。

## 链接

```text
https://DOMAIN:2096/sub/CLIENT_NAME
```

链接末尾是客户端的**名称**。被禁用的客户端或错误的名称会返回 `400`。

## 格式

一个地址提供多种格式：

| 地址 | 输出 |
| --- | --- |
| `…/sub/NAME` | 根据发起请求的软件自动选择。软件未知时返回普通链接 |
| `…/sub/NAME?format=json` | 完整的 sing-box 配置 |
| `…/sub/NAME?format=clash` | Clash / Mihomo 配置 |
| `…/sub/NAME?format=happ` | 用于 Happ 应用 |

不带 `format` 时，面板可识别官方 sing-box 应用、Clash 和 Mihomo 应用以及 Happ。其他所有软件（包括 Hiddify）收到的是链接。如果某个软件收到了错误的输出格式，请在链接中添加 `format`。

## 设置

**设置 → 订阅**

| 设置 | 默认值 | 含义 |
| --- | --- | --- |
| 端口 / 默认路径 | `2096`、`/sub/` | 将路径改为难以猜测的值 |
| 域名 | 空 | 设置后，其他名称和直接用 IP 的访问会被拒绝 |
| 证书和密钥 | 空 | 使用 `https` 两者都需要 |
| 订阅 URI | 空 | 服务位于 nginx 或 CDN 之后时的公开地址 |
| 自动更新时间 | `12` | 客户端两次刷新之间的小时数 |
| 启用 Base64 编码 | 开 | 链接格式的 Base64 编码。请保持开启 |
| 启用用户信息 | 关 | 在名称中附加剩余流量和天数 |
| 节点名称包含用户备注 | 开 | 将客户端名称置于每个配置名称之前 |
| 自定义 HTTP 标头 | 空 | 额外的响应头，每行一个 `Name: value` |

## JSON 模板

**JSON 订阅**选项卡决定 sing-box 输出中除服务器以外的内容。能用表单时请使用表单。

!!! warning "模板不是完整的 sing-box 配置"
    请将 `rules`、`rule_set` 和 `final` 写在**顶层**，而不是 `route` 内部。面板会忽略不认识的键，且不给任何提示。

下面的模板让伊朗网站和私有地址直连，并屏蔽广告：

```json title="模板"
{
  "rules": [
    { "action": "sniff" },
    { "protocol": "dns", "action": "hijack-dns" },
    { "ip_is_private": true, "action": "route", "outbound": "direct" },
    { "rule_set": "category-ads", "action": "reject" },
    { "rule_set": ["geosite-ir", "geoip-ir"], "action": "route", "outbound": "direct" }
  ],
  "rule_set": [
    {
      "type": "remote",
      "tag": "geosite-ir",
      "format": "binary",
      "url": "https://raw.githubusercontent.com/Chocolate4U/Iran-sing-box-rules/rule-set/geosite-ir.srs"
    },
    {
      "type": "remote",
      "tag": "geoip-ir",
      "format": "binary",
      "url": "https://raw.githubusercontent.com/Chocolate4U/Iran-sing-box-rules/rule-set/geoip-ir.srs"
    },
    {
      "type": "remote",
      "tag": "category-ads",
      "format": "binary",
      "url": "https://raw.githubusercontent.com/Chocolate4U/Iran-sing-box-rules/rule-set/geosite-category-ads-all.srs"
    }
  ],
  "final": "proxy"
}
```

- 面板会构建出站 `proxy`（手动选择）、`auto`（最快）和 `direct`。可以在规则中使用这些名称。
- 当你自己写 `rules` 时，默认规则**不会**被添加。别忘了 `sniff`。
- 模板中的 `inbounds` 会完全替换默认入站。

请用与用户相同版本的 sing-box 测试结果：

```bash
curl -o config.json "https://DOMAIN:2096/sub/NAME?format=json"
sing-box check -c config.json
```

## Clash 模板

**Clash 订阅**选项卡接受普通的 Clash 配置。面板会把服务器以及分组 `Proxy` 和 `Auto` 添加进去。

```yaml title="模板"
mixed-port: 7890
mode: rule
log-level: info

dns:
  enable: true
  enhanced-mode: fake-ip
  fake-ip-range: 198.18.0.1/16
  nameserver:
    - https://1.1.1.1/dns-query

proxy-groups:
  - name: Germany
    type: url-test
    filter: "(?i)de|germany"
    url: http://www.gstatic.com/generate_204
    interval: 300

rules:
  - GEOIP,Private,DIRECT
  - GEOSITE,category-ads-all,REJECT
  - GEOSITE,category-ir,DIRECT
  - GEOIP,IR,DIRECT
  - MATCH,Proxy
```

- `filter` 将名称匹配的服务器放入分组。
- **禁用默认分组**会去掉 `Proxy` 和 `Auto`。这时规则中提到的每个分组都必须存在于你的模板中。
- 启用**支持 'all'** 后，分组的 `proxies` 中的 `all` 表示所有服务器。
- **默认启用 UDP** 会为服务器添加 `udp: true`。不添加时 Mihomo 默认关闭 UDP。

## 如果无法使用

| 问题 | 原因 |
| --- | --- |
| `400` | 名称错误或客户端已禁用 |
| 列表为空 | 没有为该客户端选择入站 |
| Clash 中缺少 Snell、Naive 或 ShadowTLS | Clash 输出不包含它们。请使用 JSON |
| 客户端中提示 `rule-set not found` | `rule_set` 被写在了 `route` 内部 |
| 完全打不开 | 防火墙中未放行订阅端口 |
