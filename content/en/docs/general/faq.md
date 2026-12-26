---
title: FAQ
description: Common problems and how to find the cause
---

# FAQ

## The panel does not open

1. Check that it is running: `x-ui status` or `s-ui status`.
2. Check the address. The port and path must both be right, including the last `/`. For x-ui run `x-ui settings`. For s-ui run `/usr/local/s-ui/sui uri`.
3. Check `http` against `https`. Once a certificate is set, the panel answers only on `https`.
4. Check the firewall, both on the server and at the provider.
5. Read the log: `x-ui log` or `s-ui log`.

If a wrong certificate path locks you out, see [x-ui](../x-ui/backup.md#a-wrong-certificate-locked-you-out) or [s-ui](../s-ui/backup.md#a-wrong-certificate-locked-you-out).

## I forgot the username or password

x-ui: `x-ui`, then **5**. s-ui: `s-ui`, then **6**, or:

=== "x-ui"

    ```bash
    /usr/local/x-ui/x-ui setting -username NEW_USER -password 'NEW_PASSWORD'
    systemctl restart x-ui
    ```

=== "s-ui"

    ```bash
    /usr/local/s-ui/sui admin -username NEW_USER -password 'NEW_PASSWORD'
    systemctl restart s-ui
    ```

## The user connects, but no site opens

- Look at the core's state on the first page of the panel. If it has stopped, the log says why.
- Check the user's volume and expiry date.
- Check the server's clock (`timedatectl`), especially for VMess.
- Check that the server itself reaches the internet: `curl -I https://www.google.com`.
- Look for a routing rule that blocks the destination.
- With REALITY, check the public key, short ID and server name on both sides. Refreshing the subscription usually fixes it.

## It works on one operator and not on another

Filtering differs between operators. Try, in this order: another protocol (TCP instead of UDP or the reverse), another port, another server name for REALITY, a CDN, and finally a [tunnel through a local server](../security/chains.md).

## The server's IP is blocked

- Put the service behind a CDN, if you have a domain.
- Use a [reverse tunnel](../security/reverse.md), in which the foreign server makes the connection.
- Change the IP, but first remove the cause. Read the [security notes](../security/index.md), or the new address will be blocked too.

## The speed is low

- Turn on [BBR](server.md#4-turn-on-bbr).
- Test the server's own speed. In x-ui this is menu item **23**.
- Try Hysteria2 if packets are being lost.
- Turn off Mux for Vision, and try with and without it for WebSocket.

## The used traffic differs from the provider's

The provider counts both directions, and it also counts system updates, the panel and tunnel overhead. On a relay server each byte comes in once and goes out once. A provider's figure that is about twice the panel's is normal.

## Can I move from x-ui to s-ui?

There is no direct converter. The databases and the core configuration are different. Install both on different ports, create the users in the new one, and move people gradually with a new subscription link.
