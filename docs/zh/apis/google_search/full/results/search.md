# Google 搜索结果整页（SERP）API

一次取 Google 美国搜索结果整页：自然结果和名次，加上大家还在问、相关搜索、视频和商品。每次取一个对象；$0.00138 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/google_search/full/results/search`
- 编号：`google_search.full.results.search`
- 也叫：谷歌搜索结果页、谷歌完整搜索结果页
- 价格：$0.00138 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：1 个对象, 一个搜索结果页对象
- 返回搜索结果页，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=google_search.full.results.search&params=%7B%22query%22%3A%22coffee+grinder%22%7D)
- 英文名：[Google SERP API](https://dataxapi.com/apis/google_search/full/results/search/)

## 能拿到什么

数字、价格和日期录制于 2026-12-18 09:12 UTC，名称和文字为示意。

| 字段 | 内容 |
| --- | --- |
| 搜索词 | coffee grinder |
| 相关搜索 | coffee grinder for espresso、manual coffee grinder |
| 相关问题 | What grind size works for espresso?、How do I clean a burr grinder? |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `query` | 文本 | 是 | 搜索词。示例：`coffee grinder`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.item` 是一个搜索结果页对象。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `query` | 文本 | 搜索词。 | `compact` | 有 |
| `results` | 对象列表 | 自然结果。 | `compact` | 有 |
| `results[].position` | 整数 | 位置。 | `compact` | 有 |
| `results[].title` | 文本 | 标题。 | `compact` | 有 |
| `results[].url` | 链接 | 链接。 | `compact` | 有 |
| `results[].domain` | 文本 | 域名。 | `compact` | 有 |
| `results[].snippet` | 文本 | 摘要。 | `compact` | 有 |
| `results[].published_at` | 文本 | 日期。 | `compact` | 有 |
| `features` | 对象列表 | 搜索引擎自带板块。 | `compact` | 有 |
| `features[].type` | 文本 | 板块类型。 | `compact` | 有 |
| `features[].title` | 文本 | 标题。 | `compact` | 有 |
| `features[].url` | 链接 | 链接。 | `compact` | 有 |
| `ads` | 对象列表 | 广告。 | `compact` | 看请求形式 |
| `ads[].position` | 整数 | 位置。 | `compact` | 看请求形式 |
| `ads[].title` | 文本 | 标题。 | `compact` | 看请求形式 |
| `ads[].url` | 链接 | 链接。 | `compact` | 看请求形式 |
| `ads[].advertiser` | 文本 | 广告主。 | `compact` | 看请求形式 |
| `ads[].text` | 文本 | 正文。 | `compact` | 看请求形式 |
| `ads[].block` | 文本 | 所在区域。 | `compact` | 看请求形式 |
| `ads[].sitelinks` | 文本列表 | 子链接。 | `compact` | 看请求形式 |
| `ads[].badges` | 文本列表 | 标记。 | `compact` | 看请求形式 |
| `related_searches` | 文本列表 | 相关搜索。 | `compact` | 有 |
| `people_also_ask` | 文本列表 | 相关问题。 | `compact` | 有 |
| `videos` | 对象列表 | 视频。 | `compact` | 有 |
| `videos[].position` | 整数 | 位置。 | `compact` | 有 |
| `videos[].title` | 文本 | 标题。 | `compact` | 有 |
| `videos[].url` | 链接 | 链接。 | `compact` | 有 |
| `videos[].platform` | 文本 | 平台。 | `compact` | 有 |
| `videos[].author` | 文本 | 作者。 | `compact` | 有 |
| `videos[].published_at` | 文本 | 日期。 | `compact` | 有 |
| `videos[].duration_seconds` | 整数 | 时长（秒）。 | `compact` | 有 |
| `products` | 对象列表 | 商品。 | `compact` | 有 |
| `products[].position` | 整数 | 位置。 | `compact` | 有 |
| `products[].title` | 文本 | 标题。 | `compact` | 有 |
| `products[].url` | 链接 | 链接。 | `compact` | 有 |
| `products[].product_id` | 文本 | 商品编号。 | `compact` | 有 |
| `products[].price` | 数字 | 价格。 | `compact` | 有 |
| `products[].price_text` | 文本 | 原始价格文字。 | `compact` | 有 |
| `products[].original_price` | 数字 | 原价。 | `compact` | 有 |
| `products[].currency` | 文本 | 币种。 | `compact` | 有 |
| `products[].seller` | 文本 | 卖家。 | `compact` | 有 |
| `products[].brand` | 文本 | 品牌。 | `compact` | 有 |
| `products[].image_url` | 链接 | 图片。 | `compact` | 有 |
| `products[].review_count` | 整数 | 评价数。 | `compact` | 有 |
| `products[].rating` | 数字 | 评分。 | `compact` | 有 |
| `products[].sponsored` | 是否 | 是否推广位。 | `compact` | 有 |
| `ai_summary` | 对象 | AI 摘要。 | `compact` | 看请求形式 |
| `ai_summary.text` | 文本 | 正文。 | `compact` | 看请求形式 |
| `ai_summary.citations` | 对象列表 | 来源。 | `compact` | 看请求形式 |
| `ai_summary.citations[].title` | 文本 | 标题。 | `compact` | 看请求形式 |
| `ai_summary.citations[].url` | 链接 | 链接。 | `compact` | 看请求形式 |
| `ai_summary.citations[].usage` | 文本 | 用途。 | `compact` | 看请求形式 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

带 `query` 时：不返回 `ads`、`ai_summary`。

每条数据的典型体积：`compact` 8.3 KB、`standard` 8.3 KB、`full` 8.3 KB（按 2026-12-18 09:12 UTC 录下的那次返回量的）。

## 翻页

每次取一个对象，不翻页。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.00138，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.00138 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

价格读取于 2026-12-30 06:16 UTC，按价目版本 196，2026-12-29 21:33 UTC 起生效；在 Playground 里运行前会再读一次当前价格。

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
curl -G "https://api.dataxapi.com/v1/google_search/full/results/search" \
  --data-urlencode "query=coffee grinder" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_search.full.results.search(query="coffee grinder")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google_search.full.results.search({ query: "coffee grinder" });
console.log(result.data.item);
```

### 命令行

```bash
dataxapi call google_search.full.results.search 'query=coffee grinder'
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `google_search.full.results.search`。

## 返回

### 200

取自 2026-12-18 09:12 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 8.6 KB（精简 8.6 KB，完整 8.6 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "74be5c9f-8e03-4dcb-a799-653489e1f3c0",
  "data": {
    "item": {
      "query": "coffee grinder",
      "results": [
        {
          "position": 1,
          "title": "How to choose a manual coffee grinder",
          "url": "https://dailybrew.example.org/results/coffee-grinder",
          "domain": "dailybrew.example.org",
          "snippet": "Compare burr materials, grind consistency and capacity for home brewing.",
          "published_at": null
        },
        {
          "position": 2,
          "title": "How to choose a electric coffee grinder",
          "url": "https://millworks.example.org/results/coffee-grinder",
          "domain": "millworks.example.org",
          "snippet": "Compare burr materials, grind consistency and capacity for home brewing.",
          "published_at": null
        },
        // … 另有 5 条
      ],
      "features": [],
      "related_searches": [
        "coffee grinder for espresso",
        "manual coffee grinder",
        // … 另有 6 条
      ],
      "people_also_ask": [
        "What grind size works for espresso?",
        "How do I clean a burr grinder?",
        // … 另有 6 条
      ],
      "videos": [
        {
          "position": 1,
          "title": "How to choose a manual coffee grinder",
          "url": "https://dailybrew.example.org/videos/coffee-grinder",
          "platform": "Brew Clips",
          "author": "Daily Brew",
          "published_at": "2026-09-24",
          "duration_seconds": 384
        },
        {
          "position": 2,
          "title": "How to choose a electric coffee grinder",
          "url": "https://millworks.example.org/videos/coffee-grinder",
          "platform": "Brew Clips",
          "author": "Mill Works",
          "published_at": "2026-10-12",
          "duration_seconds": 931
        },
        // … 另有 1 条
      ],
      "products": [
        {
          "position": 1,
          "title": "Manual Burr Coffee Grinder",
          "url": null,
          "product_id": null,
          "price": 43.99,
          "price_text": "$43.99",
          "original_price": null,
          "currency": "USD",
          "seller": "Daily Brew",
          "brand": null,
          "image_url": null,
          "review_count": null,
          "rating": null,
          "sponsored": null
        },
        {
          "position": 2,
          "title": "Electric Burr Coffee Grinder",
          "url": null,
          "product_id": null,
          "price": 12.58,
          "price_text": "$12.58",
          "original_price": null,
          "currency": "USD",
          "seller": "Mill Works",
          "brand": null,
          "image_url": null,
          "review_count": null,
          "rating": null,
          "sponsored": null
        },
        // … 另有 14 条
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.full.results.search",
    "result_status": "complete",
    "fetched_at": "2026-12-18T09:12:06.534Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "ads": "capability", "ai_summary": "capability" },
    "billing": {
      "amount": "0.00138",
      "currency": "USD",
      "balance_after": "9.99862"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "90970f1e-f1b6-48ff-8a0b-d665b940f990",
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
  "request_id": "d9f55441-c342-4a50-9db5-01c836a07300",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.00138",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.00138). Top up at top_up_url: $10 at least, about 7,246 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.00138）。到 top_up_url 充值：最低 $10，按这次的价格约够 7,246 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "22086420-7924-4421-b122-2ab609004125",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/google_search/full/results/search.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `google_search.full.results.search`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/google_search/full/results/search.md，然后帮我用 DataXAPI 的接口 google_search.full.results.search（Google 搜索结果整页（SERP））。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fgoogle_search%2Ffull%2Fresults%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20google_search.full.results.search%EF%BC%88Google%20%E6%90%9C%E7%B4%A2%E7%BB%93%E6%9E%9C%E6%95%B4%E9%A1%B5%EF%BC%88SERP%EF%BC%89%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Fgoogle_search%2Ffull%2Fresults%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20google_search.full.results.search%EF%BC%88Google%20%E6%90%9C%E7%B4%A2%E7%BB%93%E6%9E%9C%E6%95%B4%E9%A1%B5%EF%BC%88SERP%EF%BC%89%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 网页搜索与抓取数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、电商、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的网页搜索与抓取数据：[必应搜索结果整页（SERP）](https://dataxapi.com/zh/apis/bing/full/results/search/)、[Naver 搜索结果](https://dataxapi.com/zh/apis/naver/results/search/)、[雅虎搜索结果](https://dataxapi.com/zh/apis/yahoo/results/search/)、[网页转 Markdown](https://dataxapi.com/zh/apis/web/pages/get/)

Google 搜索的接口：[Google 搜索并读取网页正文](https://dataxapi.com/zh/apis/google_search/sources/search/)、[Google 搜索结果](https://dataxapi.com/zh/apis/google_search/results/search/)、[Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related/)、[Google 图片搜索](https://dataxapi.com/zh/apis/google_search/images/search/)、[Google 学术搜索](https://dataxapi.com/zh/apis/google_search/scholar/search/)、[Google 专利搜索](https://dataxapi.com/zh/apis/google_search/patents/search/)、[Google 本地商户结果](https://dataxapi.com/zh/apis/google_search/local_results/search/)、[Google 新闻搜索](https://dataxapi.com/zh/apis/google_search/news/search/)、[Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history/)、[Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list/)、[Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list/)、[Google 航班搜索](https://dataxapi.com/zh/apis/google_search/flights/search/)、[Google 航班价格日历](https://dataxapi.com/zh/apis/google_search/flights/calendar/list/)、[Google 酒店搜索](https://dataxapi.com/zh/apis/google_search/hotels/search/)、[Google 酒店详情与报价](https://dataxapi.com/zh/apis/google_search/hotels/get/)、[Google 职位搜索](https://dataxapi.com/zh/apis/google_search/jobs/search/)、[Google AI 概览（AI Overviews）](https://dataxapi.com/zh/apis/google_search/ai_overviews/get/)、[Google AI 模式回答（AI Mode）](https://dataxapi.com/zh/apis/google_search/ai_mode/get/)、[Google AI 概览（完整档）](https://dataxapi.com/zh/apis/google_search/full/ai_overviews/get/)、[Google 搜索结果整页（SERP）](https://dataxapi.com/zh/apis/google_search/full/results/search/)、[Google 跳转链接还原](https://dataxapi.com/zh/apis/google_search/links/list/)、[Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get/)、[Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list/)、[Google 趋势飙升关联词](https://dataxapi.com/zh/apis/google_search/keywords/rising/list/)、[Google 购物搜索](https://dataxapi.com/zh/apis/google_search/products/search/)、[Google 视频搜索](https://dataxapi.com/zh/apis/google_search/videos/search/)、[Google 以图搜图](https://dataxapi.com/zh/apis/google_search/lens/search/)

怎么做和常见问题：[Google 搜索结果 API 多少钱：5 家按每月 1 万次对比](https://dataxapi.com/zh/compare/google-serp-apis/)

相关：[Google 搜索的全部接口](https://dataxapi.com/zh/apis/google_search/)、[网页搜索与抓取数据](https://dataxapi.com/zh/categories/web-search/)、[搜索结果页对象的字段](https://dataxapi.com/zh/docs/objects/search_page/)

## 常见问题

### Google 搜索结果整页（SERP） API 多少钱？

$0.00138 一次。单次最高扣费 $0.00138。

### 什么情况下不收费？

出错和超时不收费。

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/apis/google_search/full/results/search/)
