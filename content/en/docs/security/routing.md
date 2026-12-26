---
title: Routing for safety
description: What the server should not send out, and why
---

# Routing for safety

The traffic that **leaves** the server can also give it away or cause trouble. A few rules prevent most of it.

## 1. Iranian sites and addresses

When a server abroad sends many requests to services that only people in Iran use, such as shops and taxi apps, it is easy to recognise as a proxy. The answer has two parts:

1. **On the server, block** Iranian sites and addresses.
2. **In the user's app, set them to direct.** The user notices nothing, and these sites even open faster. Part of the user's traffic also no longer goes to that single foreign IP.

If you do only the first part, local sites stop working for the user while the proxy is on.

=== "x-ui"

    **Routing → Basic Routing**: choose Iran in **Block IPs** and in **Block Domains**. These are the values `ext:geoip_IR.dat:ir` and `ext:geosite_IR.dat:ir`.

    For the users' side: **Panel Settings → Subscription Json → Direct Connection**. It applies only to the JSON subscription.

=== "s-ui"

    **Rules → Preset Rulesets**: add **Site-Iran** and **IP-Iran**, then a rule with `geosite-ir` and `geoip-ir` and the action **Reject**.

    For the users' side, use the [JSON or Clash template](../s-ui/subscription.md#json-template).

With a [chain through a local server](chains.md), do not block these sites. Send them out **directly** from the local server.

For apps without a ready-made list, there is [iran-hosted-domains](https://github.com/bootmortis/iran-hosted-domains).

!!! note
    This lowers the risk but does not remove it. A server can still be recognised by other signs.

## 2. Private addresses

Without this rule, a user can reach services inside your server or its network, such as a database or the provider's internal service. Block `geoip:private` in x-ui (**Block IPs**). New s-ui installations have this rule already.

## 3. BitTorrent

Downloading by torrent leads to copyright complaints, and the provider may switch the server off. x-ui has the switch **Block BitTorrent Protocol**. In s-ui, make a rule with the protocol `bittorrent` and the action **Reject**.

Encrypted torrent traffic is not always recognised, so this does not stop all of it.

## 4. Mail port

Block outgoing port `25`. An infected device of one user can otherwise send spam through your server, and its IP ends up on blacklists.

## 5. Ads, trackers and malware

- Block the ads list: `geosite:category-ads-all` in x-ui, or **Site-Ads** in s-ui's preset rule-sets.
- A filtering DNS on the server blocks more. [AdGuard DNS](https://adguard-dns.io/en/public-dns.html) has the address `https://dns.adguard-dns.com/dns-query`. Enter it in the panel's DNS section.

Too much blocking breaks some sites and apps. If a user reports a problem, first turn off the ads rule and test again.

## 6. Sensitive sites through another outbound

Some sites refuse data centre IPs. Send only those through [WARP in x-ui](../x-ui/routing.md#warp) or [WARP in s-ui](../s-ui/routing.md#endpoints-and-warp).

## Order of the rules

The first match wins, so put them in this order:

1. Block private addresses, torrent and port 25
2. Block ads
3. Iranian sites: block, or direct on a local server
4. Special sites to WARP or another server
5. Everything else to the default outbound
