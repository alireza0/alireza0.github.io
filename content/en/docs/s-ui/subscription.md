---
title: Subscription
description: Subscription links, JSON and Clash output, and templates in s-ui
---

# Subscription

The subscription service is on from the start. It has its own port, path and certificate, so users never need the panel's address.

## The link

```text
https://DOMAIN:2096/sub/CLIENT_NAME
```

The end of the link is the client's **name**. A disabled client, or a wrong name, gets `400`.

## Formats

One address gives several formats:

| Address | Output |
| --- | --- |
| `…/sub/NAME` | Chosen by the app that asks. Ordinary links if the app is unknown |
| `…/sub/NAME?format=json` | Complete sing-box configuration |
| `…/sub/NAME?format=clash` | Clash / Mihomo configuration |
| `…/sub/NAME?format=happ` | For the Happ app |

Without `format`, the panel recognises the official sing-box apps, Clash and Mihomo apps, and Happ. Every other app, including Hiddify, receives links. If an app receives the wrong output, add `format` to the link.

## Settings

**Settings → Subscription**

| Setting | Default | Meaning |
| --- | --- | --- |
| Port / Path | `2096`, `/sub/` | Change the path to something hard to guess |
| Domain | empty | If set, other names and the bare IP are refused |
| Certificate and key | empty | Both are needed for `https` |
| Subscription URI | empty | The public address when the service is behind nginx or a CDN |
| Automatic Update Time | `12` | Hours between refreshes in the app |
| Enable Encoding | on | Base64 for the link format. Leave it on |
| Enable Client Info | off | Adds the remaining volume and days to the names |
| Client Remark in Node Names | on | Puts the client's name before each config's name |
| Custom HTTP Headers | empty | Extra headers, one `Name: value` per line |

## JSON template

The **JSON Subscription** tab decides what the sing-box output contains, apart from the servers. Use the form where you can.

!!! warning "The template is not a complete sing-box configuration"
    Write `rules`, `rule_set` and `final` at the **top level**, not inside `route`. The panel ignores keys it does not know, without a message.

This template sends Iranian sites and private addresses directly, and blocks ads:

```json title="Template"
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

- The panel builds the outbounds `proxy` (manual choice), `auto` (fastest) and `direct`. You can use these names in rules.
- When you write `rules`, the default rules are **not** added. Do not forget `sniff`.
- `inbounds` in the template replaces the default inbounds completely.

Test the result with the same version of sing-box that your users have:

```bash
curl -o config.json "https://DOMAIN:2096/sub/NAME?format=json"
sing-box check -c config.json
```

## Clash template

The **Clash Subscription** tab takes an ordinary Clash configuration. The panel adds the servers to it, together with the groups `Proxy` and `Auto`.

```yaml title="Template"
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

- `filter` puts servers in a group when their name matches.
- **Disable Default Groups** leaves out `Proxy` and `Auto`. Every group named in the rules must then exist in your template.
- With **Support 'all'**, the word `all` in a group's `proxies` means every server.
- **Enable UDP by default** adds `udp: true` to the servers. Mihomo keeps UDP off without it.

## If it does not work

| Problem | Reason |
| --- | --- |
| `400` | Wrong name, or the client is disabled |
| The list is empty | No inbound is chosen for the client |
| Snell, Naive or ShadowTLS is missing in Clash | The Clash output leaves them out. Use JSON |
| `rule-set not found` in the app | `rule_set` was written inside `route` |
| Nothing opens | The subscription port is closed in the firewall |
