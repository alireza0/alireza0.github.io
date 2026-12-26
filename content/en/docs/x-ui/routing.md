---
title: Outbounds and routing
description: Outbounds, routing rules, WARP, balancers, DNS and geodata in x-ui
---

# Outbounds and routing

An **outbound** is a way out of the server. **Routing rules** decide which outbound each connection takes. Rules are checked from top to bottom, and the first match wins. Traffic that matches no rule takes the first outbound in the list.

## Outbounds

![Outbounds page](../img/x-ui-outbounds.png){ .shot }

A new panel has `direct` (straight to the internet) and `blocked` (drop). To add another server:

1. Open **Outbounds** and press **Add Outbound**.
2. Fill in the form, or paste a link such as `vless://…` in **Link converter**.
3. Give it a clear tag, for example `germany`.
4. Save, then press **Test Outbound**.

Keep `direct` first, unless you want all unmatched traffic to go through the new outbound.

## Ready-made rules

![Routing page](../img/x-ui-rules.png){ .shot }

**Routing → Basic Routing** covers the usual needs without writing a rule:

| Item | Use |
| --- | --- |
| Block IPs / Block Domains | Private addresses, Iranian addresses and sites, ads |
| Block BitTorrent Protocol | Prevents abuse complaints from the provider |
| Direct IPs / Direct Domains | Always go out directly |
| IPv4 Routing | Reach the chosen sites over IPv4 only |
| WARP Routing | Send the chosen sites through WARP |

Press **Save** after a change. **Xray Configs → Basics** also has **Family Protection**, a DNS that blocks adult and malware sites.

Block at least **private addresses**. Otherwise users can reach your server's internal network. Whether to block Iranian sites is explained in [Routing for safety](../security/routing.md).

## Writing a rule

Press **Add Rule** and fill in only the conditions you need. A rule matches when **all** its conditions match. Drag rules to change their order, then press **Save**.

| Example | Condition | Outbound |
| --- | --- | --- |
| Send one site through another server | Domain: `domain:example.com` | `germany` |
| Send one client through another server | User: the client's email | `germany` |
| Send a whole inbound through another server | Inbound tag | `germany` |
| Block a port | Port: `25` | `blocked` |

Ways to write a domain:

- `domain:example.com` is the domain and all its subdomains.
- `full:www.example.com` is exactly this name.
- `geosite:google` is a ready-made list.
- `ext:geosite_IR.dat:ir` is a list from an extra file.

Domain rules need **Sniffing** on the inbound. Without it Xray may see only the IP.

## WARP

WARP gives the server a second, Cloudflare address. It helps with sites that refuse your server's IP.

![WARP window](../img/x-ui-warp.png){ .shot width="300" }

1. On the **Outbounds** page, choose **WARP** in the menu.
2. Press **Create** to make an account, choose WireGuard or MASQUE, and press **Add Outbound**.
3. Test the outbound.
4. Pick the sites in **Basic Routing → WARP Routing**.

## Balancers

A balancer spreads traffic over several outbounds, or picks the best one.

1. **Xray Configs → Balancers → Add Balancer**.
2. **Selectors**: the outbound tags. A selector matches every tag that begins with it.
3. **Strategy**: `Random`, `Round Robin`, `Least Ping` or `Least Load`.
4. **Fallback**: the outbound to use when none is reachable.
5. In a routing rule, choose the balancer instead of an outbound.

## DNS

Without this section Xray uses the server's DNS. Turn it on in **Xray Configs → DNS** when you need a filtering DNS (such as AdGuard) or different servers for some domains.

## GeoData

`geoip:` and `geosite:` read files that become outdated.

- By hand: `x-ui`, then **22**.
- Automatically: **Xray Configs → GeoData**. Turn it on, set a schedule such as `0 4 * * *` (every day at 04:00) and add the files and their addresses.

## The raw template

**Xray Configs → Advanced** shows the JSON template. Use it only for options that have no form. Take a backup first. **Reset to Default**, on the **Basics** tab, brings back the original template.
