---
title: Subscription
description: Subscription links in x-ui
---

# Subscription

A subscription is one link that always returns the user's latest configs. After a change, the user only refreshes.

## Turn it on

1. **Panel Settings → Subscription**: turn on **Enable Subscription Service**.
2. Set the port (`2096` by default) and change the path `/sub/` to something hard to guess. Do the same for `/json/` on the **Subscription Json** tab.
3. Enter the domain and the certificate's paths, so that the link is `https`.
4. Save and restart the panel.
5. Open the port in the firewall.

## The links

| Format | Address |
| --- | --- |
| Links | `https://DOMAIN:2096/sub/SUB_ID` |
| Xray JSON | `https://DOMAIN:2096/json/SUB_ID` |

`SUB_ID` is the **Subscription** field of the client. The full link is in the client's **More Information** window.

## Several inbounds in one link

Give the same subscription ID to clients in different inbounds. For example, create a REALITY client and a Hysteria2 client for one person, both with the ID `ali-7f3k`. One link then returns both.

The ID is the only thing that protects the link. Do not use a plain name such as `ali`.

## Settings

| Setting | Meaning |
| --- | --- |
| Update Intervals | Hours between refreshes in the app. Default `12` |
| Encode | Base64 output. Most apps expect it, so leave it on |
| Show Usage Info | Adds the remaining traffic and days to the config names |
| Reverse Proxy URI | The public address, when the service is behind nginx or a CDN |

Apps also receive the used and total traffic and the expiry date, and many of them show it.

## JSON subscription

The **Subscription Json** tab adds options for apps with an Xray core:

- **Mux** puts several connections in one. Do not use it with Vision.
- **Direct Connection** sends the sites and addresses of a country directly.
- **Custom Routing Rules (JSON)** replaces the ready-made rules with your own. It is inside **Direct Connection**.

Fragmentation, which splits the TLS greeting so that some filters do not recognise it, is set in the inbound: tick **Fragment** on an **External Proxy** entry.

## If it does not work

- **Nothing opens:** the service is off, the panel was not restarted, or the port is closed.
- **An error instead of configs:** the ID is wrong or the client is disabled.
- **A wrong address in the configs:** open the subscription with the domain, not the IP, or set an **External Proxy** in the inbound.
- **MASQUE is missing:** it has no share link and appears only in the JSON format.
- **Another inbound is missing:** only VLESS, VMess, Trojan, Shadowsocks, Hysteria and MASQUE go into a subscription.
