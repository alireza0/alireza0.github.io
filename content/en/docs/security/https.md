---
title: Connecting to the panel
description: Open the panel safely with a certificate, nginx or an SSH tunnel
---

# Connecting to the panel

Without HTTPS, everyone on the way can read what you send to the panel, including the password and the users' keys. Secure the connection **before** you enter anything sensitive.

| Method | Needs a domain | When |
| --- | --- | --- |
| [SSH tunnel](#ssh-tunnel) | No | First login, or when only you use the panel. The safest |
| [Certificate in the panel](#certificate-in-the-panel) | Yes | The usual method |
| [nginx in front of the panel](#nginx-in-front-of-the-panel) | Yes | When nginx already runs on the server |
| [CDN](#cdn) | Yes | When the panel must not show the server's IP |

## SSH tunnel

Run this on **your own computer**. Replace the port with the panel's port.

```bash
ssh -N -L 8000:127.0.0.1:54321 root@SERVER_IP
```

While it runs, open `http://127.0.0.1:8000/` followed by the panel's path. The traffic travels inside SSH.

You can then close the panel to the internet: set its listen address to `127.0.0.1` in the settings and restart. After that it opens only through the tunnel.

If the panel already has a certificate, open `https://127.0.0.1:8000/` instead. The browser warns that the name does not match, which is expected here. If a **Domain** is set in the panel, this method does not work until you clear it.

## Certificate in the panel

1. Point the domain at the server, and open port `80`.
2. Get the certificate from the script's menu:

    === "x-ui"

        `x-ui` → **18** → **1**. Then **18** → **5** sets the paths for the panel.

    === "s-ui"

        `s-ui` → **19** → **1**. Then:

        ```bash
        /usr/local/s-ui/sui setting \
          -certFile /root/cert/example.com/fullchain.pem \
          -keyFile /root/cert/example.com/privkey.pem
        ```

3. Restart the panel and open it with `https://DOMAIN:PORT/PATH/`.

If port `80` is not available or the domain is behind Cloudflare, use the Cloudflare item: **19** in x-ui, **20** in s-ui. For s-ui, make an API token with only the `Zone:DNS:Edit` permission. x-ui asks for the account's Global API Key.

The certificate renews itself. For the ordinary method, port `80` must also be open at renewal time.

!!! note "Certificates are public"
    Every certificate's name appears in public logs. Do not choose a name such as `panel` or `vpn`.

## nginx in front of the panel

The panel listens on `127.0.0.1` without a certificate, and nginx handles HTTPS. This example is for x-ui on port `54321` with the path `/abc123/`:

```nginx
server {
    listen 443 ssl;
    server_name example.com;

    ssl_certificate     /etc/letsencrypt/live/example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/example.com/privkey.pem;

    location /abc123/ {
        proxy_pass http://127.0.0.1:54321;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        client_max_body_size 100m;
    }

    location / {
        root /var/www/html;
    }
}
```

- The path in nginx and in the panel must be the same.
- `client_max_body_size` is for restoring a large backup.
- For s-ui, use port `2095` and its path. In the panel, enter the public address in **Panel URI**. If nginx runs on another machine, add its IP to **Trusted Proxies**.
- The subscription service needs its own `location`, for example to port `2096`. Then enter its public address in the subscription settings.

## CDN

With Cloudflare's proxy turned on, the panel's port must be one that [the CDN accepts](../general/protocols.md#behind-a-cdn), and the SSL mode must be **Full (strict)**. The CDN's company can then see the panel's traffic. An SSH tunnel has no such problem.

## After it works

- Change the default port, path and login.
- Close the panel's port for everyone except yourself in the [firewall](firewall.md), if your IP is fixed.
- Set a session duration, and sign out on shared computers.
