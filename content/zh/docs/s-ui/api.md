---
title: API
description: s-ui 令牌 API 及可运行的示例
---

# API

`apiv2` 下的 API 专为脚本设计，使用令牌而非登录。

## 令牌

1. 打开**管理员**，然后打开 **API 令牌**。
2. 创建令牌并设置有效天数。
3. 复制它。令牌只显示一次。

令牌拥有其管理员的全部权限，请像密码一样保管。

```bash
SUI='https://example.com:2095/app/apiv2'
TOKEN='your-token'

curl -s -H "Token: $TOKEN" "$SUI/clients"
```

所有响应都是如下格式。**出错时 HTTP 状态码也是 200**，因此请检查 `success`。

```json
{ "success": true, "msg": "", "obj": null }
```

## 读取

| 路径 | 结果 |
| --- | --- |
| `clients`、`inbounds` | 全部，或用 `?id=7` 获取单个。客户端完整列表不含 `config` 和 `links` |
| `outbounds`、`endpoints`、`services`、`tls` | 该类型的所有对象 |
| `rules`、`dnsservers`、`dnsrules` | 路由规则、DNS 服务器和 DNS 规则 |
| `config`、`settings` | 内核基础配置、面板设置 |
| `onlines` | 当前在线情况 |
| `sessions?resource=user&tag=ali` | 某客户端的活动连接 |
| `stats?resource=user&tag=ali&limit=100` | 最近 `limit` 小时的流量历史 |
| `status?r=cpu,mem,net,sys,sbd` | 服务器和内核状态 |
| `logs?c=50&l=warning` | 日志的最后若干行 |
| `changes?k=clients&c=20` | 变更日志 |
| `keypairs?k=reality` | 生成新密钥。也支持 `tls`、`ech`、`wireguard` 等 |
| `checkOutbound?tag=germany` | 测试某个出站 |
| `getdb?exclude=stats,changes` | 数据库文件 |

## 写入

所有写入都通过 `POST save` 和三个字段完成：

| 字段 | 值 |
| --- | --- |
| `object` | `clients`、`tls`、`inbounds`、`outbounds`、`endpoints`、`services`、`rules`、`dnsservers`、`dnsrules`、`config` 或 `settings` |
| `action` | `new`、`edit` 或 `del`。`clients` 还支持 `addbulk`、`editbulk` 和 `delbulk`；`rules` 和 `dnsrules` 还支持 `addbulk`、`replace` 和 `sort`。`settings` 使用 `set` |
| `data` | JSON |

### 添加客户端

流量单位为字节，到期时间为 Unix 秒。`0` 表示无限。

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  --data-urlencode 'object=clients' \
  --data-urlencode 'action=new' \
  --data-urlencode 'data={"enable":true,"name":"ali-7f3k","inbounds":[1,2],"links":[],"volume":53687091200,"expiry":0,"config":{"vless":{"name":"ali-7f3k","uuid":"b831381d-6324-4d53-ad4f-8cda48b30811","flow":"xtls-rprx-vision"}}}'
```

`links` 是必填项，即使为空。`config` 需要为客户端使用的每种协议提供对应部分。

编辑时，先读取对象（用 `?id=7` 读取客户端），修改后用 `action=edit` 发送**整个对象**。

### 删除

`data` 的形式取决于对象类型：

| 对象 | `data` | 示例 |
| --- | --- | --- |
| `clients`、`tls` | 编号 | `data=7` |
| `inbounds`、`outbounds`、`endpoints`、`services`、`dnsservers` | 标签，以 JSON 字符串表示 | `data="vless-in"` |
| `rules`、`dnsrules` | 编号 | `data=3` |

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  -d 'object=clients' -d 'action=del' -d 'data=7'

curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  -d 'object=inbounds' -d 'action=del' --data-urlencode 'data="vless-in"'
```

### 规则与 DNS

自 1.7.0 起，每条规则都是独立的对象。包含 `route.rules`、`dns.servers` 或 `dns.rules` 的 `config` 会被拒绝。

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  --data-urlencode 'object=rules' \
  --data-urlencode 'action=new' \
  --data-urlencode 'data={"name":"block-smtp","rule":{"port":[25],"action":"reject"}}'
```

### 设置项

值始终是字符串，只需发送要修改的项。

```bash
curl -s -X POST -H "Token: $TOKEN" "$SUI/save" \
  --data-urlencode 'object=settings' \
  --data-urlencode 'action=set' \
  --data-urlencode 'data={"subUpdates":"6","subShowInfo":"true"}'
```

## 其他操作

| 路径（POST） | 参数 | 用途 |
| --- | --- | --- |
| `restartSb` | – | 重启内核 |
| `restartApp` | – | 重启面板。连接可能中断 |
| `maintenance` | `enable=true` 或 `false` | 让内核保持停止，或启动它 |
| `closeSessions` | `u=ali` | 断开某客户端 |
| `resetTraffic` | – | 重置**所有**客户端的用量 |
| `linkConvert` | `link=vless://…` | 将链接转换为出站 |
| `subConvert` | `link=https://…` | 读取订阅链接中的出站 |
| `delChanges` | – | 删除全部变更日志 |
| `importdb` | `db`（文件） | **替换**数据库 |

## 实用脚本

流量已用完的客户端：

```bash
curl -s -H "Token: $TOKEN" "$SUI/clients" \
  | jq -r '.obj.clients[] | select(.volume > 0 and (.up + .down) >= .volume) | .name'
```

每晚备份：

```bash
curl -fsS -H "Token: $TOKEN" "$SUI/getdb?exclude=stats,changes" -o "s-ui-$(date +%F).db"
```
