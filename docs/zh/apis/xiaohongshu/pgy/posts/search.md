# 小红书蒲公英内容广场搜索 API

按关键词搜蒲公英内容广场的笔记：标题、类型、发布日期、阅读量和收藏量，看什么内容正在跑量。每次最多 20 条；$0.0350 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/xiaohongshu/pgy/posts/search`
- 编号：`xiaohongshu.pgy.posts.search`
- 也叫：蒲公英内容广场找笔记
- 价格：$0.0350 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 20 条, 一页，带翻下一页的游标
- 返回蒲公英博主笔记，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=xiaohongshu.pgy.posts.search&params=%7B%22query%22%3A%22%E5%92%96%E5%95%A1%22%7D)
- 英文名：[Xiaohongshu PGY content search API](https://dataxapi.com/apis/xiaohongshu/pgy/posts/search/)

## 能拿到什么

2026-12-17 21:39 UTC 录下的真实返回，这里是前 4 行。

| 字段 | 值 |
| --- | --- |
| type | video |
| published_at | 2026-10-28 15:04 UTC |
| metrics.views | 3,352 |
| metrics.favorites | 158 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `query` | 文本 | 是 | 搜索词。示例：`咖啡`。 |
| `cursor` | 文本 |  | 上一页返回的游标。把上一页的 `page.next_cursor` 原样带上。每翻一页按一次调用收费。 |
| `limit` | 整数 |  | 要多少条，1 到 100。超过一页时服务端替你翻：按 limit ÷ 20 向上取整翻页，最多 5 页，每翻一页按一次调用收费。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是蒲公英博主笔记对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 笔记编号。 | `compact` | 有 |
| `title` | 文本 | 笔记标题。 | `compact` | 有 |
| `type` | 文本 | 图文还是视频。取值：`image`、`video`。 | `compact` | 有 |
| `published_at` | 时间 | 发布日期（平台只给到日，按北京时间那一天的零点给）。 | `compact` | 有 |
| `cover_url` | 链接 | 封面图地址。 | `standard` | 这个接口不提供 |
| `is_sponsored` | 是否 | 是否商业合作笔记：有合作品牌（brand）的就是。 | `compact` | 这个接口不提供 |
| `brand` | 文本 | 合作的品牌，平台的原话；不是合作笔记则为 null。 | `compact` | 这个接口不提供 |
| `is_promoted` | 是否 | 这篇笔记是否带过付费推广流量（蒲公英标“含推广流量”）。和是不是合作笔记无关：合作笔记可以没有，日常笔记也可以有。 | `compact` | 这个接口不提供 |
| `metrics` | 对象 | 这篇笔记的数字。 | `compact` | 有 |
| `metrics.views` | 整数 | 阅读数。 | `compact` | 有 |
| `metrics.likes` | 整数 | 点赞数。 | `compact` | 这个接口不提供 |
| `metrics.favorites` | 整数 | 收藏数。 | `compact` | 有 |
| `metrics.shop_visits` | 整数 | 外溢进店人数：这篇笔记带到品牌店铺的人数；只有跨域合作笔记才有，别的笔记是 0。 | `standard` | 这个接口不提供 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 190 B、`standard` 190 B、`full` 190 B（按 2026-12-17 21:39 UTC 录下的那次返回量的）。

## 翻页

每页 20 条。每页条数由平台决定；带 `limit` 一次请求可以多拿几页，最多 5 页，每翻一页按一次调用收费（$0.035），最多 $0.175。

取下一页时把 `page.next_cursor` 作为 `cursor` 带上；游标有效期 30 分钟。最后一页的 `page.has_more` 是 false。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0350，每次调用收一次 |
| 每翻一页 | 按一次调用另收 |
| 参数不合法、出错、超时 | 不收费 |
| 一次调用（一页）最高扣费 | $0.0350 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |
| 带 `limit` 一次多拿几页 | 每页按一次调用收费，最多 5 页：一次请求最多 $0.175；带 `X-Max-Price` 时只翻它够的页数 |

价格读取于 2027-01-02 06:34 UTC，按价目版本 202，2027-01-01 17:10 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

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
curl -G "https://api.dataxapi.com/v1/xiaohongshu/pgy/posts/search" \
  --data-urlencode "query=咖啡" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.xiaohongshu.pgy.posts.search(query="咖啡")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.xiaohongshu.pgy.posts.search({ query: "咖啡" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call xiaohongshu.pgy.posts.search 'query=咖啡'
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `xiaohongshu.pgy.posts.search`。

## 返回

### 200

取自 2026-12-17 21:39 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 4.3 KB（精简 4.3 KB，完整 4.3 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "301032b1-84fd-4fde-9e11-b97c74ea28be",
  "data": {
    "items": [
      {
        "id": "6551069400000000ffae4d3d",
        "title": "咖啡入门指南：一篇讲清楚",
        "type": "video",
        "published_at": "2026-10-28T15:04:21.000Z",
        "metrics": { "views": 3352, "favorites": 158 }
      },
      // … 另有 19 条
    ]
  },
  "page": {
    "next_cursor": "c1.QgkPLMg-9z8pr_iuc6L8Ge8UpILYNb8wec7Zreyg",
    "cursor_expires_at": "2026-12-17T22:09:18.000Z",
    "has_more": true,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.pgy.posts.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T21:39:18.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "cover_url": "capability",
      "is_sponsored": "capability",
      "brand": "capability",
      "is_promoted": "capability",
      "metrics.likes": "capability",
      "metrics.shop_visits": "capability"
    },
    "billing": {
      "amount": "0.035",
      "currency": "USD",
      "balance_after": "9.965"
    }
  }
}
```

### 空结果

取自 2026-12-17 21:39 UTC 的录制，为演示这种情况人工改过。请求号和余额是示意。

返回大小：标准档 575 B（精简 575 B，完整 575 B）。

```jsonc
{
  "code": "ok",
  "request_id": "750cddca-d079-4639-8568-0809e2d17477",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.pgy.posts.search",
    "result_status": "empty",
    "fetched_at": "2026-12-17T21:39:18.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "cover_url": "capability",
      "is_sponsored": "capability",
      "brand": "capability",
      "is_promoted": "capability",
      "metrics.likes": "capability",
      "metrics.shop_visits": "capability"
    },
    "billing": { "amount": "0", "currency": "USD", "balance_after": "10" }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "683d4eee-59d1-4f3a-aeeb-da4d07be695c",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["query is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "cdf529c9-7c20-44ed-8ee8-1843a97e0e2f",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.035",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.035). Top up at top_up_url: $10 at least, about 285 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.035）。到 top_up_url 充值：最低 $10，按这次的价格约够 285 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "c21d4b16-6a4f-49b7-9bbf-ca87d7237139",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/xiaohongshu/pgy/posts/search.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `xiaohongshu.pgy.posts.search`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/xiaohongshu/pgy/posts/search.md，然后帮我用 DataXAPI 的接口 xiaohongshu.pgy.posts.search（小红书蒲公英内容广场搜索）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fxiaohongshu%2Fpgy%2Fposts%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20xiaohongshu.pgy.posts.search%EF%BC%88%E5%B0%8F%E7%BA%A2%E4%B9%A6%E8%92%B2%E5%85%AC%E8%8B%B1%E5%86%85%E5%AE%B9%E5%B9%BF%E5%9C%BA%E6%90%9C%E7%B4%A2%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fxiaohongshu%2Fpgy%2Fposts%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20xiaohongshu.pgy.posts.search%EF%BC%88%E5%B0%8F%E7%BA%A2%E4%B9%A6%E8%92%B2%E5%85%AC%E8%8B%B1%E5%86%85%E5%AE%B9%E5%B9%BF%E5%9C%BA%E6%90%9C%E7%B4%A2%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 达人数据的一部分。同一把 Key 还能用：社交媒体、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

小红书蒲公英的接口：[小红书蒲公英关键词逐日搜索指数](https://dataxapi.com/zh/apis/xiaohongshu/pgy/keywords/history/)、[小红书蒲公英关联词](https://dataxapi.com/zh/apis/xiaohongshu/pgy/keywords/related/)、[小红书蒲公英博主搜索](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/search/)、[小红书蒲公英博主详情](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/get/)、[小红书蒲公英博主粉丝画像](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/audience/get/)、[小红书蒲公英博主数据表现](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/metrics/)、[小红书蒲公英博主笔记](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/notes/list/)、[小红书蒲公英博主粉丝趋势](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/followers/history/)、[小红书蒲公英相似博主](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/related/)、[小红书蒲公英内容广场热门笔记](https://dataxapi.com/zh/apis/xiaohongshu/pgy/notes/trending/)、[小红书蒲公英博主合作成本和数据概览](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/costs/metrics/)、[小红书蒲公英博主粉丝概览](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/followers/metrics/)、[小红书蒲公英博主核心数据趋势](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/costs/history/)、[小红书蒲公英笔记数据](https://dataxapi.com/zh/apis/xiaohongshu/pgy/notes/get/)、[小红书蒲公英内容广场搜索](https://dataxapi.com/zh/apis/xiaohongshu/pgy/posts/search/)、[小红书蒲公英关键词大盘](https://dataxapi.com/zh/apis/xiaohongshu/pgy/keywords/metrics/)、[小红书蒲公英直播买手搜索](https://dataxapi.com/zh/apis/xiaohongshu/pgy/live_creators/search/)

小红书的接口：[小红书图片搜索](https://dataxapi.com/zh/apis/xiaohongshu/images/search/)、[小红书笔记详情](https://dataxapi.com/zh/apis/xiaohongshu/notes/get/)、[小红书评论回复](https://dataxapi.com/zh/apis/xiaohongshu/comments/replies/list/)、[小红书笔记评论](https://dataxapi.com/zh/apis/xiaohongshu/notes/comments/list/)、[小红书笔记搜索](https://dataxapi.com/zh/apis/xiaohongshu/notes/search/)、[小红书话题笔记](https://dataxapi.com/zh/apis/xiaohongshu/topics/notes/list/)、[小红书话题详情](https://dataxapi.com/zh/apis/xiaohongshu/topics/get/)、[小红书热点](https://dataxapi.com/zh/apis/xiaohongshu/trends/list/)、[小红书用户资料](https://dataxapi.com/zh/apis/xiaohongshu/users/get/)、[小红书用户笔记](https://dataxapi.com/zh/apis/xiaohongshu/users/notes/list/)、[小红书用户搜索](https://dataxapi.com/zh/apis/xiaohongshu/users/search/)、[小红书搜索框联想词](https://dataxapi.com/zh/apis/xiaohongshu/keywords/related/)、[小红书视频笔记详情（视频地址和字幕）](https://dataxapi.com/zh/apis/xiaohongshu/videos/get/)、[小红书视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/xiaohongshu/videos/transcript/get/)、[小红书无水印原图和实况图下载地址](https://dataxapi.com/zh/apis/xiaohongshu/notes/media/get/)、[小红书无水印视频下载地址（各档清晰度和字幕）](https://dataxapi.com/zh/apis/xiaohongshu/videos/media/get/)、[小红书点点网页版回答](https://dataxapi.com/zh/apis/xiaohongshu/diandian/get/)、[小红书点点 App 回答](https://dataxapi.com/zh/apis/xiaohongshu/app/diandian/get/)、[小红书点点网页版回答与截图](https://dataxapi.com/zh/apis/xiaohongshu/web/diandian/get/)、[小红书低粉黑马爆文榜](https://dataxapi.com/zh/apis/xiaohongshu/notes/breakout/list/)

小红书商城的接口：[小红书商品详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/get/)、[小红书商品评价](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/reviews/list/)、[小红书商品搜索](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/search/)、[小红书店铺详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/sellers/get/)、[小红书店铺在售商品](https://dataxapi.com/zh/apis/xiaohongshu/shop/sellers/products/list/)

怎么做和常见问题：[小红书怎么从一个商品查到同店货盘，比较规格和券后价？](https://dataxapi.com/zh/answers/xiaohongshu-shop-inventory-sku-prices/)

相关：[小红书蒲公英的全部接口](https://dataxapi.com/zh/apis/xiaohongshu/pgy/)、[小红书的全部接口](https://dataxapi.com/zh/apis/xiaohongshu/)、[达人数据](https://dataxapi.com/zh/categories/creator/)、[蒲公英博主笔记对象的字段](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)

## 常见问题

### 小红书蒲公英内容广场搜索 API 多少钱？

$0.0350 一次。一次调用（一页）最高扣费 $0.0350。带 limit 一次请求最多翻 5 页、$0.175。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 20 条。每页条数由平台决定；带 limit 一次请求可以多拿几页，最多 5 页，每翻一页按一次调用收费（$0.035），最多 $0.175。取下一页时把 page.next_cursor 作为 cursor 带上；游标有效期 30 分钟。最后一页的 page.has_more 是 false。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/xiaohongshu/pgy/posts/search/)
