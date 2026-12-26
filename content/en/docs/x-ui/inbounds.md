---
title: Inbounds and clients
description: Create an inbound, add clients and set limits in x-ui
---

# Inbounds and clients

An **inbound** is a port on which Xray waits for users. Each inbound has a protocol, a transport and a security layer. **Clients** belong to an inbound.

## Example 1: VLESS with REALITY

This needs no domain. It is a good first inbound.

1. Open **Inbounds** and press **Add Inbound**.
2. Protocol: `vless`. Port: `443`.
3. Transmission: `TCP (RAW)`. Security: `REALITY`.
4. **Target** and **SNI**: a site that supports TLS 1.3 and HTTP/2, for example `www.example.com:443` and `www.example.com`. Read [how to choose the target](../general/protocols.md#reality).
5. Generate the key pair with the button in the form.
6. In the client part, set **Flow** to `xtls-rprx-vision`.
7. Save, then open the client's QR code or link.

## Example 2: VLESS over XHTTP or WebSocket behind a CDN

1. Point the domain at the server and [get a certificate](../general/server.md#6-get-a-certificate).
2. Protocol `vless`, port `443` or [another port the CDN accepts](../general/protocols.md#behind-a-cdn).
3. Transmission: `XHTTP` or `WebSocket`, with a path that is hard to guess, such as `/a8f3k2`.
4. Security: `TLS`. Enter the domain in **SNI** and press **Set Cert from Panel**.
5. Leave the flow empty. Vision does not work with these transports.
6. Turn on the CDN's proxy. Set its SSL mode to **Full (strict)**.

To hand out CDN addresses that differ from the server's own address, use **External Proxy** in the inbound. Each entry becomes a separate link.

## Example 3: Hysteria2

1. Protocol: `hysteria`, version 2, on any free port.
2. Enter the domain and the certificate in the TLS part.
3. Open the same port for **UDP** in the firewall.

**Extra Ports** makes the inbound listen on more ports or on a range. That is what Hysteria needs for port hopping.

## Which transport and security go together

| Transport | TLS | REALITY | Good for |
| --- | --- | --- | --- |
| TCP (RAW) | Yes | Yes | Direct connection. The only one for Vision and fallback |
| XHTTP | Yes | Yes | CDN, or a direct connection with REALITY |
| WebSocket | Yes | No | CDN and nginx, supported by nearly every app |
| gRPC | Yes | Yes | CDN and nginx |
| HTTPUpgrade | Yes | No | CDN, lighter than WebSocket |
| mKCP | No | No | UDP on lossy lines, without TLS |
| Hysteria | Always | No | UDP, only for the `hysteria` protocol |
| XDRIVE | No | No | Passes data through cloud storage. Only VLESS with VLESS encryption |

In x-ui, REALITY is available for VLESS and Trojan. TLS is available for VLESS, VMess, Trojan and Shadowsocks. The transport and security must be the same on the server and in the user's app. The share link contains them, so do not type them by hand.

For XHTTP, leave **mode** on `auto`. If a CDN breaks the connection, try `packet-up`, which is the most compatible mode.

## Client fields

| Field | Meaning |
| --- | --- |
| Email | The client's unique name in the panel. It does not have to be a real address |
| ID / Password / Auth Password | The key for the connection. The name depends on the protocol |
| Subscription | The subscription ID. Clients with the same ID appear in one [subscription](subscription.md). Shown when the subscription service is on |
| Telegram ID | The user's numeric ID or username. Lets them ask the [bot](telegram.md) about their usage. Shown when the bot is on |
| Total Traffic | Limit in GB. `0` means unlimited |
| IP Limit | Number of IPs at the same time. `0` means unlimited |
| Expiration | Leave it empty for no expiry |
| Start on Initial Use | The days start counting at the first connection |
| Auto Renew | Resets the traffic and extends the date by this many days after expiry. `0` turns it off |
| Reverse Tag | Only for a [reverse tunnel](../security/reverse.md). Such a client cannot be used for ordinary browsing |

To create many clients at once, choose **Add Bulk** in the inbound's menu.

## IP limit

- It works only on Linux and needs `nftables`. In Docker it also needs `NET_ADMIN`.
- The panel checks every 2 seconds. IPs beyond the limit are blocked on that inbound's port for 60 seconds.
- Users behind one modem share one IP and count as one.
- Behind a CDN or a relay, the server may see the CDN's IP instead of the user's. Do not use the limit there unless the real address is passed on.
- Mobile users change IP often. A limit of `1` can disconnect them, so `2` is safer.

## Useful actions

- **Clone** copies an inbound to a random port. The transport and security settings, including the REALITY keys, stay the same. The protocol settings and clients start fresh.
- **Export Inbound** and **Import an Inbound** move one inbound to another server.
- **Reset Clients Traffic** and **Delete Depleted Clients** are in the inbound's menu.
- Search looks through all inbounds and clients.

## Several services on port 443

Use [fallback](../security/fallback.md): one VLESS or Trojan inbound with TLS listens on `443` and passes other traffic to inner inbounds.
