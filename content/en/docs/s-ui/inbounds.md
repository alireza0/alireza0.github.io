---
title: Inbounds and clients
description: TLS objects, inbounds and clients in s-ui
---

# Inbounds and clients

The order in s-ui is: a **TLS object** first, then an **inbound** that uses it, then a **client** that may use the inbound.

## 1. TLS object

On **TLS Settings** you create a certificate or a REALITY key once, and use it in several inbounds.

### REALITY

1. Press **Add** and choose **Reality**.
2. **Server name** (SNI) and the **handshake server**: a site with TLS 1.3 and HTTP/2. Read [how to choose the target](../general/protocols.md#reality).
3. Generate the key pair and the short ID with the button.
4. Save.

### Ordinary TLS

1. Press **Add** and choose **TLS**.
2. Enter the domain as the server name.
3. Under **Use Path**, enter the certificate's paths, for example `/root/cert/example.com/fullchain.pem` and `privkey.pem`.
4. Save.

If the server should get the certificate itself, add an ACME **Certificate Provider** on the **TLS Settings** page and select it in the TLS object. Ports `80` or `443` must be free for that, or you can use the DNS challenge.

!!! warning
    Do not turn on **Allow Insecure** on the client's side for a public server. Anyone on the way can then pretend to be your server.

## 2. Inbound

![Inbounds page](../img/s-ui-inbounds.png){ .shot }

Open **Inbounds**, press **Add**, and choose the type, a clear tag and a port.

| Inbound | TLS object | Notes |
| --- | --- | --- |
| VLESS + REALITY | REALITY | Port `443`, no transport |
| VLESS or VMess + WebSocket | TLS | For a CDN. Set a random path |
| Hysteria2, TUIC | TLS | Open the port for **UDP** |
| Trojan, AnyTLS, Naive | TLS | Needs a domain |
| Shadowsocks | None | Use a `2022-blake3` method |

The inbound's tag is the **name users see** in their app.

### Several addresses for one inbound

**Multi Domain** publishes one inbound at several addresses, for example the server's IP and a CDN domain. Each address becomes its own config in the subscription, with its own name.

## 3. Client

![Clients page](../img/s-ui-clients.png){ .shot }

Open **Clients** and press **Add**.

| Field | Meaning |
| --- | --- |
| Name | Unique. It is also the **end of the subscription link**, so do not choose one that is easy to guess |
| Remark | The name shown to the user |
| Group | For sorting and filtering |
| Volume | Traffic limit. `0` means unlimited |
| Expiry | Leave it empty for no expiry |
| Delay Start | The days start counting at the first traffic. The number comes from **Reset Days** |
| Auto Reset | Resets the usage every **Reset Days** days |
| Inbound Tags | The inbounds this client may use |

![Edit client window](../img/s-ui-edit-client.png){ .shot }

- The **Config** tab holds the keys for each protocol. They are made automatically.
- The **Links** tab adds a link or a subscription from another server. The user receives all of them in one link.

!!! note
    If you rename a client, the old subscription link stops working.

### Bulk actions

**Add Bulk** creates many clients at once. **Edit Bulk** adds days or volume, and adds or removes inbounds for the selected clients.

## Charts and live sessions

![Traffic chart](../img/s-ui-traffic-chart.png){ .shot }

Every inbound, outbound and client has a traffic chart. The sessions window shows who is connected right now and to where. **Disconnect User** closes a client's connections, but the client can connect again. To stop that, disable the client.
