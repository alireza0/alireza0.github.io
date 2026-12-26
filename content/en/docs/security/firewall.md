---
title: Firewall
description: Open only the ports you need, and keep probes away
---

# Firewall

## Why it matters

To recognise proxy servers, bots connect to them, imitate proxy protocols and study the answers. This is called active probing. Many of the probes seen in Iran come from the addresses of the Telecommunication Infrastructure Company (AS49666), but others come from elsewhere. Blocking addresses therefore helps, but it does not replace [REALITY](../general/protocols.md#reality) or [fallback](fallback.md), which answer a probe like a real website.

!!! danger "Do not lock yourself out"
    Allow SSH before you turn on a firewall. Keep a second SSH window open, and know how to reach your provider's console.

## The basics with ufw

Open SSH, the panel, the subscription and your inbounds, and nothing else. Change the numbers to your own.

```bash
apt install -y ufw
ufw allow 22/tcp comment 'SSH'
ufw allow 20530/tcp comment 'panel'
ufw allow 2096/tcp comment 'subscription'
ufw allow 443/tcp comment 'VLESS'
ufw allow 8443/udp comment 'Hysteria2'
ufw default deny incoming
ufw enable
ufw status numbered
```

In x-ui, menu item **20** does the same. Hysteria2, TUIC and WireGuard need **udp**.

!!! note "Docker"
    Ports published with `ports:` in Docker pass around ufw. Use `network_mode: host`, or limit the port in the provider's firewall.

## Situations worth handling

### Between a local and a foreign server

When users connect to a local server and it forwards to the foreign one, only the local server should reach the foreign server's service ports. Here `a.b.c.d` is the local server:

```bash
ufw delete allow 443/tcp
ufw allow from a.b.c.d to any port 443 proto tcp
```

The same with `iptables`, when you do not use ufw:

```bash
iptables -A INPUT ! -s a.b.c.d -p tcp --dport 443 -j DROP
apt install -y iptables-persistent
netfilter-persistent save
```

If the server has IPv6, close the port there too with `ip6tables`. ufw does both.

### With a reverse tunnel

In a [reverse tunnel](reverse.md) the foreign server makes the connection. It needs no open inbound at all, only SSH.

### Behind a CDN

Allow port `443` only from the CDN's addresses. Then nobody can find the server by scanning IPs. Cloudflare publishes its list at [cloudflare.com/ips](https://www.cloudflare.com/ips/):

```bash
for ip in $(curl -fsS https://www.cloudflare.com/ips-v4) $(curl -fsS https://www.cloudflare.com/ips-v6); do
  ufw allow from "$ip" to any port 443 proto tcp
done
```

Then delete the general rule for `443`. Repeat this when the list changes.

### All users on one provider

If all your users come from one internet provider, you can allow only that provider's address ranges.

### By country

You can allow the inbounds only from your users' country, and the panel only from outside it. You then open the panel through a VPN, and local probes cannot see it.

A country's list has thousands of ranges. Do not add them one by one. Use one of these:

- **The provider's firewall:** many cloud providers have a country rule. It uses none of your server's power.
- **nftables with a set:** a set with thousands of ranges is fast.

```bash
#!/bin/bash
# Allow port 443 only from Iran. Other ports are not touched.
set -euo pipefail
list=$(curl -fsS https://www.ipdeny.com/ipblocks/data/aggregated/ir-aggregated.zone | paste -sd, -)
[ -n "$list" ]

nft -f - <<EOF
table inet country
delete table inet country
table inet country {
  set ir4 {
    type ipv4_addr
    flags interval
    elements = { $list }
  }
  chain input {
    type filter hook input priority -10; policy accept;
    ct state established,related accept
    tcp dport 443 ip saddr != @ir4 drop
    tcp dport 443 meta nfproto ipv6 drop
  }
}
EOF
```

To remove it: `nft delete table inet country`. The table is gone after a restart, so run the script at boot if you want to keep it. Country lists are never exact, and some users may be left out.

## Blocking probe addresses

The current ranges of AS49666 are here:

1. [bgp.he.net report](https://bgp.he.net/AS49666#_prefixes)
2. [RIPE NCC query](https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS49666)

!!! warning
    Traffic between a local server and a foreign one may use addresses from these ranges. Test the connection of your own servers after blocking.

## Check from outside

From another computer:

```bash
nmap -Pn -p 1-65535 SERVER_IP
```

Only the ports you opened should be listed. Port scanning can break a network's rules, so scan only your own server.
