# TikTok 话题榜历史快照 API

按国家和行业查每日话题榜，每份最多三个话题，名次可能不连续。存档始于 2026-12-03，部分日期或行业缺失。7、30、90 天是每份榜的统计周期。每页最多 50 份，空页不收费。每次最多 50 条；$0.0020 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/tiktok/trends/history/list`
- 编号：`tiktok.trends.history.list`
- 也叫：TikTok 往期话题榜
- 价格：$0.0020 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 50 条, 一页，带翻下一页的游标
- 返回话题榜快照，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=tiktok.trends.history.list)
- 英文名：[TikTok hashtag ranking snapshots API](https://dataxapi.com/apis/tiktok/trends/history/list/)

## 能拿到什么

2026-12-19 11:19 UTC 录下的真实返回，这里是前 2 行。

| rank | videos | views |
| --- | --- | --- |
| 1 | 72,026 | 174,885,775 |
| 2 | 617 | 2,038,679 |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `region` | 文本 |  | 两位地区代码，默认 US。示例：`US`。 |
| `industry` | 文本 |  | 话题行业，默认全部。取值：`apparel`、`appliances`、`apps`、`baby`、`beauty`、`business_services`、`education`、`finance`、`food`、`games`、`health`、`home_improvement`、`household`、`life_services`、`news_entertainment`、`pets`、`sports`、`tech`、`travel`、`vehicles`。示例：`food`。 |
| `window` | 文本 |  | 统计周期。取值：`7d`（默认）、`30d`、`90d`。示例：`7d`。 |
| `start_date` | 文本 |  | 起始采样日，含当天，北京时间 YYYY-MM-DD。示例：`2026-12-03`。 |
| `end_date` | 文本 |  | 截止采样日，含当天，不早于起始日，北京时间 YYYY-MM-DD。示例：`2026-12-10`。 |
| `cursor` | 文本 |  | 上一页返回的游标。把上一页的 `page.next_cursor` 原样带上。每翻一页按一次调用收费。 |
| `limit` | 整数 |  | 要多少条，1 到 100。超过一页时服务端替你翻：按 limit ÷ 50 向上取整翻页，最多 2 页，每翻一页按一次调用收费。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是话题榜快照对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 快照编号。 | `compact` | 有 |
| `snapshot_date` | 文本 | 采样日期（北京时间）。 | `compact` | 有 |
| `collected_at` | 时间 | 采样时间。 | `compact` | 有 |
| `country` | 文本 | 国家或地区。 | `compact` | 有 |
| `industry` | 文本 | 行业。 | `compact` | 有 |
| `window` | 文本 | 榜单统计周期。 | `compact` | 有 |
| `hashtag_count` | 整数 | 话题数。 | `compact` | 有 |
| `hashtags` | 对象列表 | 话题及排名。 | `compact` | 有 |
| `hashtags[].id` | 文本 | 话题编号。 | `compact` | 有 |
| `hashtags[].name` | 文本 | 话题名称。 | `compact` | 有 |
| `hashtags[].rank` | 整数 | 排名。 | `compact` | 有 |
| `hashtags[].videos` | 整数 | 视频数。 | `compact` | 有 |
| `hashtags[].views` | 整数 | 浏览数。 | `compact` | 有 |
| `hashtags[].url` | 链接 | 话题链接。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 576 B、`standard` 576 B、`full` 576 B（按 2026-12-19 11:19 UTC 录下的那次返回量的）。

## 翻页

每页 50 条。每页条数由平台决定；带 `limit` 一次请求可以多拿几页，最多 2 页，每翻一页按一次调用收费（$0.002），最多 $0.004。

取下一页时把 `page.next_cursor` 作为 `cursor` 带上；游标有效期 1 小时。最后一页的 `page.has_more` 是 false。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0020，每次调用收一次 |
| 每翻一页 | 按一次调用另收 |
| 参数不合法、出错、超时 | 不收费 |
| 一次调用（一页）最高扣费 | $0.0020 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |
| 带 `limit` 一次多拿几页 | 每页按一次调用收费，最多 2 页：一次请求最多 $0.0040；带 `X-Max-Price` 时只翻它够的页数 |

价格读取于 2026-12-30 06:16 UTC，按价目版本 196，2026-12-29 21:33 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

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
curl "https://api.dataxapi.com/v1/tiktok/trends/history/list" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.trends.history.list()
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.tiktok.trends.history.list();
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call tiktok.trends.history.list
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `tiktok.trends.history.list`。

## 返回

### 200

取自 2026-12-19 11:19 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 28.6 KB（精简 28.6 KB，完整 28.6 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "1b374446-6cd8-4541-a43f-3b2831e13c88",
  "data": {
    "items": [
      {
        "id": "7297710666967258969",
        "snapshot_date": "2026-12-03",
        "collected_at": "2026-12-03T13:04:23.000Z",
        "country": "US",
        "industry": "household",
        "window": "7d",
        "hashtag_count": 3,
        "hashtags": [
          {
            "id": "7997332990496875519",
            "name": "Hannah Weiss",
            "rank": 1,
            "videos": 72026,
            "views": 174885775,
            "url": "https://www.tiktok.com/@hannah.w.photo/video/7997332990496875519"
          },
          {
            "id": "7185948891048605297",
            "name": "Field Notes Studio",
            "rank": 2,
            "videos": 617,
            "views": 2038679,
            "url": "https://www.tiktok.com/@fieldnotes_studio/video/7185948891048605297"
          },
          // … 另有 1 条
        ]
      },
      // … 另有 49 条
    ]
  },
  "page": {
    "next_cursor": "c1.AW-H6z3ooYzG0I3mXLUJUVee4A-XN8PbM2IqwxT_",
    "cursor_expires_at": "2026-12-19T12:19:44.000Z",
    "has_more": true,
    "returned": 50
  },
  "warnings": [],
  "meta": {
    "capability": "tiktok.trends.history.list",
    "result_status": "complete",
    "fetched_at": "2026-12-19T11:19:44.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

### 空结果

取自 2026-12-19 11:19 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 409 B（精简 409 B，完整 409 B）。

```jsonc
{
  "code": "ok",
  "request_id": "8290b262-996b-4c85-b05f-c864c9b3ce77",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "tiktok.trends.history.list",
    "result_status": "empty",
    "fetched_at": "2026-12-19T11:19:49.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": { "amount": "0", "currency": "USD", "balance_after": "10" }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "fc521fc8-13f9-46c2-9009-a6818cde0c4a",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": [
    "industry must be one of apparel, appliances, apps, baby, beauty, business_services, education, finance, food, games, health, home_improvement, household, life_services, news_entertainment, pets, sports, tech, travel, vehicles"
  ],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "fd2075b0-40d9-4135-a9d2-215c9db5157b",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.002",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.002). Top up at top_up_url: $10 at least, about 5,000 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.002）。到 top_up_url 充值：最低 $10，按这次的价格约够 5,000 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "c1373ef9-5b62-4254-aa74-b18e14e2d1b5",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/tiktok/trends/history/list.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `tiktok.trends.history.list`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/tiktok/trends/history/list.md，然后帮我用 DataXAPI 的接口 tiktok.trends.history.list（TikTok 话题榜历史快照）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Ftiktok%2Ftrends%2Fhistory%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20tiktok.trends.history.list%EF%BC%88TikTok%20%E8%AF%9D%E9%A2%98%E6%A6%9C%E5%8E%86%E5%8F%B2%E5%BF%AB%E7%85%A7%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Ftiktok%2Ftrends%2Fhistory%2Flist.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20tiktok.trends.history.list%EF%BC%88TikTok%20%E8%AF%9D%E9%A2%98%E6%A6%9C%E5%8E%86%E5%8F%B2%E5%BF%AB%E7%85%A7%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 社交媒体数据的一部分。同一把 Key 还能用：达人、广告、电商、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

TikTok的接口：[TikTok 广告库搜索](https://dataxapi.com/zh/apis/tiktok/ads/search/)、[TikTok 广告库按国家搜索](https://dataxapi.com/zh/apis/tiktok/ads/region/search/)、[TikTok 广告库广告详情](https://dataxapi.com/zh/apis/tiktok/ads/get/)、[TikTok 评论回复](https://dataxapi.com/zh/apis/tiktok/comments/replies/list/)、[TikTok 话题作品](https://dataxapi.com/zh/apis/tiktok/hashtags/videos/list/)、[TikTok 用户资料](https://dataxapi.com/zh/apis/tiktok/users/get/)、[TikTok 用户搜索](https://dataxapi.com/zh/apis/tiktok/users/search/)、[TikTok 用户作品](https://dataxapi.com/zh/apis/tiktok/users/videos/list/)、[TikTok 视频评论](https://dataxapi.com/zh/apis/tiktok/videos/comments/list/)、[TikTok 视频详情](https://dataxapi.com/zh/apis/tiktok/videos/get/)、[TikTok 视频搜索](https://dataxapi.com/zh/apis/tiktok/videos/search/)、[TikTok 视频字幕](https://dataxapi.com/zh/apis/tiktok/videos/transcript/get/)、[TikTok 用户粉丝列表](https://dataxapi.com/zh/apis/tiktok/users/followers/list/)、[TikTok 热门话题标签](https://dataxapi.com/zh/apis/tiktok/trends/list/)、[TikTok 用户关注列表](https://dataxapi.com/zh/apis/tiktok/users/following/list/)、[TikTok 推荐流视频](https://dataxapi.com/zh/apis/tiktok/videos/trending/)、[TikTok 音乐详情](https://dataxapi.com/zh/apis/tiktok/music/get/)、[TikTok 音乐下的视频](https://dataxapi.com/zh/apis/tiktok/music/videos/list/)、[TikTok 无水印视频下载地址](https://dataxapi.com/zh/apis/tiktok/videos/media/get/)、[TikTok 达人粉丝国家分布](https://dataxapi.com/zh/apis/tiktok/users/audience/metrics/)、[TikTok 账号所属地区](https://dataxapi.com/zh/apis/tiktok/users/region/get/)、[TikTok 话题榜历史快照](https://dataxapi.com/zh/apis/tiktok/trends/history/list/)

TikTok 创意中心的接口：[TikTok 创意中心热门广告详情](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/get/)、[TikTok 创意中心热门广告逐秒表现](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/metrics/)、[TikTok 创意中心热门广告素材详情](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/get/)、[TikTok 创意中心按国家查热门广告](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/list/)、[TikTok 热门广告搜索（关键词与投放国家）](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/search/)、[TikTok 创意中心热门广告搜索](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/search/)

TikTok Shop的接口：[TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/)、[TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list/)、[TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/)、[TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list/)、[TikTok Shop 类目列表](https://dataxapi.com/zh/apis/tiktok/shop/categories/list/)、[TikTok Shop 类目商品](https://dataxapi.com/zh/apis/tiktok/shop/categories/products/list/)、[TikTok Shop 达人带货数据](https://dataxapi.com/zh/apis/tiktok/shop/creators/get/)、[TikTok Shop 达人橱窗商品](https://dataxapi.com/zh/apis/tiktok/shop/creators/products/list/)、[TikTok Shop 搜索联想词](https://dataxapi.com/zh/apis/tiktok/shop/keywords/related/)、[TikTok Shop 商品规格价格](https://dataxapi.com/zh/apis/tiktok/shop/products/skus/list/)、[TikTok Shop 热销榜](https://dataxapi.com/zh/apis/tiktok/shop/products/trending/)

相关：[TikTok的全部接口](https://dataxapi.com/zh/apis/tiktok/)、[社交媒体数据](https://dataxapi.com/zh/categories/social/)、[话题榜快照对象的字段](https://dataxapi.com/zh/docs/objects/hashtag_snapshot/)

## 常见问题

### TikTok 话题榜历史快照 API 多少钱？

$0.0020 一次。一次调用（一页）最高扣费 $0.0020。带 limit 一次请求最多翻 2 页、$0.0040。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 50 条。每页条数由平台决定；带 limit 一次请求可以多拿几页，最多 2 页，每翻一页按一次调用收费（$0.002），最多 $0.004。取下一页时把 page.next_cursor 作为 cursor 带上；游标有效期 1 小时。最后一页的 page.has_more 是 false。

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/apis/tiktok/trends/history/list/)
