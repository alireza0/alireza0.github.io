---
title: Security notes
description: How to keep the server from being detected and blocked
---

# Security notes

Two things threaten a proxy server: someone gets into the panel, or the filtering system recognises the server and blocks its IP. The pages of this section cover both.

<div class="cards" markdown="span">
<a href="https/"><span>:material-shield-lock:</span><strong>Connecting to the panel</strong><span>Certificate, nginx and SSH tunnel</span></a>
<a href="firewall/"><span>:material-wall:</span><strong>Firewall</strong><span>Open only what is needed, and block probes</span></a>
<a href="fallback/"><span>:material-swap-horizontal:</span><strong>Fallback</strong><span>Several services and a real website on port 443</span></a>
<a href="chains/"><span>:material-link-variant:</span><strong>Proxy chains</strong><span>CDN, relay server and several cores</span></a>
<a href="reverse/"><span>:material-source-branch:</span><strong>Reverse tunnel</strong><span>The foreign server connects to the local one</span></a>
<a href="routing/"><span>:material-routes:</span><strong>Routing for safety</strong><span>What the server should not send out</span></a>
</div>

## Checklist

- [ ] The panel opens only with HTTPS or through an SSH tunnel
- [ ] The panel's port and path are not the defaults, and the password is long and unique
- [ ] SSH accepts only keys
- [ ] The firewall allows only the ports you use
- [ ] No inbound works without TLS, REALITY or encryption
- [ ] Private addresses and BitTorrent are blocked in the routing rules
- [ ] The subscription path and IDs are hard to guess
- [ ] There is a recent backup outside the server
- [ ] The panel and core are up to date
