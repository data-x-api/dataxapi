# TikTok 创意中心按国家查热门广告 API

查指定国家或地区的 TikTok 创意中心热门广告，返回视频、文案、点赞数、点击率排名、预算档、投放目标，以及落地页和落地页域名、实际投放的国家。可按行业、目标和语言筛选。一次要 10–25 秒。每次最多 20 条；$0.0700 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/tiktok/creative_center/ads/top/list`
- 编号：`tiktok.creative_center.ads.top.list`
- 也叫：TikTok 热门广告按国家、墨西哥 TikTok 热门广告
- 价格：$0.0700 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 20 条, 一次给全，不翻页
- 返回广告，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=tiktok.creative_center.ads.top.list&params=%7B%22region%22%3A%22MX%22%7D)
- 英文名：[TikTok Creative Center Top Ads by country API](https://dataxapi.com/apis/tiktok/creative_center/ads/top/list/)

## 能拿到什么

数字、价格和日期录制于 2026-12-08 16:02 UTC，名称和文字为示意。

| 字段 | 内容 |
| --- | --- |
| 文案 | Weekend hiking essentials, 20% off this week only |
| 素材形态 | video |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `region` | 文本 | 是 | 要查的国家或地区代码，可选 AR、AU、BR、CA、CO、FR、DE、ID、IT、JP、MY、MX、NL、PK、PH、RO、SA、SG、ZA、KR、ES、SE、TH、TR、AE、GB、US、VN。每条广告的 ext.region 写的是本次查询地区；实际投放地区列表见广告详情。示例：`MX`。 |
| `window` | 文本 |  | 最近 7、30 或 180 天；默认 30 天。取值：`7d`、`30d`（默认）、`180d`。示例：`180d`。 |
| `order` | 文本 |  | for_you 按创意中心推荐排列（默认），ctr 按点击率表现排列。取值：`for_you`（默认）、`ctr`。示例：`ctr`。 |
| `industry_code` | 文本 |  | 创意中心 11 位行业代号，如金融服务 13000000000。也可以写子类，如贷款 13111000000：这时在大类的前 20 条里只留这个子类，条数会少于 20。也可用 ext.industry 的 label_ 加数字格式。示例：`13111000000`。 |
| `objective` | 文本 |  | 按流量、应用安装、转化、视频播放、触达、获取线索或商品销售筛选。取值：`traffic`、`app_installs`、`conversions`、`video_views`、`reach`、`lead_generation`、`product_sales`。示例：`conversions`。 |
| `lang` | 文本 |  | 广告语言代码，可选 en、es、ar、vi、th、de、id、pt、fr、ms、nl、ja、it、ro、zh-Hant、ko。示例：`es`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是广告对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 编号，可原样传给取广告详情的接口。 | `compact` | 有 |
| `url` | 链接 | 这条广告在平台广告库里的页面。 | `compact` | 有 |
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
| `ext.region` | 文本 | 此次查询的创意中心国家或地区代码。 | `full` | 有 |
| `ext.comments` | 整数 | 广告视频的评论数。 | `full` | 有 |
| `ext.shares` | 整数 | 广告视频的分享数。 | `full` | 有 |
| `ext.regions` | 文本列表 | 投放的国家或地区代码。 | `full` | 有 |
| `ext.landing_domain` | 文本 | 落地页的域名，多数时候能认出是哪家广告主；没有落地页则为 null。 | `full` | 有 |
| `ext.objectives` | 文本列表 | 素材关联的所有投放目标代号。取值：`traffic`、`app_install`、`conversion`、`video_view`、`reach`、`lead_generation`、`product_sales`、`app_promotion`。 | `full` | 有 |
| `ext.keywords` | 文本列表 | 创意中心给出的素材关键词。 | `full` | 有 |
| `ext.source` | 文本 | 创意中心给素材标注的来源名称。 | `full` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

带 `region`, `window=7d`, `order=for_you` 时：不返回 `ext.pattern_labels`、`ext.voice_over`。

带 `region`, `window=7d`, `order=ctr` 时：不返回 `ext.pattern_labels`、`ext.voice_over`。

带 `region`, `window=30d`, `order=for_you` 时：不返回 `ext.pattern_labels`、`ext.voice_over`。

带 `region`, `window=30d`, `order=ctr` 时：不返回 `ext.pattern_labels`、`ext.voice_over`。

带 `region`, `window=180d`, `order=for_you` 时：不返回 `ext.pattern_labels`、`ext.voice_over`。

带 `region`, `window=180d`, `order=ctr` 时：不返回 `ext.pattern_labels`、`ext.voice_over`。

每条数据的典型体积：`compact` 315 B、`standard` 447 B、`full` 1.1 KB（按 2026-12-08 16:02 UTC 录下的那次返回量的）。

## 翻页

每页 20 条。每页条数由平台决定，不收 `limit`。

一次给全，不发游标。

每次给排行的前 20 条，不翻页。调整周期、排序、行业、语言或投放目标可看到不同的素材。该列表按筛选条件浏览，不支持关键词。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0700，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0700 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2026-12-28 15:23 UTC，按价目版本 192，2026-12-28 09:47 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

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
curl -G "https://api.dataxapi.com/v1/tiktok/creative_center/ads/top/list" \
  --data-urlencode "region=MX" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.creative_center.ads.top.list(region="MX")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.tiktok.creative_center.ads.top.list({ region: "MX" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call tiktok.creative_center.ads.top.list region=MX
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `tiktok.creative_center.ads.top.list`。

## 返回

### 200

取自 2026-12-08 16:02 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 7.6 KB（精简 5.6 KB，完整 17.8 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "4c144e4d-2375-49ab-a5c0-bf5ed633d5ca",
  "data": {
    "items": [
      {
        "id": "1815818868738038",
        "url": "https://library.tiktok.com/ads/detail/?ad_id=1815818868738038",
        "format": "video",
        "text": "Weekend hiking essentials, 20% off this week only",
        "landing_url": "https://www.lumenoutdoor-shop.com/starter-kit?utm_source=tiktok",
        "advertiser": { "name": null }
      },
      // … 另有 15 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 16
  },
  "warnings": [],
  "meta": {
    "capability": "tiktok.creative_center.ads.top.list",
    "result_status": "complete",
    "fetched_at": "2026-12-08T16:02:50.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "title": "platform",
      "advertiser.id": "platform",
      "advertiser.url": "platform",
      "advertiser.avatar_url": "platform",
      "images": "platform",
      "first_shown_at": "platform",
      "last_shown_at": "platform",
      "ext.pattern_labels": "capability",
      "ext.voice_over": "capability"
    },
    "billing": {
      "amount": "0.07",
      "currency": "USD",
      "balance_after": "9.93"
    }
  }
}
```

### 空结果

取自 2026-12-08 16:03 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 665 B（精简 665 B，完整 665 B）。

```jsonc
{
  "code": "ok",
  "request_id": "367977b6-d595-46d9-84b9-3f38e7794950",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "tiktok.creative_center.ads.top.list",
    "result_status": "empty",
    "fetched_at": "2026-12-08T16:03:05.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "title": "platform",
      "advertiser.id": "platform",
      "advertiser.url": "platform",
      "advertiser.avatar_url": "platform",
      "images": "platform",
      "first_shown_at": "platform",
      "last_shown_at": "platform",
      "ext.pattern_labels": "capability",
      "ext.voice_over": "capability"
    },
    "billing": {
      "amount": "0.07",
      "currency": "USD",
      "balance_after": "9.93"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "ec7419dc-6b57-46a6-9131-e9fafcab3a88",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["region is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "5e475969-11e8-4ab9-ac56-bf7c304a0f92",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.07",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.07). Top up at top_up_url: $10 at least, about 142 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.07）。到 top_up_url 充值：最低 $10，按这次的价格约够 142 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "6ff9846f-6f47-48b6-9749-a4c9446d9279",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/tiktok/creative_center/ads/top/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `tiktok.creative_center.ads.top.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/list.md，然后帮我用 DataXAPI 的接口 tiktok.creative_center.ads.top.list（TikTok 创意中心按国家查热门广告）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Ftiktok%2Fcreative_center%2Fads%2Ftop%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20tiktok.creative_center.ads.top.list%EF%BC%88TikTok%20%E5%88%9B%E6%84%8F%E4%B8%AD%E5%BF%83%E6%8C%89%E5%9B%BD%E5%AE%B6%E6%9F%A5%E7%83%AD%E9%97%A8%E5%B9%BF%E5%91%8A%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Ftiktok%2Fcreative_center%2Fads%2Ftop%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20tiktok.creative_center.ads.top.list%EF%BC%88TikTok%20%E5%88%9B%E6%84%8F%E4%B8%AD%E5%BF%83%E6%8C%89%E5%9B%BD%E5%AE%B6%E6%9F%A5%E7%83%AD%E9%97%A8%E5%B9%BF%E5%91%8A%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 广告数据的一部分。同一把 Key 还能用：社交媒体、达人、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

TikTok 创意中心的接口：[TikTok 创意中心热门广告详情](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/get/)、[TikTok 创意中心热门广告逐秒表现](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/metrics/)、[TikTok 创意中心热门广告素材详情](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/get/)、[TikTok 创意中心按国家查热门广告](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/list/)、[TikTok 热门广告搜索（关键词与投放国家）](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/search/)、[TikTok 创意中心热门广告搜索](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/search/)

TikTok的接口：[TikTok 广告库搜索](https://dataxapi.com/zh/apis/tiktok/ads/search/)、[TikTok 广告库按国家搜索](https://dataxapi.com/zh/apis/tiktok/ads/region/search/)、[TikTok 广告库广告详情](https://dataxapi.com/zh/apis/tiktok/ads/get/)、[TikTok 评论回复](https://dataxapi.com/zh/apis/tiktok/comments/replies/list/)、[TikTok 话题作品](https://dataxapi.com/zh/apis/tiktok/hashtags/videos/list/)、[TikTok 用户资料](https://dataxapi.com/zh/apis/tiktok/users/get/)、[TikTok 用户搜索](https://dataxapi.com/zh/apis/tiktok/users/search/)、[TikTok 用户作品](https://dataxapi.com/zh/apis/tiktok/users/videos/list/)、[TikTok 视频评论](https://dataxapi.com/zh/apis/tiktok/videos/comments/list/)、[TikTok 视频详情](https://dataxapi.com/zh/apis/tiktok/videos/get/)、[TikTok 视频搜索](https://dataxapi.com/zh/apis/tiktok/videos/search/)、[TikTok 视频字幕](https://dataxapi.com/zh/apis/tiktok/videos/transcript/get/)、[TikTok 用户粉丝列表](https://dataxapi.com/zh/apis/tiktok/users/followers/list/)、[TikTok 热门话题标签](https://dataxapi.com/zh/apis/tiktok/trends/list/)、[TikTok 用户关注列表](https://dataxapi.com/zh/apis/tiktok/users/following/list/)、[TikTok 推荐流视频](https://dataxapi.com/zh/apis/tiktok/videos/trending/)、[TikTok 音乐详情](https://dataxapi.com/zh/apis/tiktok/music/get/)、[TikTok 音乐下的视频](https://dataxapi.com/zh/apis/tiktok/music/videos/list/)、[TikTok 无水印视频下载地址](https://dataxapi.com/zh/apis/tiktok/videos/media/get/)、[TikTok 达人粉丝国家分布](https://dataxapi.com/zh/apis/tiktok/users/audience/metrics/)、[TikTok 账号所属地区](https://dataxapi.com/zh/apis/tiktok/users/region/get/)、[TikTok 话题榜历史快照](https://dataxapi.com/zh/apis/tiktok/trends/history/list/)

TikTok Shop的接口：[TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/)、[TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list/)、[TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/)、[TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list/)、[TikTok Shop 类目列表](https://dataxapi.com/zh/apis/tiktok/shop/categories/list/)、[TikTok Shop 类目商品](https://dataxapi.com/zh/apis/tiktok/shop/categories/products/list/)、[TikTok Shop 达人带货数据](https://dataxapi.com/zh/apis/tiktok/shop/creators/get/)、[TikTok Shop 达人橱窗商品](https://dataxapi.com/zh/apis/tiktok/shop/creators/products/list/)、[TikTok Shop 搜索联想词](https://dataxapi.com/zh/apis/tiktok/shop/keywords/related/)、[TikTok Shop 商品规格价格](https://dataxapi.com/zh/apis/tiktok/shop/products/skus/list/)、[TikTok Shop 热销榜](https://dataxapi.com/zh/apis/tiktok/shop/products/trending/)

相关：[TikTok 创意中心的全部接口](https://dataxapi.com/zh/apis/tiktok/creative_center/)、[TikTok的全部接口](https://dataxapi.com/zh/apis/tiktok/)、[广告数据](https://dataxapi.com/zh/categories/ads/)、[广告对象的字段](https://dataxapi.com/zh/docs/objects/ad/)

## 常见问题

### TikTok 创意中心按国家查热门广告 API 多少钱？

$0.0700 一次。单次最高扣费 $0.0700。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 20 条。每页条数由平台决定，不收 limit。一次给全，不发游标。

---

最后核对于 2026-12-28 15:23 UTC。目录修订号 1de0c4eb5998179e。 [网页版](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/list/)
