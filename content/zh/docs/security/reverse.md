---
title: 反向隧道
description: 由境外服务器连接本地服务器，使用当前的 VLESS 反向代理方式
---

# 反向隧道

在普通代理链中，本地服务器 **B** 连接境外服务器 **C**。过滤系统经常干扰的正是这个方向。在反向隧道中，**C 连接 B**，用户的流量经由这条连接返回。

<div class="flow"><span>用户 A</span><span>本地服务器 B</span><span>境外服务器 C</span><span>互联网</span></div>

- **C** 发起并维持到 **B** 的连接。
- 用户连接 **B**，B 通过这条已建立的连接把流量发给 C。
- **C** 无需开放任何端口，即使从境内访问不到 C 的 IP，它通常仍能工作。
- 如果网络在两个方向上都被切断，这种方式同样失效。

!!! danger "旧方式已移除"
    早期教程（包括本页旧版）使用带 `portals` 和 `bridges` 的 `reverse`。当前的 Xray 无法用这种配置启动。它已被 **VLESS 反向代理**取代，后者也更简单。

## 工作原理

`reverse` 一词出现在两处：

| 服务器 | 位置 | 效果 |
| --- | --- | --- |
| B（本地） | VLESS 入站的某个**客户端**上 | B 上出现一个使用该标签的新**出站** |
| C（境外） | 某个 VLESS **出站**上 | C 连接 B，C 上出现一个使用该标签的新**入站** |

带 `reverse` 的客户端仅用于隧道，不要交给用户使用。

## 在 x-ui 中配置

两台服务器都需要安装 x-ui。

### 服务器 B（本地）

1. 为隧道创建一个 VLESS 入站，例如端口 `8443`，使用 **REALITY**。
2. 在其中创建一个 flow 为 `xtls-rprx-vision` 的客户端，在**反向标签**中填写 `reverse-out`。
3. 复制该客户端的链接。
4. 像平常一样创建用户入站，例如端口 `443`。
5. 在**路由**中添加规则：入站标签 = 用户入站，出站 = `reverse-out`。
6. 让 `direct` 或 `blocked` 保持为第一个出站，否则未匹配的流量可能进入隧道。

### 服务器 C（境外）

1. **出站列表 → 添加出站**，粘贴来自 B 的链接。
2. 在**反向标签**中填写 `reverse-in`。
3. 再添加一个出站：协议 `freedom`，标签 `tunnel-exit`。开启 **Final Rules** 并添加一条规则：动作 `allow`，网络 `tcp,udp`，地址 `!geoip:private`。
4. 在**路由**中添加规则：入站标签 = `reverse-in`，出站 = `tunnel-exit`。
5. 保存并重启 Xray。

!!! warning "不要跳过第 3 步"
    对来自反向隧道的流量，Xray 的 `freedom` 出站会阻止**所有**目标，除非有规则放行。缺少这条规则时隧道能连通，但任何网站都打不开。

C 会自行连接 B。两端的标签不必相同。

## 对应的 Xray 配置

=== "服务器 B（本地）"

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

=== "服务器 C（境外）"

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

C 上的 `finalRules` 部分向隧道开放公网，但不开放 C 的内部网络。更新的 Xray 版本将这一部分称为 `firewall`。

## 本地网站

在 B 上的用户规则**上方**放一条规则，将本地网站发往 `direct`。这样它们不必绕道境外再回来。

## 如果无法使用

| 检查项 | 方法 |
| --- | --- |
| B 的隧道端口已开放 | 在 C 上执行：`nc -vz ADDRESS_OF_B 8443` |
| 连接已建立 | 在 C 上：`ss -tn 'dport = :8443'` 应显示 `ESTAB` |
| 版本 | 更新两台服务器。旧版本没有 VLESS 反向代理 |
| 用户规则 | 在 B 上，它必须指向客户端的反向标签 |
| 隧道已连通但打不开任何网站 | 在 C 上检查 **Final Rules**。日志中出现 `target blocked by a finalrule` 说明缺少该规则。然后检查 `reverse-in` 的规则 |
| 刚重启后失败 | 等待约十秒，直到 C 连接上 |

如需多条隧道，给 B 上的客户端设置**相同**的标签。Xray 会使用任一可用的连接，当某台服务器故障时由另一台接替。

更多示例：[Xray 文档中的 VLESS 反向代理](https://xtls.github.io/en/document/level-2/vless_reverse.html)。
