# 1688 product search API

Search 1688 wholesale offers by keyword: up to 60 a page with CNY price, seller and offer ID, each offer once, and with view=full the minimum order. Up to 60 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/alibaba_1688/products/search`
- ID: `alibaba_1688.products.search`
- Also known as: 1688 sellers, 1688 wholesale product search
- Price: $0.0020 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 60 a page, a page, with a cursor for the next
- Returns product, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=alibaba_1688.products.search&params=%7B%22query%22%3A%22%E6%95%B0%E6%8D%AE%E7%BA%BF%22%7D)
- In Chinese: [1688 货源搜索 API](https://dataxapi.com/zh/apis/alibaba_1688/products/search/)

## What you get

Figures, prices and dates recorded 2026-12-17 21:34 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Title of the product | 数据线 经典款 |
| Current price | 15.27 CNY |
| Name of the shop | 一日好物店 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | Search terms. Example: `数据线`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 60) pages, at most 2, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of product objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID; pass it unchanged to the endpoints that get the product and list its reviews. | `compact` | Yes |
| `url` | link | Link that opens the product. | `compact` | Yes |
| `title` | text | Title of the product. | `compact` | Yes |
| `description` | text | The text of the product's description. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `standard` | Not provided here |
| `price` | amount | Current price; the lowest one when its variants are priced differently. | `compact` | Yes |
| `original_price` | amount | The price before the discount; null when there is none. | `standard` | Not provided here |
| `currency` | text | Currency of the prices, an ISO 4217 code. | `compact` | Yes |
| `images` | list of link | Addresses of the product's pictures. | `standard` | Yes |
| `rating` | number | Buyers' rating, out of 5. | `compact` | Not provided here |
| `metrics` | object | Product counts. | `compact` | Not provided here |
| `metrics.sold` | integer | Units sold. | `compact` | Not provided here |
| `metrics.reviews` | integer | Reviews. | `compact` | Not provided here |
| `shop` | object | The shop that sells it. | `compact` | Yes |
| `shop.id` | text | Shop ID. | `compact` | Not provided here |
| `shop.name` | text | Name of the shop. | `compact` | Yes |
| `ext.minimum_order` | integer | Minimum order quantity. | `full` | Yes |
| `ext.sku_id` | text | Variant ID on the search result. Use the offer ID for detail. | `full` | Yes |
| `ext.placement_type` | text | Listing placement label such as normal, p4p (promoted) or bid. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 333 B, `standard` 431 B, `full` 507 B (measured on the response recorded 2026-12-17 21:34 UTC).

## Paging

60 items a page. The page size is the platform's; with `limit` one request gets several pages, at most 2, each charged as one call ($0.002), so at most $0.004.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 30 minutes. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0020, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0020 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 2 pages: $0.0040 at most; with `X-Max-Price`, only the pages it covers |

Prices as read 2026-12-31 06:19 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

## Errors

Every error has the same structure: `code`, `message`, `charged`, `retry`, `retry_after_seconds`, `param`, `docs_url`.

| HTTP | Code | Meaning | Charged | Retry |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | A parameter is invalid | No | After a fix |
| 400 | `request_not_served` | This combination of parameters cannot be served at present | No | After a fix |
| 400 | `max_price_exceeded` | The most this call could cost is above the limit you set | No | After a fix |
| 400 | `cursor_invalid` | The cursor does not exist | No | No |
| 400 | `cursor_mismatch` | The cursor was issued for another endpoint or other parameters | No | After a fix |
| 401 | `unauthorized` | No credential was sent, or it is invalid, disabled or expired | No | No |
| 402 | `insufficient_balance` | The balance is too low | No | After a fix |
| 402 | `key_budget_exceeded` | This key's spending limit does not cover the call | No | After a fix |
| 402 | `run_budget_exceeded` | This run's amount or call limit does not cover the call | No | No |
| 403 | `account_suspended` | The account is suspended | No | No |
| 403 | `forbidden` | This credential may not use that option | No | No |
| 403 | `key_scope_denied` | This key may not call this endpoint | No | No |
| 404 | `run_not_found` | No run under this run ID | No | No |
| 409 | `call_in_progress` | The call under this idempotency key is still running; ask again with the same key shortly | No | With the same idempotency key |
| 409 | `idempotency_conflict` | This idempotency key was used for a different request | No | After a fix |
| 410 | `cursor_expired` | The cursor expired; start again from the first page | No | No |
| 410 | `run_expired` | This run has expired and starts no more calls | No | No |
| 429 | `rate_limited` | Too many requests, or too many calls in progress | No | Yes |
| 429 | `cost_cap_exceeded` | This account's allowance for today is used up | No | Yes |
| 429 | `uncharged_cost_limit` | Too many of this account's calls today returned nothing and were not charged; endpoints of this kind can be called again tomorrow (UTC) | No | Yes |
| 500 | `settlement_unknown` | Whether this call settled is not known; ask again with the same idempotency key, or look it up by request ID | Unknown: look the call up | With the same idempotency key |
| 500 | `internal_error` | The service failed | No | Yes |
| 502 | `upstream_failed` | No result came back this time and nothing was charged; retry shortly | No | Yes |
| 502 | `cursor_unavailable` | This cursor is unavailable just now; retry later or start again from the first page | No | Yes |
| 503 | `upstream_busy` | Busy just now; retry shortly | No | Yes |
| 503 | `capability_paused` | This endpoint is paused | No | Yes |
| 503 | `overloaded` | The service is busy; retry shortly | No | Yes |
| 504 | `timeout` | The data did not arrive in time; retry with the same idempotency key | No | Yes |

[All error codes](https://dataxapi.com/docs/errors/)

## Request

The key is read from the environment; no key is ever written into a page.

### cURL

```bash
curl -G "https://api.dataxapi.com/v1/alibaba_1688/products/search" \
  --data-urlencode "query=数据线" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.alibaba_1688.products.search(query="数据线")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.alibaba_1688.products.search({ query: "数据线" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call alibaba_1688.products.search 'query=数据线'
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

Add this to your MCP client, then ask your agent to call `alibaba_1688.products.search`.

## Responses

### 200

From a response recorded 2026-12-17 21:34 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 25.8 KB in the standard view (20.0 KB compact, 30.3 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "b790baff-64a6-40d8-9fff-f99c148c47d6",
  "data": {
    "items": [
      {
        "id": "1718775748074976",
        "url": "https://www.dataxapi.com/examples/1718775748074976",
        "title": "数据线 经典款",
        "price": "15.27",
        "currency": "CNY",
        "images": [
          "https://images.dataxapi.com/examples/91be5d8c1d6adf99.jpg"
        ],
        "shop": { "name": "一日好物店" }
      },
      // … 59 more
    ]
  },
  "page": {
    "next_cursor": "c1.-nTxRCUV3A-qApIF9nrI7xUmSljvZBDblrKHfxAq",
    "cursor_expires_at": "2026-12-17T22:04:26.000Z",
    "has_more": true,
    "returned": 60
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.products.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T21:34:26.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop.id": "capability",
      "metrics": "capability"
    },
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

### Empty

From a recording of 2026-12-17 21:34 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 535 B in the standard view (535 B compact, 535 B full).

```jsonc
{
  "code": "ok",
  "request_id": "28b0c869-a0a6-438b-af90-1eb6487df22d",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.products.search",
    "result_status": "empty",
    "fetched_at": "2026-12-17T21:34:26.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop.id": "capability",
      "metrics": "capability"
    },
    "billing": { "amount": "0", "currency": "USD", "balance_after": "10" }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "f7508505-fdc7-4be4-8da5-5eeddb9d1bdd",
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

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "9be8d06e-6340-484e-ba13-3d951a854fa7",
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

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "98cecc58-57e7-4f1d-8251-0df1efb5c3b2",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/alibaba_1688/products/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `alibaba_1688.products.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/alibaba_1688/products/search.md and help me use the DataXAPI endpoint alibaba_1688.products.search (1688 product search).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Falibaba_1688%2Fproducts%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20alibaba_1688.products.search%20%281688%20product%20search%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Falibaba_1688%2Fproducts%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20alibaba_1688.products.search%20%281688%20product%20search%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

The same thing on other platforms: [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/), [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/), [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search/), [Amazon product search](https://dataxapi.com/apis/amazon/products/search/), [eBay product search](https://dataxapi.com/apis/ebay/products/search/), [Etsy product search](https://dataxapi.com/apis/etsy/products/search/), [JD.com product search](https://dataxapi.com/apis/jd/products/search/), [Shopee product search](https://dataxapi.com/apis/shopee/products/search/), [Taobao product search](https://dataxapi.com/apis/taobao/products/search/), [Temu product search](https://dataxapi.com/apis/temu/products/search/), [Walmart product search](https://dataxapi.com/apis/walmart/products/search/), [Xianyu product search](https://dataxapi.com/apis/xianyu/products/search/), [Google Shopping search](https://dataxapi.com/apis/google_search/products/search/)

More E-commerce data on other platforms: [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get/), [Amazon product details](https://dataxapi.com/apis/amazon/products/get/), [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending/), [eBay sold listings](https://dataxapi.com/apis/ebay/sold/list/), [Dewu (POIZON) product price](https://dataxapi.com/apis/dewu/products/get/)

1688 endpoints: [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get/), [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search/), [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list/), [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/), [1688 source factory search](https://dataxapi.com/apis/alibaba_1688/factories/search/), [1688 factory profile](https://dataxapi.com/apis/alibaba_1688/factories/get/), [1688 factory product list](https://dataxapi.com/apis/alibaba_1688/factories/products/list/)

How-to guides and answers: [How to source on 1688 and check what it sells for on Amazon](https://dataxapi.com/guides/source-on-1688-and-check-amazon-prices/), [Taobao, JD.com, 1688, Xianyu data API for non-sellers](https://dataxapi.com/answers/taobao-jd-1688-xianyu-product-data-api/), [How do I match a 1688 factory profile to its live product catalog?](https://dataxapi.com/answers/1688-factory-profile-catalog-match/)

Skills that use this endpoint: [Products and reviews](https://dataxapi.com/skills/products/)

Related: [All 1688 endpoints](https://dataxapi.com/apis/alibaba_1688/), [E-commerce data](https://dataxapi.com/categories/commerce/), [The same thing on 2 platforms, side by side](https://dataxapi.com/roles/products-search/), [The product object's fields](https://dataxapi.com/docs/objects/product/)

## Questions

### How much does the 1688 product search API cost?

$0.0020 per call. The most one call (one page) can cost is $0.0020. With limit, one request is at most 2 pages, $0.0040.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

60 items a page. The page size is the platform's; with limit one request gets several pages, at most 2, each charged as one call ($0.002), so at most $0.004. For the next page pass page.next_cursor as cursor; a cursor is valid for 30 minutes. page.has_more is false on the last page.

---

Last checked 2026-12-31 06:19 UTC. Catalog revision d47997e3f68b38b0. [HTML version](https://dataxapi.com/apis/alibaba_1688/products/search/)
