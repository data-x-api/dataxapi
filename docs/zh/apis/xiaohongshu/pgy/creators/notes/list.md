# 小红书蒲公英博主笔记 API

按蒲公英博主编号取一页这位小红书博主的笔记（蒲公英的“笔记案例”），带蒲公英给的数据：阅读数、点赞数、收藏数、外溢进店人数、是否商业合作和合作品牌、是否带过付费推广流量。可只看合作笔记、跨域合作笔记、图文或视频，按最新、阅读最多或互动最多排，按内容特征或类目筛，阅读数可只算自然流量。每次最多 8 条；$0.0400 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/xiaohongshu/pgy/creators/notes/list`
- 编号：`xiaohongshu.pgy.creators.notes.list`
- 也叫：蒲公英博主作品、博主笔记数据、博主合作笔记、蒲公英笔记案例、小红书博主跨域合作笔记
- 价格：$0.0400 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 8 条, 一页，带翻下一页的游标
- 返回蒲公英博主笔记，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=xiaohongshu.pgy.creators.notes.list&params=%7B%22id%22%3A%225c0017ef6b58b740c92463fb%22%7D)
- 英文名：[Xiaohongshu PGY creator notes API](https://dataxapi.com/apis/xiaohongshu/pgy/creators/notes/list/)

## 能拿到什么

2026-10-12 21:53 UTC 录下的真实返回，这里是前 8 行。

| 字段 | 值 |
| --- | --- |
| type | video |
| published_at | 2026-10-09 16:00 UTC |
| is_sponsored | false |
| is_promoted | false |
| metrics.views | 75 |
| metrics.likes | 5 |
| metrics.favorites | 1 |
| metrics.shop_visits | 0 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | 文本 | 是 | 蒲公英博主编号，24 位十六进制；从蒲公英博主搜索的结果里取。示例：`5c0017ef6b58b740c92463fb`。 |
| `tab` | 文本 |  | 看哪些笔记：all 全部；sponsored 只看合作笔记（页面上的“合作”）；cross_domain 只看跨域合作笔记（页面上的“跨域合作”，带外溢进店人数的那些）。默认 all。取值：`all`（默认）、`sponsored`、`cross_domain`。示例：`sponsored`。 |
| `type` | 文本 |  | 只看图文（image）或视频（video）；不填是两种都要。只能和 tab=all 一起用。取值：`image`、`video`。示例：`video`。 |
| `sort` | 文本 |  | 排序：latest 最新发布在前（默认），most_read 阅读最多在前，most_engaged 互动最多在前。取值：`latest`（默认）、`most_read`、`most_engaged`。示例：`most_read`。 |
| `traffic` | 文本 |  | 阅读数算哪些流量：all 全部流量，含推广流量（默认）；organic 只算自然流量。只改阅读数（实测同一篇 12,462 对 11,428），点赞和收藏不变。取值：`all`（默认）、`organic`。示例：`organic`。 |
| `feature_tag` | 文本 |  | 只看带这个内容特征标签的笔记，照博主详情 ext.feature_tags 里的原话写（如“vlog”）；写错不报错，只会没有结果。示例：`vlog`。 |
| `category` | 文本 |  | 只看这个内容类目的笔记，照博主详情的 categories 或 subcategories 里的原话写（如“家居家装”）；写错不报错，只会没有结果。示例：`美妆`。 |
| `cursor` | 文本 |  | 上一页返回的游标。把上一页的 `page.next_cursor` 原样带上。每翻一页按一次调用收费。 |
| `limit` | 整数 |  | 要多少条，1 到 100。超过一页时服务端替你翻：按 limit ÷ 8 向上取整翻页，最多 10 页，每翻一页按一次调用收费。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

`tab=sponsored` 和 `type` 不能一起带。

`tab=cross_domain` 和 `type` 不能一起带。

## 返回字段

`data.items` 是蒲公英博主笔记对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 笔记编号。 | `compact` | 有 |
| `title` | 文本 | 笔记标题。 | `compact` | 有 |
| `type` | 文本 | 图文还是视频。取值：`image`、`video`。 | `compact` | 有 |
| `published_at` | 时间 | 发布日期（平台只给到日，按北京时间那一天的零点给）。 | `compact` | 有 |
| `cover_url` | 链接 | 封面图地址。 | `standard` | 有 |
| `is_sponsored` | 是否 | 是否商业合作笔记：有合作品牌（brand）的就是。 | `compact` | 有 |
| `brand` | 文本 | 合作的品牌，平台的原话；不是合作笔记则为 null。 | `compact` | 有 |
| `is_promoted` | 是否 | 这篇笔记是否带过付费推广流量（蒲公英标“含推广流量”）。和是不是合作笔记无关：合作笔记可以没有，日常笔记也可以有。 | `compact` | 有 |
| `metrics` | 对象 | 这篇笔记的数字。 | `compact` | 有 |
| `metrics.views` | 整数 | 阅读数。 | `compact` | 有 |
| `metrics.likes` | 整数 | 点赞数。 | `compact` | 有 |
| `metrics.favorites` | 整数 | 收藏数。 | `compact` | 有 |
| `metrics.shop_visits` | 整数 | 外溢进店人数：这篇笔记带到品牌店铺的人数；只有跨域合作笔记才有，别的笔记是 0。 | `standard` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 257 B、`standard` 391 B、`full` 391 B（按 2026-10-12 21:53 UTC 录下的那次返回量的）。

## 翻页

每页 8 条。每页条数由平台决定；带 `limit` 一次请求可以多拿几页，最多 10 页，每翻一页按一次调用收费（$0.04），最多 $0.4。

取下一页时把 `page.next_cursor` 作为 `cursor` 带上；游标有效期 1 小时。最后一页的 `page.has_more` 是 false。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0400，每次调用收一次 |
| 每翻一页 | 按一次调用另收 |
| 参数不合法、出错、超时 | 不收费 |
| 一次调用（一页）最高扣费 | $0.0400 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |
| 带 `limit` 一次多拿几页 | 每页按一次调用收费，最多 10 页：一次请求最多 $0.4；带 `X-Max-Price` 时只翻它够的页数 |

价格读取于 2027-01-02 06:34 UTC，按价目版本 202，2027-01-01 17:10 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 对象不存在时

分不清“没有这位博主”和“这位博主没有笔记”：两种情况都返回空结果，不返回 404。

## 常见报错

所有报错都是同一个结构：`code`、`message`、`charged`、`retry`、`retry_after_seconds`、`param`、`docs_url`。

| 状态码 | 代码 | 含义 | 是否扣费 | 能否重试 |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | 参数不合法 | 未扣费 | 改了再试 |
| 400 | `request_not_served` | 这种参数组合现在取不了 | 未扣费 | 改了再试 |
| 400 | `max_price_exceeded` | 这次调用的最高价超过了你设的上限 | 未扣费 | 改了再试 |
| 400 | `cursor_invalid` | 游标不存在 | 未扣费 | 不能 |
| 400 | `cursor_mismatch` | 游标不是用这个接口和这组参数取得的 | 未扣费 | 改了再试 |
| 401 | `unauthorized` | 没有带凭证，或凭证无效、已停用、已过期 | 未扣费 | 不能 |
| 402 | `insufficient_balance` | 余额不足 | 未扣费 | 改了再试 |
| 402 | `key_budget_exceeded` | 超出这把 Key 的金额上限 | 未扣费 | 改了再试 |
| 402 | `run_budget_exceeded` | 超出这一轮任务的金额或次数上限 | 未扣费 | 不能 |
| 403 | `account_suspended` | 账户已停用 | 未扣费 | 不能 |
| 403 | `forbidden` | 这个凭证不能带这个选项 | 未扣费 | 不能 |
| 403 | `key_scope_denied` | 这把 Key 不能调用这个接口 | 未扣费 | 不能 |
| 404 | `run_not_found` | 没有这个运行编号 | 未扣费 | 不能 |
| 409 | `call_in_progress` | 这个幂等键的调用还在执行，稍后用同一个键再取 | 未扣费 | 只能用同一个幂等键 |
| 409 | `idempotency_conflict` | 这个幂等键已用于另一个请求 | 未扣费 | 改了再试 |
| 410 | `cursor_expired` | 游标已过期，请从第一页重新开始 | 未扣费 | 不能 |
| 410 | `run_expired` | 这一轮任务已到期，不能再发起调用 | 未扣费 | 不能 |
| 429 | `rate_limited` | 请求过快或同时进行的调用过多 | 未扣费 | 能 |
| 429 | `cost_cap_exceeded` | 这个账户今天的额度已用完 | 未扣费 | 能 |
| 429 | `uncharged_cost_limit` | 这个账户今天没取到数据、也没扣费的调用太多，这类接口到明天（UTC）再调 | 未扣费 | 能 |
| 500 | `settlement_unknown` | 这次调用的结算状态未知，请用同一个幂等键或请求号查询 | 待确认：按请求号查询 | 只能用同一个幂等键 |
| 500 | `internal_error` | 服务内部出错 | 未扣费 | 能 |
| 502 | `upstream_failed` | 这次没有取到结果，没有扣费，可以稍后重试 | 未扣费 | 能 |
| 502 | `cursor_unavailable` | 这个游标现在不可用，稍后重试或从第一页重新开始 | 未扣费 | 能 |
| 503 | `upstream_busy` | 现在请求较多，请稍后重试 | 未扣费 | 能 |
| 503 | `capability_paused` | 这个接口已暂停 | 未扣费 | 能 |
| 503 | `overloaded` | 服务繁忙，请稍后重试 | 未扣费 | 能 |
| 504 | `timeout` | 没有在时限内取到数据，可以用同一个幂等键重试 | 未扣费 | 能 |

[全部错误码](https://dataxapi.com/zh/docs/errors/)

## 请求

代码里的 Key 从环境变量读，不把真 Key 写进页面。

### cURL

```bash
curl -G "https://api.dataxapi.com/v1/xiaohongshu/pgy/creators/notes/list" \
  --data-urlencode "id=5c0017ef6b58b740c92463fb" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.xiaohongshu.pgy.creators.notes.list(id="5c0017ef6b58b740c92463fb")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.xiaohongshu.pgy.creators.notes.list({ id: "5c0017ef6b58b740c92463fb" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call xiaohongshu.pgy.creators.notes.list id=5c0017ef6b58b740c92463fb
```

### MCP

```json
{
  "mcpServers": {
    "dataxapi": {
      "type": "http",
      "url": "https://api.dataxapi.com/mcp",
      "headers": {
        "Authorization": "Bearer ${DATAXAPI_API_KEY}"
      }
    }
  }
}
```

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `xiaohongshu.pgy.creators.notes.list`。

## 返回

### 200

取自 2026-10-12 21:53 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 3.5 KB（精简 2.5 KB，完整 3.5 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "bdb3a41f-7fe2-4640-adb7-0452e71839a0",
  "data": {
    "items": [
      {
        "id": "61ee962b00000000afb45a20",
        "title": "周末露营入门指南：一篇讲清楚",
        "type": "video",
        "published_at": "2026-10-09T16:00:00.000Z",
        "cover_url": "https://sns-webpic-qc.xhscdn.com/20261012/f8dcf3e698e1b1893a9f!nd_dft_wlteh_webp_3",
        "is_sponsored": false,
        "brand": null,
        "is_promoted": false,
        "metrics": {
          "views": 75,
          "likes": 5,
          "favorites": 1,
          "shop_visits": 0
        }
      },
      // … 另有 7 条
    ]
  },
  "page": {
    "next_cursor": "c1.91LZucGby4XD8ETXsFWH_WXrXeIvfgCrZJxxMuwx",
    "cursor_expires_at": "2026-10-12T22:53:52.000Z",
    "has_more": true,
    "returned": 8
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.pgy.creators.notes.list",
    "result_status": "complete",
    "fetched_at": "2026-10-12T21:53:52.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.04",
      "currency": "USD",
      "balance_after": "9.96"
    }
  }
}
```

### 空结果

取自 2026-10-12 21:53 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 418 B（精简 418 B，完整 418 B）。

```jsonc
{
  "code": "ok",
  "request_id": "158c1a13-e8b8-40cd-ad0d-c12632ee04c4",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.pgy.creators.notes.list",
    "result_status": "empty",
    "fetched_at": "2026-10-12T21:53:54.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.04",
      "currency": "USD",
      "balance_after": "9.96"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "6bb04556-2c98-4672-b7dc-b7500c95d4c9",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["id is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "a20237a4-3252-4660-8fb0-19cdc4bbf148",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.04",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.04). Top up at top_up_url: $10 at least, about 250 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.04）。到 top_up_url 充值：最低 $10，按这次的价格约够 250 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "b758171d-01f2-4d08-9c93-b5c72dae326b",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/xiaohongshu/pgy/creators/notes/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `xiaohongshu.pgy.creators.notes.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/notes/list.md，然后帮我用 DataXAPI 的接口 xiaohongshu.pgy.creators.notes.list（小红书蒲公英博主笔记）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fxiaohongshu%2Fpgy%2Fcreators%2Fnotes%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20xiaohongshu.pgy.creators.notes.list%EF%BC%88%E5%B0%8F%E7%BA%A2%E4%B9%A6%E8%92%B2%E5%85%AC%E8%8B%B1%E5%8D%9A%E4%B8%BB%E7%AC%94%E8%AE%B0%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fxiaohongshu%2Fpgy%2Fcreators%2Fnotes%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20xiaohongshu.pgy.creators.notes.list%EF%BC%88%E5%B0%8F%E7%BA%A2%E4%B9%A6%E8%92%B2%E5%85%AC%E8%8B%B1%E5%8D%9A%E4%B8%BB%E7%AC%94%E8%AE%B0%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 达人数据的一部分。同一把 Key 还能用：社交媒体、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

同一件事的其他平台：[抖音星图达人作品表现](https://dataxapi.com/zh/apis/douyin/xingtu/creators/videos/list/)

小红书蒲公英的接口：[小红书蒲公英关键词逐日搜索指数](https://dataxapi.com/zh/apis/xiaohongshu/pgy/keywords/history/)、[小红书蒲公英关联词](https://dataxapi.com/zh/apis/xiaohongshu/pgy/keywords/related/)、[小红书蒲公英博主搜索](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/search/)、[小红书蒲公英博主详情](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/get/)、[小红书蒲公英博主粉丝画像](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/audience/get/)、[小红书蒲公英博主数据表现](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/metrics/)、[小红书蒲公英博主笔记](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/notes/list/)、[小红书蒲公英博主粉丝趋势](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/followers/history/)、[小红书蒲公英相似博主](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/related/)、[小红书蒲公英内容广场热门笔记](https://dataxapi.com/zh/apis/xiaohongshu/pgy/notes/trending/)、[小红书蒲公英博主合作成本和数据概览](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/costs/metrics/)、[小红书蒲公英博主粉丝概览](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/followers/metrics/)、[小红书蒲公英博主核心数据趋势](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/costs/history/)、[小红书蒲公英笔记数据](https://dataxapi.com/zh/apis/xiaohongshu/pgy/notes/get/)、[小红书蒲公英内容广场搜索](https://dataxapi.com/zh/apis/xiaohongshu/pgy/posts/search/)、[小红书蒲公英关键词大盘](https://dataxapi.com/zh/apis/xiaohongshu/pgy/keywords/metrics/)、[小红书蒲公英直播买手搜索](https://dataxapi.com/zh/apis/xiaohongshu/pgy/live_creators/search/)

小红书的接口：[小红书图片搜索](https://dataxapi.com/zh/apis/xiaohongshu/images/search/)、[小红书笔记详情](https://dataxapi.com/zh/apis/xiaohongshu/notes/get/)、[小红书评论回复](https://dataxapi.com/zh/apis/xiaohongshu/comments/replies/list/)、[小红书笔记评论](https://dataxapi.com/zh/apis/xiaohongshu/notes/comments/list/)、[小红书笔记搜索](https://dataxapi.com/zh/apis/xiaohongshu/notes/search/)、[小红书话题笔记](https://dataxapi.com/zh/apis/xiaohongshu/topics/notes/list/)、[小红书话题详情](https://dataxapi.com/zh/apis/xiaohongshu/topics/get/)、[小红书热点](https://dataxapi.com/zh/apis/xiaohongshu/trends/list/)、[小红书用户资料](https://dataxapi.com/zh/apis/xiaohongshu/users/get/)、[小红书用户笔记](https://dataxapi.com/zh/apis/xiaohongshu/users/notes/list/)、[小红书用户搜索](https://dataxapi.com/zh/apis/xiaohongshu/users/search/)、[小红书搜索框联想词](https://dataxapi.com/zh/apis/xiaohongshu/keywords/related/)、[小红书视频笔记详情（视频地址和字幕）](https://dataxapi.com/zh/apis/xiaohongshu/videos/get/)、[小红书视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/xiaohongshu/videos/transcript/get/)、[小红书无水印原图和实况图下载地址](https://dataxapi.com/zh/apis/xiaohongshu/notes/media/get/)、[小红书无水印视频下载地址（各档清晰度和字幕）](https://dataxapi.com/zh/apis/xiaohongshu/videos/media/get/)、[小红书点点网页版回答](https://dataxapi.com/zh/apis/xiaohongshu/diandian/get/)、[小红书点点 App 回答](https://dataxapi.com/zh/apis/xiaohongshu/app/diandian/get/)、[小红书点点网页版回答与截图](https://dataxapi.com/zh/apis/xiaohongshu/web/diandian/get/)、[小红书低粉黑马爆文榜](https://dataxapi.com/zh/apis/xiaohongshu/notes/breakout/list/)

小红书商城的接口：[小红书商品详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/get/)、[小红书商品评价](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/reviews/list/)、[小红书商品搜索](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/search/)、[小红书店铺详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/sellers/get/)、[小红书店铺在售商品](https://dataxapi.com/zh/apis/xiaohongshu/shop/sellers/products/list/)

怎么做和常见问题：[小红书蒲公英是什么？通过 API 能拿到哪些博主数据？](https://dataxapi.com/zh/answers/what-is-xiaohongshu-pgy/)、[小红书博主全部笔记怎么导出 Excel（2026）](https://dataxapi.com/zh/answers/export-xiaohongshu-creator-notes-excel/)、[投后怎么批量回收小红书笔记互动数据（2026）](https://dataxapi.com/zh/answers/collect-xiaohongshu-note-metrics-after-campaign/)、[飞书多维表格怎么同步小红书笔记数据（2026）](https://dataxapi.com/zh/answers/xiaohongshu-feishu-base/)、[蒲公英博主怎么批量导出（2026）](https://dataxapi.com/zh/answers/export-xiaohongshu-pgy-creators/)、[小红书蒲公英达人页上的每个数据，API 都能取到吗？逐项对照（2026）](https://dataxapi.com/zh/answers/xiaohongshu-pgy-creator-page-fields/)、[蒲公英笔记的自然流量和推广流量有什么区别？怎么只看自然阅读（2026）](https://dataxapi.com/zh/answers/xiaohongshu-pgy-organic-vs-promoted-reads/)、[怎么只看一个小红书博主的合作笔记（商单）？（2026）](https://dataxapi.com/zh/answers/xiaohongshu-creator-sponsored-notes/)、[小红书合作笔记的结案数据（曝光、阅读、涨粉）怎么用 API 取？（2026）](https://dataxapi.com/zh/answers/xiaohongshu-sponsored-note-campaign-report/)、[小红书博主笔记的流量来自哪里？发现页、搜索、关注占比怎么查（2026）](https://dataxapi.com/zh/answers/xiaohongshu-note-traffic-sources/)、[小红书报备的品牌合作笔记怎么识别？（2026）](https://dataxapi.com/zh/answers/xiaohongshu-sponsored-note-detection/)

相关：[小红书蒲公英的全部接口](https://dataxapi.com/zh/apis/xiaohongshu/pgy/)、[小红书的全部接口](https://dataxapi.com/zh/apis/xiaohongshu/)、[达人数据](https://dataxapi.com/zh/categories/creator/)、[这件事在 2 个平台上的对照](https://dataxapi.com/zh/roles/creators-posts-list/)、[蒲公英博主笔记对象的字段](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)

## 常见问题

### 小红书蒲公英博主笔记 API 多少钱？

$0.0400 一次。一次调用（一页）最高扣费 $0.0400。带 limit 一次请求最多翻 10 页、$0.4。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 8 条。每页条数由平台决定；带 limit 一次请求可以多拿几页，最多 10 页，每翻一页按一次调用收费（$0.04），最多 $0.4。取下一页时把 page.next_cursor 作为 cursor 带上；游标有效期 1 小时。最后一页的 page.has_more 是 false。

### 对象不存在会怎样？

分不清“没有这位博主”和“这位博主没有笔记”：两种情况都返回空结果，不返回 404。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/notes/list/)
