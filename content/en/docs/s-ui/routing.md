---
title: Outbounds and routing
description: Outbounds, endpoints, rules, rule-sets and DNS in s-ui
---

# Outbounds and routing

## Outbounds

An outbound is a way out of the server. A new panel has `direct`. To add another server, open **Outbounds**, press **Add**, and fill in the form or paste a share link. **Test** shows the delay.

Two special types group other outbounds:

- **Selector:** you choose one of them.
- **URLTest:** the core tests them and uses the fastest one.

The **default outbound** for traffic without a rule is on the **Rules** page, under **Routing**. If it is not set, sing-box uses the first outbound in the list.

## Endpoints and WARP

WireGuard, WARP, Tailscale, OpenVPN and OpenConnect are on the **Endpoints** page. An endpoint can be used in rules like an outbound. **Import** on that page reads a WireGuard `.conf`, an OpenVPN `.ovpn` or sing-box JSON.

To get a second address for sites that refuse your server's IP, add a **WARP** endpoint and send those sites to its tag with a rule.

## Rules

![Reordering rules](../img/s-ui-drag-drop-rules.png){ .shot }

Rules are checked from top to bottom. A new panel starts with these:

| Rule | Why |
| --- | --- |
| Sniff | Finds the site's name, so that domain rules can work |
| DNS | Sends DNS requests to the core's own DNS |
| Resolve | Turns the name into an IP, so that IP rules can work |
| Block private | Rejects private and CGNAT addresses, to stop users from reaching the server's internal network |

Keep these at the top. Put your own rules after them. Changing a rule does not disconnect users.

### Example: block ads and Iranian sites

1. **Rules → Preset Rulesets**: choose **Site-Ads**, **Site-Iran** and **IP-Iran**. They are added with the tags `geosite-ads`, `geosite-ir` and `geoip-ir`.
2. Press **Add Rule**, choose these rule-sets, and set the action to **Reject**.
3. Move the rule below the default ones and save.

Whether you should block Iranian sites is explained in [Routing for safety](../security/routing.md).

### Example: send some sites through another outbound

1. Add the outbound or the WARP endpoint.
2. Add a rule with the **Domain Suffixes** condition, for example `openai.com`, or with a rule-set.
3. Set the action to **Route** and choose the outbound.

### Importing

**Import** accepts a JSON file or text with `rules` and `rule_set`, or a list of rule-set addresses. **Merge** adds to the current rules. **Replace** deletes the current rules first.

## DNS

![DNS page](../img/s-ui-dns.png){ .shot }

A new panel has two servers: `local` (the system's DNS) and `public` (DoH to `1.1.1.1`). `public` is the final one.

- To use a filtering DNS, add a server and make it **Final**.
- To resolve some sites elsewhere, add a DNS rule with a rule-set and choose the server.
- Do not delete `local` before you choose another **Default DNS Resolver** on the **Rules** page. The core needs it to find the addresses of outbound servers.

## If a save is refused

The panel tests the new configuration before saving. When sing-box cannot start with it, nothing changes and the message names the wrong part. The usual reasons are a tag that does not exist, a rule-set that was deleted but is still used, or a port that is already taken.
