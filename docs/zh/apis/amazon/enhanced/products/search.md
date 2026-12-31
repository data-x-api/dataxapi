# 亚马逊搜索结果（含广告位和排名）API

按关键词取亚马逊美国站搜索结果的排位：名次、是否广告、价格、星级和评价数，一次最多 250 个商品。每次最多 250 条；$0.00594 一次。出错和超时不收费。

- 地址：`GET https://api.dataxapi.com/v1/amazon/enhanced/products/search`
- 编号：`amazon.enhanced.products.search`
- 也叫：亚马逊带赞助标记的商品
- 价格：$0.00594 / 次
- 当前状态不写在这一页上（页面是快照），实时读：`GET https://api.dataxapi.com/v1/catalog/status`
- 返回：每页 250 条, 一次给全，不翻页
- 返回含推广位的商品，预览结构，以后可能调整
- [在 Playground 里跑一次](https://dataxapi.com/zh/console/playground/?capability=amazon.enhanced.products.search&params=%7B%22query%22%3A%22coffee+grinder%22%7D)
- 英文名：[Amazon search results with sponsored slots API](https://dataxapi.com/apis/amazon/enhanced/products/search/)

## 能拿到什么

2026-12-18 09:15 UTC 录下的真实返回，这里是前 5 行。

| 字段 | 值 |
| --- | --- |
| position | 1 |
| price | 40.84 |
| review_count | 5,300 |
| rating | 4.3 |
| sponsored | false |

## 参数

| 参数 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `query` | 文本 | 是 | 搜索词。示例：`coffee grinder`。 |
| `view` | 文本 |  | 返回档位。三档价格相同。取值：`compact`、`standard`（默认）、`full`。 |
| `fields` | 文本列表 |  | 只要这些字段。按路径写，例如 `author.name`。 |

## 返回字段

`data.items` 是含推广位的商品对象的列表。预览：结构可能调整，改之前会公告。

返回分三档：精简 `compact`（最常用的字段，长文本截短）、标准 `standard`（默认，全部标准字段）、完整 `full`（再加 `ext`，也就是这个平台特有的字段）。字段从表里写的那一档起出现，更大的档位也带。

| 字段 | 类型 | 说明 | 起始档位 | 这个接口 |
| --- | --- | --- | --- | --- |
| `position` | 整数 | 位置。 | `compact` | 有 |
| `title` | 文本 | 标题。 | `compact` | 有 |
| `url` | 链接 | 链接。 | `compact` | 有 |
| `product_id` | 文本 | 商品编号。 | `compact` | 有 |
| `price` | 数字 | 价格。 | `compact` | 有 |
| `price_text` | 文本 | 原始价格文字。 | `compact` | 有 |
| `original_price` | 数字 | 原价。 | `compact` | 看请求形式 |
| `currency` | 文本 | 币种。 | `compact` | 有 |
| `seller` | 文本 | 卖家。 | `compact` | 看请求形式 |
| `brand` | 文本 | 品牌。 | `compact` | 看请求形式 |
| `image_url` | 链接 | 图片。 | `compact` | 看请求形式 |
| `review_count` | 整数 | 评价数。 | `compact` | 有 |
| `rating` | 数字 | 评分。 | `compact` | 有 |
| `sponsored` | 是否 | 是否推广位。 | `compact` | 有 |
| `approximate` | 对象列表 | 这一条里哪些数是约数或下限；都是准确值时不出现。 | `compact` | 有 |
| `approximate[].field` | 文本 | 字段的路径，如 metrics.views。 | `compact` | 有 |
| `approximate[].kind` | 文本 | 约数，还是下限。取值：`approximate`、`lower_bound`。 | `compact` | 有 |

某一条本来就没有这个值时，字段给 `null`。这个接口给不了的字段不出现，统一列在 `meta.unavailable`。

带 `query` 时：不返回 `brand`、`image_url`、`seller`、`original_price`。

每条数据的典型体积：`compact` 262 B、`standard` 262 B、`full` 262 B（按 2026-12-18 09:15 UTC 录下的那次返回量的）。

## 翻页

每页 250 条。每页条数由平台决定，不收 `limit`。

一次给全，不发游标。

## 什么时候收费

| 情况 | 收费 |
| --- | --- |
| 返回了数据 | $0.00594，每次调用收一次 |
| 参数不合法、出错、超时 | 不收费 |
| 单次最高扣费 | $0.00594 (带 `X-Max-Price` 可以设自己的上限，超过就不执行) |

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
curl -G "https://api.dataxapi.com/v1/amazon/enhanced/products/search" \
  --data-urlencode "query=coffee grinder" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.amazon.enhanced.products.search(query="coffee grinder")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.amazon.enhanced.products.search({ query: "coffee grinder" });
console.log(result.data.items);
```

### 命令行

```bash
dataxapi call amazon.enhanced.products.search 'query=coffee grinder'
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

把这段加进你的 MCP 客户端，然后让你的 AI 调用 `amazon.enhanced.products.search`。

## 返回

### 200

取自 2026-12-18 09:15 UTC 录下的真实返回。名字、正文和编号是示例，链接也是，都不是录到的原文（页面不展示任何人的个人信息）；数字是原样。长列表做了截断。请求号、游标和余额是示意。

返回大小：标准档 27.1 KB（精简 27.1 KB，完整 27.1 KB）。

```jsonc
{
  "code": "ok",
  "request_id": "99c548ff-dcbf-464f-936c-bb991373c04c",
  "data": {
    "items": [
      {
        "position": 1,
        "title": "Coffee Grinder",
        "url": "https://shop.example.org/products/B0VVCDY4XX",
        "product_id": "B0VVCDY4XX",
        "price": 40.84,
        "price_text": "$40.84",
        "currency": "USD",
        "review_count": 5300,
        "rating": 4.3,
        "sponsored": false
      },
      // … 另有 103 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 104
  },
  "warnings": [],
  "meta": {
    "capability": "amazon.enhanced.products.search",
    "result_status": "complete",
    "fetched_at": "2026-12-18T09:15:47.127Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "brand": "capability",
      "image_url": "capability",
      "seller": "capability",
      "original_price": "capability"
    },
    "billing": {
      "amount": "0.00594",
      "currency": "USD",
      "balance_after": "9.99406"
    }
  }
}
```

### 400

按规范写的示例，不是录下的返回。

```json
{
  "code": "invalid_params",
  "request_id": "c67a67f5-7b81-4af0-868c-d545b112f0d6",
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
  "request_id": "1fcbb77d-e1e0-4ca0-9060-1c45458db122",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.00594",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.00594). Top up at top_up_url: $10 at least, about 1,683 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.00594）。到 top_up_url 充值：最低 $10，按这次的价格约够 1,683 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

按规范写的示例，不是录下的返回。

```json
{
  "code": "upstream_failed",
  "request_id": "4e34c18e-734c-4f46-ae48-4117fb434b8b",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[这份示例的 JSON 文件](https://dataxapi.com/apis/amazon/enhanced/products/search.example.json)

## 在你的 AI 里用它

`dataxapi setup` 给这台电脑上的 AI 代理（Claude Code、Codex、Cursor）装好 DataXAPI 的 MCP 服务和基础技能。Key 从环境变量 DATAXAPI_API_KEY 读，不写进任何文件。

MCP 服务地址：`https://api.dataxapi.com/mcp`。你的客户端要填的配置在本页请求示例的“MCP”页签里；接好后让你的 AI 调用 `amazon.enhanced.products.search`。

或者把这段话贴给任意一个 AI：

> 读一下 https://dataxapi.com/zh/apis/amazon/enhanced/products/search.md，然后帮我用 DataXAPI 的接口 amazon.enhanced.products.search（亚马逊搜索结果（含广告位和排名））。

[在 ChatGPT 里打开](https://chatgpt.com/?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Famazon%2Fenhanced%2Fproducts%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20amazon.enhanced.products.search%EF%BC%88%E4%BA%9A%E9%A9%AC%E9%80%8A%E6%90%9C%E7%B4%A2%E7%BB%93%E6%9E%9C%EF%BC%88%E5%90%AB%E5%B9%BF%E5%91%8A%E4%BD%8D%E5%92%8C%E6%8E%92%E5%90%8D%EF%BC%89%EF%BC%89%E3%80%82) · [在 Claude 里打开](https://claude.ai/new?q=%E8%AF%BB%E4%B8%80%E4%B8%8B%20https%3A%2F%2Fdataxapi.com%2Fzh%2Fapis%2Famazon%2Fenhanced%2Fproducts%2Fsearch.md%EF%BC%8C%E7%84%B6%E5%90%8E%E5%B8%AE%E6%88%91%E7%94%A8%20DataXAPI%20%E7%9A%84%E6%8E%A5%E5%8F%A3%20amazon.enhanced.products.search%EF%BC%88%E4%BA%9A%E9%A9%AC%E9%80%8A%E6%90%9C%E7%B4%A2%E7%BB%93%E6%9E%9C%EF%BC%88%E5%90%AB%E5%B9%BF%E5%91%8A%E4%BD%8D%E5%92%8C%E6%8E%92%E5%90%8D%EF%BC%89%EF%BC%89%E3%80%82)

## 相关

这是 DataXAPI 电商数据的一部分。同一把 Key 还能用：社交媒体、达人、广告、网页搜索与抓取、SEO 与网站流量、AI 搜索与 GEO、应用与点评、招聘与房产、AI 生图与视频。

其他平台的电商数据：[TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/)、[TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list/)、[TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/)、[TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list/)、[小红书商品详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/get/)、[小红书商品评价](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/reviews/list/)、[小红书商品搜索](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/search/)、[抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search/)、[抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get/)、[抖音商品评价](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list/)、[Google 地图地点搜索](https://dataxapi.com/zh/apis/google_maps/places/search/)、[Google 地图地点详情](https://dataxapi.com/zh/apis/google_maps/places/get/)、[Google 地图地点评价](https://dataxapi.com/zh/apis/google_maps/places/reviews/list/)、[Google 地图周边搜索](https://dataxapi.com/zh/apis/google_maps/places/nearby/search/)、[阿里巴巴国际站商品搜索](https://dataxapi.com/zh/apis/alibaba/products/search/)、[1688 商品详情](https://dataxapi.com/zh/apis/alibaba_1688/products/get/)、[1688 以图搜货](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search/)、[1688 商品评价](https://dataxapi.com/zh/apis/alibaba_1688/products/reviews/list/)、[1688 货源搜索](https://dataxapi.com/zh/apis/alibaba_1688/products/search/)、[速卖通商品详情](https://dataxapi.com/zh/apis/aliexpress/products/get/)、[速卖通商品评价](https://dataxapi.com/zh/apis/aliexpress/products/reviews/list/)、[速卖通商品搜索](https://dataxapi.com/zh/apis/aliexpress/products/search/)、[eBay 在售商品搜索](https://dataxapi.com/zh/apis/ebay/products/search/)

亚马逊的接口：[亚马逊商品详情](https://dataxapi.com/zh/apis/amazon/products/get/)、[亚马逊跟卖报价](https://dataxapi.com/zh/apis/amazon/products/offers/list/)、[亚马逊商品评价](https://dataxapi.com/zh/apis/amazon/products/reviews/list/)、[亚马逊商品搜索](https://dataxapi.com/zh/apis/amazon/products/search/)、[亚马逊库存查询](https://dataxapi.com/zh/apis/amazon/products/stock/get/)、[亚马逊热销榜（Best Sellers）](https://dataxapi.com/zh/apis/amazon/products/trending/)、[亚马逊 AI 购物助手回答](https://dataxapi.com/zh/apis/amazon/assistant/get/)、[亚马逊搜索结果（含广告位和排名）](https://dataxapi.com/zh/apis/amazon/enhanced/products/search/)

怎么做和常见问题：[怎么监控亚马逊竞品：价格、跟卖和搜索排名一起看](https://dataxapi.com/zh/guides/track-amazon-competitor-prices/)、[怎么从 1688 找货，再算亚马逊上能不能卖](https://dataxapi.com/zh/guides/source-on-1688-and-check-amazon-prices/)、[怎么让 AI 自动跨平台比价？一句话查六个电商平台](https://dataxapi.com/zh/answers/compare-prices-across-marketplaces-with-ai/)、[竞品价格监控用什么接口？按次付费，一个月多少钱](https://dataxapi.com/zh/answers/competitor-price-monitoring-api/)、[有没有一个 API 能同时查亚马逊、沃尔玛、eBay、Temu、Shopee？](https://dataxapi.com/zh/answers/one-api-for-amazon-walmart-ebay-temu-shopee/)、[亚马逊商品数据 API 多少钱：5 家按每月 1 万次对比](https://dataxapi.com/zh/compare/amazon-product-data-apis/)、[电商商品数据 API 怎么选：9 家的平台和价格对比（2026）](https://dataxapi.com/zh/compare/ecommerce-product-data-apis/)

相关：[亚马逊的全部接口](https://dataxapi.com/zh/apis/amazon/)、[电商数据](https://dataxapi.com/zh/categories/commerce/)、[含推广位的商品对象的字段](https://dataxapi.com/zh/docs/objects/enhanced_product/)

## 常见问题

### 亚马逊搜索结果（含广告位和排名） API 多少钱？

$0.00594 一次。单次最高扣费 $0.00594。

### 什么情况下不收费？

出错和超时不收费。

### 一次返回多少条？怎么翻页？

每页 250 条。每页条数由平台决定，不收 limit。一次给全，不发游标。

---

最后核对于 2026-12-31 06:19 UTC。目录修订号 d47997e3f68b38b0。 [网页版](https://dataxapi.com/zh/apis/amazon/enhanced/products/search/)
