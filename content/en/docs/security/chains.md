---
title: Proxy chains
description: Put a CDN, a relay or a second core between the user and the main server
---

# Proxy chains

When users connect straight to the main server, its IP is exposed to the filtering system. With something in between, the main server stays hidden, and if the front part is blocked, you replace only that.

| Method | Hides the IP | Needs | Difficulty |
| --- | --- | --- | --- |
| [CDN](#1-cdn) | Yes | A domain | Easy |
| [nginx or HAProxy](#2-a-web-proxy-on-a-local-server) | Yes | A local server | Medium |
| [Port forwarding](#3-port-forwarding-with-iptables) | Yes | A local server | Easy |
| [Tunnel inbound](#4-tunnel-inbound-dokodemo-door) | Yes | A local server with x-ui | Easy |
| [Chain of cores](#5-a-chain-of-cores) | Yes | A local server with a panel | Medium |
| [Reverse tunnel](reverse.md) | Yes | A local server with x-ui | Harder |

!!! warning "About local servers"
    The buyer of a local server can be identified, the data centre has its own rules, and the server itself sees the users' addresses. All users reach the foreign server from one IP, so an IP limit there no longer works.

## 1. CDN

<div class="flow"><span>User</span><span>CDN</span><span>Main server</span><span>Internet</span></div>

The user connects to the CDN's IP, and the CDN passes the traffic to your server.

- **Advantages:** simple, with free plans, and the server's IP stays hidden.
- **Drawbacks:** some CDN IPs are blocked or slow, only some ports are allowed, and the CDN can see traffic that has no encryption of its own.
- **Transports:** WebSocket, HTTPUpgrade, gRPC and XHTTP.

See [the protocol page](../general/protocols.md#behind-a-cdn) for the setup, and allow [only the CDN's addresses](firewall.md#behind-a-cdn) in the firewall.

## 2. A web proxy on a local server

<div class="flow"><span>User</span><span>nginx on the local server</span><span>Main server</span><span>Internet</span></div>

nginx passes the raw traffic on without opening it. TLS and REALITY work without any change:

```nginx title="/etc/nginx/nginx.conf, outside the http block"
stream {
    server {
        listen 443;
        proxy_pass a.b.c.d:443;
    }
}
```

On Debian and Ubuntu this needs `apt install libnginx-mod-stream`.

## 3. Port forwarding with iptables

<div class="flow"><span>User</span><span>Local server<br><small>iptables</small></span><span>Main server</span><span>Internet</span></div>

This forwards port `443` for TCP and UDP to the main server `a.b.c.d`. SSH and the other ports of the local server stay as they are.

```bash
echo 'net.ipv4.ip_forward = 1' > /etc/sysctl.d/99-forward.conf
sysctl --system

iptables -t nat -A PREROUTING -p tcp --dport 443 -j DNAT --to-destination a.b.c.d:443
iptables -t nat -A PREROUTING -p udp --dport 443 -j DNAT --to-destination a.b.c.d:443
iptables -t nat -A POSTROUTING -d a.b.c.d -j MASQUERADE
iptables -I FORWARD -d a.b.c.d -j ACCEPT
iptables -I FORWARD -s a.b.c.d -j ACCEPT
```

1. The first part lets the kernel forward packets.
2. The `PREROUTING` lines change the destination.
3. `MASQUERADE` makes the answers come back through the local server. Without it the connection does not work.

To keep the rules after a restart:

```bash
apt install -y iptables-persistent
netfilter-persistent save
```

- **Advantages:** very light, works with every protocol, and you can change the main server with one line.
- **Drawbacks:** the traffic keeps its original form, so the filtering system sees the same pattern on the way out.

## 4. Tunnel inbound (dokodemo-door)

This does the same thing inside Xray, so you can manage it in x-ui and use its traffic counters and routing rules. Xray now calls the protocol `tunnel`. The old name `dokodemo-door` still works, and x-ui shows that one.

On the **local** server, create an inbound in x-ui:

| Field | Value |
| --- | --- |
| Protocol | `dokodemo-door` |
| Port | `8443` |
| Target Address | `a.b.c.d` |
| Destination Port | `8443` |
| Network | `tcp,udp` |

The same in Xray's configuration:

```json title="Local server"
{
  "inbounds": [
    {
      "tag": "to-main",
      "port": 8443,
      "protocol": "tunnel",
      "settings": {
        "rewriteAddress": "a.b.c.d",
        "rewritePort": 8443,
        "allowedNetwork": "tcp,udp"
      }
    }
  ],
  "outbounds": [{ "protocol": "freedom", "tag": "direct" }]
}
```

Users keep the main server's config and change only the address to the local server's. Use **External Proxy** in the main server's inbound, and the subscription will do this for them.

!!! note
    If the local server blocks private addresses or some countries in its routing rules, make sure the main server's IP is not among them.

## 5. A chain of cores

<div class="flow"><span>User<br><small>outbound</small></span><span>Local server<br><small>inbound → rules → outbound</small></span><span>Main server<br><small>inbound → outbound</small></span><span>Internet</span></div>

Every core has two sides. An **inbound** receives traffic, and an **outbound** sends it on. Connect the outbound of one server to the inbound of the next, and you have a chain. Users belong to the local server. Between the two servers you can use a different protocol, which changes the pattern of the traffic. The routing rules can send local sites out directly from the local server.

In both panels:

1. On the **main** server, create an inbound such as VLESS + REALITY with one client, and copy its link.
2. On the **local** server, open **Outbounds**, press **Add**, and paste the link. Use the tag `next`.
3. Test the outbound.
4. Add a rule on the local server that sends the users' inbound to `next`.
5. Put a rule for local sites with the outbound `direct` **above** it.

The outbound in Xray's configuration:

```json title="Local server"
{
  "outbounds": [
    { "protocol": "freedom", "tag": "direct" },
    {
      "tag": "next",
      "protocol": "vless",
      "settings": {
        "address": "a.b.c.d",
        "port": 443,
        "id": "b831381d-6324-4d53-ad4f-8cda48b30811",
        "encryption": "none",
        "flow": "xtls-rprx-vision"
      },
      "streamSettings": {
        "network": "raw",
        "security": "reality",
        "realitySettings": {
          "serverName": "www.example.com",
          "fingerprint": "chrome",
          "publicKey": "PUBLIC_KEY",
          "shortId": "SHORT_ID"
        }
      }
    }
  ]
}
```

!!! warning "No more VLESS without encryption"
    Older guides set `security` to `none` between the two servers. Recent Xray versions refuse this for public addresses. Use REALITY, TLS or VLESS encryption.

On the main server, allow [only the local server's IP](firewall.md#between-a-local-and-a-foreign-server).

If the connection between the two servers is cut from the local side, try the [reverse tunnel](reverse.md).
