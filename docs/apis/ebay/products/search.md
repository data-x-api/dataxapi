# eBay product search API

Search live eBay US listings by keyword: up to 60 a call with item ID, title, price, image and link, and with view=full the condition and the top of a price range. Up to 60 items a call; $0.0003 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/ebay/products/search`
- ID: `ebay.products.search`
- Also known as: ebay products, ebay us product search, ebay price
- Price: $0.0003 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 60 a page, everything in one answer, no paging
- Returns product, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=ebay.products.search&params=%7B%22query%22%3A%22water+bottle%22%7D)
- In Chinese: [eBay 在售商品搜索 API](https://dataxapi.com/zh/apis/ebay/products/search/)

## What you get

Figures, prices and dates recorded 2026-12-17 21:36 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Title of the product | Water bottle with carrying case |
| Current price | 369.42 USD |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | Search terms. Example: `water bottle`. |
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
| `shop` | object | The shop that sells it. | `compact` | Not provided here |
| `shop.id` | text | Shop ID. | `compact` | Not provided here |
| `shop.name` | text | Name of the shop. | `compact` | Not provided here |
| `ext.price_text` | text | Price text on the search card. | `full` | Yes |
| `ext.price_max` | amount | Highest listed price across variants. | `full` | Yes |
| `ext.condition` | text | Condition as shown, such as Brand New or Pre-Owned. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 181 B, `standard` 254 B, `full` 314 B (measured on the response recorded 2026-12-17 21:36 UTC).

## Paging

60 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0003, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0003 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-28 15:23 UTC, under price book 192, in effect since 2026-12-28 09:47 UTC; the Playground reads the price in force before a run.

## Errors

Every error has the same structure: `code`, `message`, `charged`, `retry`, `retry_after_seconds`, `param`, `docs_url`.

| HTTP | Code | Meaning | Charged | Retry |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | A parameter is invalid | No | After a fix |
| 400 | `request_not_served` | This combination of parameters cannot be served at present | No | After a fix |
| 400 | `max_price_exceeded` | The most this call could cost is above the limit you set | No | After a fix |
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
| 410 | `run_expired` | This run has expired and starts no more calls | No | No |
| 429 | `rate_limited` | Too many requests, or too many calls in progress | No | Yes |
| 429 | `cost_cap_exceeded` | This account's allowance for today is used up | No | Yes |
| 429 | `uncharged_cost_limit` | Too many of this account's calls today returned nothing and were not charged; endpoints of this kind can be called again tomorrow (UTC) | No | Yes |
| 500 | `settlement_unknown` | Whether this call settled is not known; ask again with the same idempotency key, or look it up by request ID | Unknown: look the call up | With the same idempotency key |
| 500 | `internal_error` | The service failed | No | Yes |
| 502 | `upstream_failed` | No result came back this time and nothing was charged; retry shortly | No | Yes |
| 503 | `upstream_busy` | Busy just now; retry shortly | No | Yes |
| 503 | `capability_paused` | This endpoint is paused | No | Yes |
| 503 | `overloaded` | The service is busy; retry shortly | No | Yes |
| 504 | `timeout` | The data did not arrive in time; retry with the same idempotency key | No | Yes |

[All error codes](https://dataxapi.com/docs/errors/)

## Request

The key is read from the environment; no key is ever written into a page.

### cURL

```bash
curl -G "https://api.dataxapi.com/v1/ebay/products/search" \
  --data-urlencode "query=water bottle" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.ebay.products.search(query="water bottle")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.ebay.products.search({ query: "water bottle" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call ebay.products.search 'query=water bottle'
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

Add this to your MCP client, then ask your agent to call `ebay.products.search`.

## Responses

### 200

From a response recorded 2026-12-17 21:36 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 18.4 KB in the standard view (14.2 KB compact, 21.9 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "64ded586-2100-4871-ba9b-7368769a9e5a",
  "data": {
    "items": [
      {
        "id": "1312543826066201",
        "url": "https://www.dataxapi.com/examples/1312543826066201",
        "title": "Water bottle with carrying case",
        "price": "369.42",
        "currency": "USD",
        "images": [
          "https://images.dataxapi.com/examples/a8db81c22453a683.jpg"
        ]
      },
      // … 59 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 60
  },
  "warnings": [
    {
      "code": "fields_unparsed",
      "item": 0,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 1,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 2,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 5,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 6,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 8,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 9,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 10,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 13,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 14,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 15,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 16,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 18,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 19,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 20,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 21,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 22,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 23,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 24,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 25,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 26,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 28,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 29,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 30,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 31,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 32,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 33,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 34,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 35,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 36,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 38,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 39,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 40,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 41,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 42,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 44,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 45,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 46,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 48,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 50,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 51,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 52,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 53,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 54,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 55,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 56,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 57,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 58,
      "fields": ["ext.price_max"]
    },
    {
      "code": "fields_unparsed",
      "item": 59,
      "fields": ["ext.price_max"]
    }
  ],
  "meta": {
    "capability": "ebay.products.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T21:36:25.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop": "capability",
      "metrics": "capability"
    },
    "billing": {
      "amount": "0.0003",
      "currency": "USD",
      "balance_after": "9.9997"
    }
  }
}
```

### Empty

From a response recorded 2026-12-17 23:35 UTC. The request ID and balance are made up.

Size as sent: 524 B in the standard view (524 B compact, 524 B full).

```jsonc
{
  "code": "ok",
  "request_id": "4f2a4ca2-8d9e-4beb-9c72-1289a0c65bfe",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "ebay.products.search",
    "result_status": "empty",
    "fetched_at": "2026-12-17T23:35:39.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop": "capability",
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
  "request_id": "8bf829b9-3639-41b8-9f39-55b6b9d1b497",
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
  "request_id": "dc42bd81-891e-4580-aa2e-7c708b661cbf",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.0003",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.0003). Top up at top_up_url: $10 at least, about 33,333 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.0003）。到 top_up_url 充值：最低 $10，按这次的价格约够 33,333 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "d275c584-10e0-4299-9c1e-6d469e8b647b",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/ebay/products/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `ebay.products.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/ebay/products/search.md and help me use the DataXAPI endpoint ebay.products.search (eBay product search).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Febay%2Fproducts%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20ebay.products.search%20%28eBay%20product%20search%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Febay%2Fproducts%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20ebay.products.search%20%28eBay%20product%20search%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

The same thing on other platforms: [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/), [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/), [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/), [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search/), [Amazon product search](https://dataxapi.com/apis/amazon/products/search/), [Etsy product search](https://dataxapi.com/apis/etsy/products/search/), [JD.com product search](https://dataxapi.com/apis/jd/products/search/), [Shopee product search](https://dataxapi.com/apis/shopee/products/search/), [Taobao product search](https://dataxapi.com/apis/taobao/products/search/), [Temu product search](https://dataxapi.com/apis/temu/products/search/), [Walmart product search](https://dataxapi.com/apis/walmart/products/search/), [Xianyu product search](https://dataxapi.com/apis/xianyu/products/search/), [Google Shopping search](https://dataxapi.com/apis/google_search/products/search/)

More E-commerce data on other platforms: [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get/), [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search/), [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get/), [Amazon product details](https://dataxapi.com/apis/amazon/products/get/), [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending/), [Dewu (POIZON) product price](https://dataxapi.com/apis/dewu/products/get/), [Xianyu listing details](https://dataxapi.com/apis/xianyu/products/get/), [Etsy listing details](https://dataxapi.com/apis/etsy/products/get/), [JD.com product details](https://dataxapi.com/apis/jd/products/get/), [Kuaishou shop best sellers](https://dataxapi.com/apis/kuaishou/shop/products/trending/)

eBay endpoints: [eBay product search](https://dataxapi.com/apis/ebay/products/search/), [eBay sold listings](https://dataxapi.com/apis/ebay/sold/list/)

How-to guides and answers: [Does eBay have a sold listings API? What works in 2026](https://dataxapi.com/answers/ebay-sold-listings-api/), [One API for Amazon, Walmart, eBay and Etsy product data](https://dataxapi.com/answers/one-api-for-amazon-walmart-ebay-temu-shopee/), [Ecommerce product data APIs: 9 services compared (2026)](https://dataxapi.com/compare/ecommerce-product-data-apis/)

Related: [All eBay endpoints](https://dataxapi.com/apis/ebay/), [E-commerce data](https://dataxapi.com/categories/commerce/), [The same thing on 2 platforms, side by side](https://dataxapi.com/roles/products-search/), [The product object's fields](https://dataxapi.com/docs/objects/product/)

## Questions

### How much does the eBay product search API cost?

$0.0003 per call. The most one call can cost is $0.0003.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

60 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

---

Last checked 2026-12-28 15:23 UTC. Catalog revision 1de0c4eb5998179e. [HTML version](https://dataxapi.com/apis/ebay/products/search/)
