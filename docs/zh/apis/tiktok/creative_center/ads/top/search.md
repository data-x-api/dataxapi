# TikTok 热门广告搜索（关键词与投放国家）API

按关键词查在指定国家或地区投放过的 TikTok 创意中心热门广告，每次最多返回 20 条；加 view=full 才带视频地址、点赞评论分享数和素材记录里的投放国家或地区（有值时）。$0.12 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/tiktok/creative_center/ads/top/search`
- 编号：`tiktok.creative_center.ads.top.search`
- 也叫：TikTok 热门广告关键词加国家、墨西哥 TikTok 贷款广告
- 价格：$0.12 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每次 0–20 条, 不分页
- 返回广告，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=tiktok.creative_center.ads.top.search&params=%7B%22query%22%3A%22pr%C3%A9stamo%22%2C%22region%22%3A%22MX%22%7D)
- 英文名：[TikTok Top Ads search by keyword and country API](https://dataxapi.com/apis/tiktok/creative_center/ads/top/search/)

## 能拿到什么

例如用 `query=préstamo&region=MX&view=full` 查在墨西哥投放过的素材。2026-12-08 16:08 UTC 录下的这次返回里，第一条的投放地区包含 `MX`，所以入选：多国投放的同一条素材也能匹配。搜索词按创意中心自己的规则匹配，返回的文案可能用别的说法。命令行照样跑一次：`dataxapi call tiktok.creative_center.ads.top.search 'query=préstamo' region=MX view=full`。

| 字段 | 值 |
| --- | --- |
| ext.regions | BR, GT, PT, MX, CL |
| ext.likes | 214534 |
| ext.comments | 2193 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `query` | 文本 | 是 | 搜索词，如 préstamo。示例：`préstamo`。 |
| `region` | 文本 | 是 | 只留在这个国家或地区投放过的广告，两个字母的代码，如 MX、CO。示例：`MX`。 |
| `window` | 文本 |  | 最近 7、30 或 180 天的热门广告；默认 180 天。取值：`7d`、`30d`、`180d`（默认）。示例：`30d`。 |
| `sort` | 文本 |  | 按创意中心自己的推荐顺序，或按点赞数从高到低。取值：`relevance`（默认）、`popular`。示例：`popular`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是广告对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 编号，可原样传给取广告详情的接口。 | `compact` | 有 |
| `url` | 链接 | 这条素材在创意中心热门广告里的页面。 | `compact` | 有 |
| `format` | 文本 | 素材形态；other 是平台自己的其他形式。取值：`video`、`image`、`carousel`、`text`、`other`。 | `compact` | 有 |
| `title` | 文本 | 标题。 | `compact` | 平台没有 |
| `text` | 文本 | 文案。长文本：精简档只保留前 500 个字符，并在 `warnings` 里写明。 | `compact` | 有 |
| `landing_url` | 链接 | 点击后去的地址。 | `standard` | 有 |
| `advertiser` | 对象 | 广告主。 | `compact` | 有 |
| `advertiser.id` | 文本 | 广告主编号。 | `compact` | 平台没有 |
| `advertiser.name` | 文本 | 广告主名称。 | `compact` | 有 |
| `advertiser.url` | 链接 | 广告主在平台上的主页。 | `standard` | 平台没有 |
| `advertiser.avatar_url` | 链接 | 广告主的头像或标志。 | `standard` | 平台没有 |
| `images` | 链接列表 | 图片素材的地址。 | `standard` | 平台没有 |
| `videos` | 链接列表 | 视频素材的地址，会过期。 | `full` | 有 |
| `first_shown_at` | 时间 | 开始投放的时间。 | `compact` | 平台没有 |
| `last_shown_at` | 时间 | 最近一次投放的时间；还在投的广告是平台最近一次看到它的时间。 | `compact` | 平台没有 |
| `ext.likes` | 整数 | 广告视频的点赞数。 | `full` | 有 |
| `ext.duration` | 数字 | 视频时长，秒。 | `full` | 有 |
| `ext.cover_url` | 链接 | 视频封面。 | `full` | 有 |
| `ext.objective` | 文本 | 投放目标，平台自己的代号。 | `full` | 有 |
| `ext.industry` | 文本 | 创意中心给素材的行业，平台自己的代号（label_ 加一串数字）；没有则为 null。 | `full` | 有 |
| `ext.ctr_rank` | 数字 | 创意中心的点击率排名，0.87 表示 CTR Top 87%。 | `full` | 有 |
| `ext.budget` | 文本 | 创意中心的预算档，low、medium 或 high。取值：`low`、`medium`、`high`。 | `full` | 有 |
| `ext.comments` | 整数 | 广告视频的评论数。 | `full` | 有 |
| `ext.shares` | 整数 | 广告视频的分享数。 | `full` | 有 |
| `ext.regions` | 文本列表 | 投放的国家或地区代码。 | `full` | 有 |
| `ext.objectives` | 文本列表 | 素材关联的所有投放目标代号。取值：`traffic`、`app_install`、`conversion`、`video_view`、`reach`、`lead_generation`、`product_sales`、`app_promotion`。 | `full` | 有 |
| `ext.keywords` | 文本列表 | 创意中心给出的素材关键词。 | `full` | 有 |
| `ext.pattern_labels` | 文本列表 | 创意中心给出的创意模式标签。 | `full` | 有 |
| `ext.source` | 文本 | 创意中心给素材标注的来源名称。 | `full` | 有 |
| `ext.voice_over` | 是否 | 创意中心是否将素材标记为有配音。 | `full` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 244 B、`standard` 424 B、`full` 1.0 KB（按 2026-12-08 16:08 UTC 录下的那次返回量的）。

## 翻页

每次返回 0–20 条，不分页：`page.has_more` 是 `false`，`page.next_cursor` 是 `null`，请求不带页码，也不收 `limit`。

接口先从全球关键词搜索取最多 80 个候选，再确认其中最多 70 个不同素材是否在所选国家或地区投放过，最多返回 20 条。结果只覆盖这一次确认过的候选：这些素材在所选国家投得少时，条数会少于 20，也可能是 0。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 搜索成功（`code=ok`） | $0.12，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.12 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2026-12-31 06:19 UTC，按价目版本 197，2026-12-30 21:50 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

## 常见报错

所有报错都是同一个结构：`code`、`message`、`charged`、`retry`、`retry_after_seconds`、`param`、`docs_url`。

| 状态码 | 代码 | 含义 | 是否扣费 | 能否重试 |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | 参数不合法 | 未扣费 | 改了再试 |
| 400 | `request_not_served` | 这种参数组合现在取不了 | 未扣费 | 改了再试 |
| 400 | `max_price_exceeded` | 这次调用的最高价超过了你设的上限 | 未扣费 | 改了再试 |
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
| 410 | `run_expired` | 这一轮任务已到期，不能再发起调用 | 未扣费 | 不能 |
| 429 | `rate_limited` | 请求过快或同时进行的调用过多 | 未扣费 | 能 |
| 429 | `cost_cap_exceeded` | 这个账户今天的额度已用完 | 未扣费 | 能 |
| 429 | `uncharged_cost_limit` | 这个账户今天没取到数据、也没扣费的调用太多，这类接口到明天（UTC）再调 | 未扣费 | 能 |
| 500 | `settlement_unknown` | 这次调用的结算状态未知，请用同一个幂等键或请求号查询 | 待确认：按请求号查询 | 只能用同一个幂等键 |
| 500 | `internal_error` | 服务内部出错 | 未扣费 | 能 |
| 502 | `upstream_failed` | 这次没有取到结果，没有扣费，可以稍后重试 | 未扣费 | 能 |
| 503 | `upstream_busy` | 现在请求较多，请稍后重试 | 未扣费 | 能 |
| 503 | `capability_paused` | 这个接口已暂停 | 未扣费 | 能 |
| 503 | `overloaded` | 服务繁忙，请稍后重试 | 未扣费 | 能 |
| 504 | `timeout` | 没有在时限内取到数据，可以用同一个幂等键重试 | 未扣费 | 能 |

[全部错误码](https://dataxapi.com/zh/docs/errors/)

## 请求

代码里的 Key 从环境变量读，不把真 Key 写进页面。

### cURL

```bash
curl -G "https://api.dataxapi.com/v1/tiktok/creative_center/ads/top/search" \
  --data-urlencode "query=préstamo" \
  --data-urlencode "region=MX" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.creative_center.ads.top.search(query="préstamo", region="MX")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.tiktok.creative_center.ads.top.search({ query: "préstamo", region: "MX" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call tiktok.creative_center.ads.top.search 'query=préstamo' region=MX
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `tiktok.creative_center.ads.top.search`。

## 返回

### 200

取自 2026-12-08 16:08 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 2.7 KB（精简 1.8 KB，完整 5.7 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "2e43bdda-a740-401c-9cdc-07e2d8612eaa",
  "data": {
    "items": [
      {
        "id": "7235198859484319927",
        "url": "https://ads.tiktok.com/business/creativecenter/topads/7235198859484319927/pc/en",
        "format": "video",
        "text": "Préstamo essentials, 20% off this week only",
        "landing_url": "https://www.pineandoak-home.com/new?utm_source=tiktok",
        "advertiser": { "name": "Pine & Oak Home" }
      },
      // … 另有 4 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 5
  },
  "warnings": [],
  "meta": {
    "capability": "tiktok.creative_center.ads.top.search",
    "result_status": "complete",
    "fetched_at": "2026-12-08T16:08:54.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "title": "platform",
      "advertiser.id": "platform",
      "advertiser.url": "platform",
      "advertiser.avatar_url": "platform",
      "images": "platform",
      "first_shown_at": "platform",
      "last_shown_at": "platform"
    },
    "billing": {
      "amount": "0.12",
      "currency": "USD",
      "balance_after": "9.88"
    }
  }
}
```

### 空结果

取自 2026-12-08 16:09 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 603 B（精简 603 B，完整 603 B）。

`meta.result_status=empty` 表示这次搜索已完成，`data.items` 是空数组。失败时看返回的错误码和 `charged` 字段。

```jsonc
{
  "code": "ok",
  "request_id": "7af0907b-bff1-409e-92d5-b7a30f9cd76e",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "tiktok.creative_center.ads.top.search",
    "result_status": "empty",
    "fetched_at": "2026-12-08T16:09:35.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "title": "platform",
      "advertiser.id": "platform",
      "advertiser.url": "platform",
      "advertiser.avatar_url": "platform",
      "images": "platform",
      "first_shown_at": "platform",
      "last_shown_at": "platform"
    },
    "billing": {
      "amount": "0.12",
      "currency": "USD",
      "balance_after": "9.88"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "c153da39-3251-430d-aa8a-bd3ca17dbaee",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["query is required", "region is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "658d4f9f-4689-4866-a3d6-2ccc07e84465",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.12",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.12). Top up at top_up_url: $10 at least, about 83 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.12）。到 top_up_url 充值：最低 $10，按这次的价格约够 83 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "89352fd8-10f8-440b-b3db-a3fc8909339c",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/tiktok/creative_center/ads/top/search.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `tiktok.creative_center.ads.top.search`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/search.md，然后帮我用 DataXAPI 的接口 tiktok.creative_center.ads.top.search（TikTok 热门广告搜索（关键词与投放国家））。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Ftiktok%2Fcreative_center%2Fads%2Ftop%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20tiktok.creative_center.ads.top.search%EF%BC%88TikTok%20%E7%83%AD%E9%97%A8%E5%B9%BF%E5%91%8A%E6%90%9C%E7%B4%A2%EF%BC%88%E5%85%B3%E9%94%AE%E8%AF%8D%E4%B8%8E%E6%8A%95%E6%94%BE%E5%9B%BD%E5%AE%B6%EF%BC%89%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Ftiktok%2Fcreative_center%2Fads%2Ftop%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20tiktok.creative_center.ads.top.search%EF%BC%88TikTok%20%E7%83%AD%E9%97%A8%E5%B9%BF%E5%91%8A%E6%90%9C%E7%B4%A2%EF%BC%88%E5%85%B3%E9%94%AE%E8%AF%8D%E4%B8%8E%E6%8A%95%E6%94%BE%E5%9B%BD%E5%AE%B6%EF%BC%89%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 广告数据的一部分。同一把 Key 还能用：社交媒体、达人、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

TikTok 创意中心的接口：[TikTok 创意中心热门广告详情](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/get/)、[TikTok 创意中心热门广告逐秒表现](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/metrics/)、[TikTok 创意中心热门广告素材详情](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/get/)、[TikTok 创意中心按国家查热门广告](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/list/)、[TikTok 热门广告搜索（关键词与投放国家）](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/search/)、[TikTok 创意中心热门广告搜索](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/search/)

TikTok的接口：[TikTok 广告库搜索](https://dataxapi.com/zh/apis/tiktok/ads/search/)、[TikTok 广告库按国家搜索](https://dataxapi.com/zh/apis/tiktok/ads/region/search/)、[TikTok 广告库广告详情](https://dataxapi.com/zh/apis/tiktok/ads/get/)、[TikTok 评论回复](https://dataxapi.com/zh/apis/tiktok/comments/replies/list/)、[TikTok 话题作品](https://dataxapi.com/zh/apis/tiktok/hashtags/videos/list/)、[TikTok 用户资料](https://dataxapi.com/zh/apis/tiktok/users/get/)、[TikTok 用户搜索](https://dataxapi.com/zh/apis/tiktok/users/search/)、[TikTok 用户作品](https://dataxapi.com/zh/apis/tiktok/users/videos/list/)、[TikTok 视频评论](https://dataxapi.com/zh/apis/tiktok/videos/comments/list/)、[TikTok 视频详情](https://dataxapi.com/zh/apis/tiktok/videos/get/)、[TikTok 视频搜索](https://dataxapi.com/zh/apis/tiktok/videos/search/)、[TikTok 视频字幕](https://dataxapi.com/zh/apis/tiktok/videos/transcript/get/)、[TikTok 用户粉丝列表](https://dataxapi.com/zh/apis/tiktok/users/followers/list/)、[TikTok 热门话题标签](https://dataxapi.com/zh/apis/tiktok/trends/list/)、[TikTok 用户关注列表](https://dataxapi.com/zh/apis/tiktok/users/following/list/)、[TikTok 推荐流视频](https://dataxapi.com/zh/apis/tiktok/videos/trending/)、[TikTok 音乐详情](https://dataxapi.com/zh/apis/tiktok/music/get/)、[TikTok 音乐下的视频](https://dataxapi.com/zh/apis/tiktok/music/videos/list/)、[TikTok 无水印视频下载地址](https://dataxapi.com/zh/apis/tiktok/videos/media/get/)、[TikTok 达人粉丝国家分布](https://dataxapi.com/zh/apis/tiktok/users/audience/metrics/)、[TikTok 账号所属地区](https://dataxapi.com/zh/apis/tiktok/users/region/get/)、[TikTok 话题榜历史快照](https://dataxapi.com/zh/apis/tiktok/trends/history/list/)

TikTok Shop的接口：[TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/)、[TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list/)、[TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/)、[TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list/)、[TikTok Shop 类目列表](https://dataxapi.com/zh/apis/tiktok/shop/categories/list/)、[TikTok Shop 类目商品](https://dataxapi.com/zh/apis/tiktok/shop/categories/products/list/)、[TikTok Shop 达人带货数据](https://dataxapi.com/zh/apis/tiktok/shop/creators/get/)、[TikTok Shop 达人橱窗商品](https://dataxapi.com/zh/apis/tiktok/shop/creators/products/list/)、[TikTok Shop 搜索联想词](https://dataxapi.com/zh/apis/tiktok/shop/keywords/related/)、[TikTok Shop 商品规格价格](https://dataxapi.com/zh/apis/tiktok/shop/products/skus/list/)、[TikTok Shop 热销榜](https://dataxapi.com/zh/apis/tiktok/shop/products/trending/)

相关：[TikTok 创意中心的全部接口](https://dataxapi.com/zh/apis/tiktok/creative_center/)、[TikTok的全部接口](https://dataxapi.com/zh/apis/tiktok/)、[广告数据](https://dataxapi.com/zh/categories/ads/)、[广告对象的字段](https://dataxapi.com/zh/docs/objects/ad/)

## 常见问题

### TikTok 热门广告搜索（关键词与投放国家） API 多少钱？

$0.12 一次。单次最高扣费 $0.12。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每次返回 0–20 条，不分页：page.has_more 是 false，page.next_cursor 是 null，请求不带页码，也不收 limit。接口先从全球关键词搜索取最多 80 个候选，再确认其中最多 70 个不同素材是否在所选国家或地区投放过，最多返回 20 条。结果只覆盖这一次确认过的候选：这些素材在所选国家投得少时，条数会少于 20，也可能是 0。

### 一次调用要多久？

响应时间随要确认的素材数而变。2026-12-08 录下的一次墨西哥关键词搜索用了约 30 秒。直连 HTTP 时把客户端超时设为 65 秒；SDK 默认就是 65 秒。

---

最后核对于 2026-12-31 06:19 UTC。目录修订号 d47997e3f68b38b0。 [网页版](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/search/)
