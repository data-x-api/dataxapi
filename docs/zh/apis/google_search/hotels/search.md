# Google 酒店搜索 API

在 Google 酒店上按地点和入住日期查酒店：每家给每晚价和总价、评分、评价数、星级、设施、位置和图片，一次约 20 家。每次约 20 条，最多 40 条；$0.0030 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/google_search/hotels/search`
- 编号：`google_search.hotels.search`
- 也叫：查酒店、酒店、酒店搜索、酒店价格、谷歌酒店
- 价格：$0.0030 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页最多 40 条, 一次给全，不翻页
- 返回酒店，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=google_search.hotels.search&params=%7B%22query%22%3A%22hotels+in+Lisbon%22%2C%22check_in%22%3A%222027-03-10%22%2C%22check_out%22%3A%222027-03-12%22%7D)
- 英文名：[Google Hotels search API](https://dataxapi.com/apis/google_search/hotels/search/)

## 能拿到什么

2026-12-26 13:48 UTC 录下的真实返回，这里是前 7 行。

| 字段 | 值 |
| --- | --- |
| price_per_night | 71 |
| total_price | 142 |
| rating | 4.5 |
| review_count | 609 |
| latitude | 38.71 |
| longitude | -9.14 |
| amenities[] | Free breakfast |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `query` | 文本 | 是 | 地点或酒店名，如 上海外滩酒店。示例：`hotels in Lisbon`。 |
| `check_in` | 文本 | 是 | 入住日期，写成 2027-03-10，不能是过去的日子。示例：`2027-03-10`。 |
| `check_out` | 文本 | 是 | 退房日期，要晚于入住日期，最多住 30 晚。示例：`2027-03-12`。 |
| `region` | 文本 |  | 从哪个国家看价格，两位大写代码，默认 US；不支持 HK 和 TW。示例：`GB`。 |
| `adults` | 整数 |  | 几个成人住一间，1 到 6，默认 2。示例：`1`。 |
| `currency` | 文本 |  | 价格用什么币种，默认 USD。能选 USD、EUR、GBP、JPY、HKD、SGD、AUD、NZD、CHF、SEK、NOK、DKK、PLN、CZK、HUF、TRY、RUB、INR、THB、MYR、AED、SAR、ZAR、BRL、MXN；要人民币价，用酒店详情接口查那一家。示例：`EUR`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是酒店对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `id` | 文本 | 酒店编号，查详情和各渠道报价用。 | `compact` | 有 |
| `name` | 文本 | 酒店名。 | `compact` | 有 |
| `price_per_night` | 数字 | 每晚的最低价；这几天没有报价为 null。 | `compact` | 有 |
| `total_price` | 数字 | 所选几晚的总价。 | `compact` | 有 |
| `currency` | 文本 | 价格的币种。 | `compact` | 有 |
| `rating` | 数字 | Google 评分，满分 5。 | `compact` | 有 |
| `review_count` | 整数 | 评价数。 | `compact` | 有 |
| `stars` | 整数 | 几星级；没有星级为 null。 | `compact` | 有 |
| `description` | 文本 | 一句话介绍。 | `compact` | 有 |
| `address` | 文本 | 地址。 | `compact` | 这个接口不提供 |
| `phone` | 文本 | 电话。 | `compact` | 这个接口不提供 |
| `website` | 链接 | 官网。 | `compact` | 这个接口不提供 |
| `check_in_time` | 文本 | 几点后可入住。 | `compact` | 这个接口不提供 |
| `check_out_time` | 文本 | 几点前退房。 | `compact` | 这个接口不提供 |
| `latitude` | 数字 | 纬度。 | `standard` | 有 |
| `longitude` | 数字 | 经度。 | `standard` | 有 |
| `amenities` | 文本列表 | 设施。 | `compact` | 有 |
| `images` | 链接列表 | 图片。 | `standard` | 有 |
| `offers` | 对象列表 | 各个渠道的报价。 | `compact` | 这个接口不提供 |
| `offers[].site` | 文本 | 渠道。 | `compact` | 这个接口不提供 |
| `offers[].price_per_night` | 数字 | 每晚价格。 | `compact` | 这个接口不提供 |
| `offers[].total_price` | 数字 | 总价。 | `compact` | 这个接口不提供 |
| `offers[].url` | 链接 | 预订链接。 | `standard` | 这个接口不提供 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

每条数据的典型体积：`compact` 443 B、`standard` 2.5 KB、`full` 2.5 KB（按 2026-12-26 13:48 UTC 录下的那次返回量的）。

## 翻页

每页约 20 条，最多 40 条。每页条数由平台决定，不收 `limit`。

一次给全，不发游标。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.0030，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.0030 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2027-01-02 06:34 UTC，按价目版本 202，2027-01-01 17:10 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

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
curl -G "https://api.dataxapi.com/v1/google_search/hotels/search" \
  --data-urlencode "query=hotels in Lisbon" \
  --data-urlencode "check_in=2027-03-10" \
  --data-urlencode "check_out=2027-03-12" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_search.hotels.search(query="hotels in Lisbon", check_in="2027-03-10", check_out="2027-03-12")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google_search.hotels.search({ query: "hotels in Lisbon", check_in: "2027-03-10", check_out: "2027-03-12" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call google_search.hotels.search 'query=hotels in Lisbon' check_in=2027-03-10 check_out=2027-03-12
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `google_search.hotels.search`。

## 返回

### 200

取自 2026-12-26 13:48 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 50.3 KB（精简 9.2 KB，完整 50.3 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "1dc7c653-e4ac-41f2-9383-b8ee31bfdc73",
  "data": {
    "items": [
      {
        "id": "ChgIexampleexampleexampleexampleexample",
        "name": "Harbour View Hotel",
        "price_per_night": 71,
        "total_price": 142,
        "currency": "USD",
        "rating": 4.5,
        "review_count": 609,
        "stars": null,
        "description": "Quiet rooms by the river, with breakfast and a roof terrace.",
        "latitude": 38.7130722,
        "longitude": -9.140006600000001,
        "amenities": [
          "Free breakfast",
          "Free Wi-Fi",
          // … 另有 7 条
        ],
        "images": [
          "https://harbour-view.example.com/room.jpg",
          "https://harbour-view.example.com/room.jpg",
          // … 另有 7 条
        ]
      },
      // … 另有 19 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.hotels.search",
    "result_status": "complete",
    "fetched_at": "2026-12-26T13:48:27.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "address": "capability",
      "phone": "capability",
      "website": "capability",
      "check_in_time": "capability",
      "check_out_time": "capability",
      "offers": "capability"
    },
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

### 空结果

取自 2026-12-26 13:48 UTC 录下的真实返回。请求号和余额是示意。

返回大小：标准档 557 B（精简 557 B，完整 557 B）。

```jsonc
{
  "code": "ok",
  "request_id": "dd06d2e8-0d61-46b8-97f0-db88edd841fa",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.hotels.search",
    "result_status": "empty",
    "fetched_at": "2026-12-26T13:48:27.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "address": "capability",
      "phone": "capability",
      "website": "capability",
      "check_in_time": "capability",
      "check_out_time": "capability",
      "offers": "capability"
    },
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "4e7336d5-c780-4bde-8bd2-198920f60358",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": [
    "query is required",
    "check_in is required",
    "check_out is required"
  ],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

按规范写的示例，不是录下的返回。

```json
{
  "code": "insufficient_balance",
  "request_id": "e18513d2-9459-4a76-98e5-51b38e884f75",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.003",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.003). Top up at top_up_url: $10 at least, about 3,333 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.003）。到 top_up_url 充值：最低 $10，按这次的价格约够 3,333 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "138b38a7-a6f3-4ecb-9494-133af8b1f70a",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/google_search/hotels/search.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `google_search.hotels.search`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/google_search/hotels/search.md，然后帮我用 DataXAPI 的接口 google_search.hotels.search（Google 酒店搜索）。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fgoogle_search%2Fhotels%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20google_search.hotels.search%EF%BC%88Google%20%E9%85%92%E5%BA%97%E6%90%9C%E7%B4%A2%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fgoogle_search%2Fhotels%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20google_search.hotels.search%EF%BC%88Google%20%E9%85%92%E5%BA%97%E6%90%9C%E7%B4%A2%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 网页搜索与抓取数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的网页搜索与抓取数据：[网页转 Markdown](https://dataxapi.com/zh/apis/web/pages/get/)、[网页 HTML 抓取](https://dataxapi.com/zh/apis/web/html/get/)、[整站网页正文抓取](https://dataxapi.com/zh/apis/web/pages/list/)、[网站链接发现](https://dataxapi.com/zh/apis/web/urls/list/)

Google 搜索的接口：[Google 搜索并读取网页正文](https://dataxapi.com/zh/apis/google_search/sources/search/)、[Google 搜索结果](https://dataxapi.com/zh/apis/google_search/results/search/)、[Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related/)、[Google 图片搜索](https://dataxapi.com/zh/apis/google_search/images/search/)、[Google 学术搜索](https://dataxapi.com/zh/apis/google_search/scholar/search/)、[Google 专利搜索](https://dataxapi.com/zh/apis/google_search/patents/search/)、[Google 本地商户结果](https://dataxapi.com/zh/apis/google_search/local_results/search/)、[Google 新闻搜索](https://dataxapi.com/zh/apis/google_search/news/search/)、[Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history/)、[Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list/)、[Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list/)、[Google 航班搜索](https://dataxapi.com/zh/apis/google_search/flights/search/)、[Google 航班价格日历](https://dataxapi.com/zh/apis/google_search/flights/calendar/list/)、[Google 酒店搜索](https://dataxapi.com/zh/apis/google_search/hotels/search/)、[Google 酒店详情与报价](https://dataxapi.com/zh/apis/google_search/hotels/get/)、[Google 职位搜索](https://dataxapi.com/zh/apis/google_search/jobs/search/)、[Google AI 概览（AI Overviews）](https://dataxapi.com/zh/apis/google_search/ai_overviews/get/)、[Google AI 模式回答（AI Mode）](https://dataxapi.com/zh/apis/google_search/ai_mode/get/)、[Google AI 概览（完整档）](https://dataxapi.com/zh/apis/google_search/full/ai_overviews/get/)、[Google 搜索结果整页（SERP）](https://dataxapi.com/zh/apis/google_search/full/results/search/)、[Google 跳转链接还原](https://dataxapi.com/zh/apis/google_search/links/list/)、[Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get/)、[Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list/)、[Google 趋势飙升关联词](https://dataxapi.com/zh/apis/google_search/keywords/rising/list/)、[Google 购物搜索](https://dataxapi.com/zh/apis/google_search/products/search/)、[Google 视频搜索](https://dataxapi.com/zh/apis/google_search/videos/search/)、[Google 以图搜图](https://dataxapi.com/zh/apis/google_search/lens/search/)

相关：[Google 搜索的全部接口](https://dataxapi.com/zh/apis/google_search/)、[网页搜索与抓取数据](https://dataxapi.com/zh/categories/web-search/)、[酒店对象的字段](https://dataxapi.com/zh/docs/objects/hotel/)

## 常见问题

### Google 酒店搜索 API 多少钱？

$0.0030 一次。单次最高扣费 $0.0030。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页约 20 条，最多 40 条。每页条数由平台决定，不收 limit。一次给全，不发游标。

---

最后核对于 2027-01-02 06:34 UTC。目录修订号 b69f90945cac4a0f。 [网页版](https://dataxapi.com/zh/apis/google_search/hotels/search/)
