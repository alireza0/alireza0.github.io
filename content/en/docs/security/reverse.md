---
title: Reverse tunnel
description: The foreign server connects to the local one, with the current VLESS reverse method
---

# Reverse tunnel

In an ordinary chain, the local server **B** connects to the foreign server **C**. Filtering often disturbs exactly this direction. In a reverse tunnel, **C connects to B**, and the users' traffic goes back through that connection.

<div class="flow"><span>User A</span><span>Local server B</span><span>Foreign server C</span><span>Internet</span></div>

- **C** opens and maintains the connection to **B**.
- Users connect to **B**, and B sends their traffic to C through the open connection.
- **C** needs no open port, and it often works even when C's IP is blocked from inside.
- If the network is cut in both directions, this stops working too.

!!! danger "The old method is gone"
    Earlier guides, including the old version of this page, used `reverse` with `portals` and `bridges`. Current Xray does not start with that configuration. It is replaced by **VLESS reverse**, which is also simpler.

## How it works

The word `reverse` appears in two places:

| Server | Where | Effect |
| --- | --- | --- |
| B (local) | On a **client** of a VLESS inbound | A new **outbound** with this tag appears on B |
| C (foreign) | On a VLESS **outbound** | C connects to B, and a new **inbound** with this tag appears on C |

A client with `reverse` is only for the tunnel. Do not give it to a user.

## Setup in x-ui

You need x-ui on both servers.

### Server B (local)

1. Create a VLESS inbound for the tunnel, for example on port `8443` with **REALITY**.
2. Create a client in it with the flow `xtls-rprx-vision`. Enter `reverse-out` in **Reverse Tag**.
3. Copy this client's link.
4. Create the users' inbound as usual, for example on port `443`.
5. In **Routing**, add a rule: inbound tag = the users' inbound, outbound = `reverse-out`.
6. Leave `direct` or `blocked` as the first outbound. Otherwise unmatched traffic may enter the tunnel.

### Server C (foreign)

1. **Outbounds → Add Outbound**, and paste the link from B.
2. Enter `reverse-in` in **Reverse Tag**.
3. Add another outbound: protocol `freedom`, tag `tunnel-exit`. Turn on **Final Rules** and add one rule: action `allow`, network `tcp,udp`, address `!geoip:private`.
4. In **Routing**, add a rule: inbound tag = `reverse-in`, outbound = `tunnel-exit`.
5. Save and restart Xray.

!!! warning "Do not skip step 3"
    For traffic from a reverse tunnel, Xray's `freedom` outbound blocks **every** destination unless a rule allows it. Without this rule the tunnel connects, but no site opens.

C connects to B by itself. The tags on the two sides do not have to be the same.

## The same in Xray's configuration

=== "Server B (local)"

    ```json
    {
      "inbounds": [
        {
          "tag": "tunnel-in",
          "port": 8443,
          "protocol": "vless",
          "settings": {
            "clients": [
              {
                "id": "ac04551d-6ebf-4685-86e2-17c12491f7f4",
                "flow": "xtls-rprx-vision",
                "reverse": { "tag": "reverse-out" }
              }
            ],
            "decryption": "none"
          },
          "streamSettings": {
            "network": "raw",
            "security": "reality",
            "realitySettings": {
              "target": "www.example.com:443",
              "serverNames": ["www.example.com"],
              "privateKey": "PRIVATE_KEY",
              "shortIds": ["SHORT_ID"]
            }
          }
        },
        {
          "tag": "users-in",
          "port": 443,
          "protocol": "vless",
          "settings": {
            "clients": [
              { "id": "e8758aff-d830-4d08-a59e-271df65b995a", "flow": "xtls-rprx-vision" }
            ],
            "decryption": "none"
          },
          "streamSettings": {
            "network": "raw",
            "security": "reality",
            "realitySettings": {
              "target": "www.example.com:443",
              "serverNames": ["www.example.com"],
              "privateKey": "PRIVATE_KEY",
              "shortIds": ["SHORT_ID"]
            }
          }
        }
      ],
      "outbounds": [{ "protocol": "freedom", "tag": "direct" }],
      "routing": {
        "rules": [
          { "inboundTag": ["users-in"], "outboundTag": "reverse-out" }
        ]
      }
    }
    ```

=== "Server C (foreign)"

    ```json
    {
      "outbounds": [
        { "protocol": "freedom", "tag": "direct" },
        {
          "protocol": "freedom",
          "tag": "tunnel-exit",
          "settings": {
            "finalRules": [
              { "action": "allow", "network": "tcp,udp", "ip": ["!geoip:private"] }
            ]
          }
        },
        {
          "tag": "to-b",
          "protocol": "vless",
          "settings": {
            "address": "ADDRESS_OF_B",
            "port": 8443,
            "id": "ac04551d-6ebf-4685-86e2-17c12491f7f4",
            "encryption": "none",
            "flow": "xtls-rprx-vision",
            "reverse": { "tag": "reverse-in" }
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
      ],
      "routing": {
        "rules": [
          { "inboundTag": ["reverse-in"], "outboundTag": "tunnel-exit" }
        ]
      }
    }
    ```

The `finalRules` part on C opens the public internet to the tunnel, but not C's internal network. Later Xray versions call this part `firewall`.

## Local sites

Put a rule **above** the users' rule on B that sends local sites to `direct`. They then do not travel abroad and back.

## If it does not work

| Check | How |
| --- | --- |
| B's tunnel port is open | From C: `nc -vz ADDRESS_OF_B 8443` |
| The connection is up | On C: `ss -tn 'dport = :8443'` must show `ESTAB` |
| The versions | Update both servers. Old versions do not have VLESS reverse |
| The user's rule | On B, it must point to the client's Reverse Tag |
| Nothing opens, but the tunnel is up | On C, check **Final Rules**. The message `target blocked by a finalrule` in the log means that the rule is missing. Then check the rule for `reverse-in` |
| It fails right after a restart | Wait about ten seconds until C connects |

For several tunnels, give the clients on B the **same** tag. Xray then uses any connection that is up, so another one takes over when one server fails.

More examples: [VLESS reverse in the Xray documentation](https://xtls.github.io/en/document/level-2/vless_reverse.html).
