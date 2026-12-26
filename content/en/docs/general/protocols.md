---
title: Choosing a protocol
description: Which protocol and transport suits which situation
---

# Choosing a protocol

No protocol works everywhere and forever. Offer users two or three that differ from each other, so that when one is blocked another still connects. A good pair is one over TCP and one over UDP.

## Quick choice

| Your situation | Suggestion | Needs a domain | x-ui | s-ui |
| --- | --- | --- | --- | --- |
| Direct connection, no domain | VLESS + TCP + REALITY + Vision | No | Yes | Yes |
| Lossy or throttled line, UDP open | Hysteria2 | Recommended | Yes | Yes |
| The server's IP is blocked, or must stay hidden | VLESS + XHTTP or WebSocket + TLS behind a CDN | Yes | Yes | WebSocket, HTTPUpgrade, gRPC |
| Several services on port 443 | VLESS or Trojan + TLS with [fallback](../security/fallback.md) | Yes | Yes | No |
| Between two of your own servers | VLESS + REALITY, or [reverse tunnel](../security/reverse.md) | No | Yes | No reverse tunnel |

## REALITY

REALITY needs no domain or certificate of your own. To anyone who probes the server, it shows the real certificate of another website.

- **Target** (`dest`) must be a site outside the filtered network that supports TLS 1.3 and HTTP/2. A site hosted near your server, in the same data centre or country, attracts less attention.
- **Server names** must be names that the target's certificate really covers.
- Set the flow to `xtls-rprx-vision` for each user. It works only on TCP (RAW) with TLS or REALITY.
- Use port `443`. A famous website on port `8443` looks odd.
- Do not put REALITY behind a CDN. A CDN ends the TLS connection itself, so the two do not combine.

Both panels generate the key pair and short IDs for you.

!!! warning "Unknown visitors are forwarded to the target"
    With REALITY, connections that fail authentication are passed to the target site. If the target is behind a CDN such as Cloudflare, strangers can use your server as a free relay to that CDN. Choose a target that is not on a shared CDN.

## Hysteria2

Hysteria2 runs over QUIC (UDP) and copes well with packet loss.

- Open the port for **UDP** in the firewall, not only TCP.
- Some networks slow down or block all UDP. Always give users a TCP protocol as well.
- Ask users to enter their real line speed. A speed that is too high causes loss and makes the connection worse.

## Behind a CDN

A CDN hides the server's address, and users connect to the CDN's IPs.

- Use WebSocket, HTTPUpgrade, gRPC or XHTTP. The HTTP/2 (`h2`) transport is gone from Xray. **XHTTP** replaces it.
- Raw TCP, REALITY and Hysteria2 do not pass through an ordinary CDN proxy.
- On Cloudflare, use one of the proxied HTTPS ports: `443`, `2053`, `2083`, `2087`, `2096` or `8443`.
- Read the CDN's terms. Some providers do not allow this use on free plans.

## VLESS without TLS

VLESS does not encrypt by itself. Recent Xray versions refuse a VLESS outbound to a public address unless it uses TLS, REALITY or **VLESS encryption**. x-ui can generate the matching `decryption` (server) and `encryption` (user) values. VLESS encryption protects the content, but it does not make the traffic look like an ordinary website.

## Old combinations to avoid

- VMess or VLESS over plain TCP or plain WebSocket, without TLS.
- Shadowsocks with old non-AEAD methods. Prefer the `2022-blake3` methods.
- `allowInsecure` on the user's side. Xray has removed it. Use a valid certificate or pin the certificate's fingerprint.
