# Shopee product variants API

List every variant of a Shopee product by product and shop ID, and whether each can be bought now. About 100 items a call, 500 at most; $0.0015 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/shopee/products/skus/list`
- ID: `shopee.products.skus.list`
- Also known as: shopee singapore product variants, Shopee shop ID and product ID
- Price: $0.0015 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: up to 500 a page, everything in one answer, no paging
- Returns product variant, a preview structure that may still change
- Need the product ID? [Shopee product search](https://dataxapi.com/apis/shopee/products/search/) → `id` · $0.0165 for one call each
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=shopee.products.skus.list&params=%7B%22id%22%3A%2215134762530%22%2C%22shop_id%22%3A%22285901479%22%7D)
- In Chinese: [Shopee 虾皮商品规格与库存状态 API](https://dataxapi.com/zh/apis/shopee/products/skus/list/)

## What you get

Figures, prices and dates recorded 2026-12-17 21:39 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Name | Leo Park |
| In stock | Yes |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | Yes | ID of the first resource in the path. Example: `15134762530`. |
| `shop_id` | text | Yes | Shop ID. Example: `285901479`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of product variant objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID. | `compact` | Yes |
| `product_id` | text | Product id. | `compact` | Yes |
| `name` | text | Name. | `compact` | Yes |
| `price` | amount | Price. | `compact` | Not provided here |
| `currency` | text | Currency. | `compact` | Not provided here |
| `available` | yes/no | In stock. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 88 B, `standard` 88 B, `full` 88 B (measured on the response recorded 2026-12-17 21:39 UTC).

## Paging

About 100 items a page, 500 at most. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0015, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0015 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2027-01-02 06:34 UTC, under price book 202, in effect since 2027-01-01 17:10 UTC; the Playground reads the price in force before a run.

## If the object does not exist

A missing target may also return an empty list.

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
curl -G "https://api.dataxapi.com/v1/shopee/products/skus/list" \
  --data-urlencode "id=15134762530" \
  --data-urlencode "shop_id=285901479" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.shopee.products.skus.list(id="15134762530", shop_id="285901479")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.shopee.products.skus.list({ id: "15134762530", shop_id: "285901479" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call shopee.products.skus.list id=15134762530 shop_id=285901479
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

Add this to your MCP client, then ask your agent to call `shopee.products.skus.list`.

## Responses

### 200

From a response recorded 2026-12-17 21:39 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 9.0 KB in the standard view (9.0 KB compact, 9.0 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "e457af1b-b054-4719-a4a1-0d9c58a712d1",
  "data": {
    "items": [
      {
        "id": "1269244568095426",
        "product_id": "1948628581520541",
        "name": "Leo Park",
        "available": true
      },
      // … 99 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 100
  },
  "warnings": [],
  "meta": {
    "capability": "shopee.products.skus.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T21:39:32.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "price": "capability", "currency": "capability" },
    "billing": {
      "amount": "0.0015",
      "currency": "USD",
      "balance_after": "9.9985"
    }
  }
}
```

### Empty

From a recording of 2026-12-17 21:39 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 452 B in the standard view (452 B compact, 452 B full).

```jsonc
{
  "code": "ok",
  "request_id": "8e183957-64a0-4918-ac6a-fa536b60febb",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "shopee.products.skus.list",
    "result_status": "empty",
    "fetched_at": "2026-12-17T21:39:32.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "price": "capability", "currency": "capability" },
    "billing": { "amount": "0", "currency": "USD", "balance_after": "10" }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "ebda80ea-b4b7-4ba4-b14d-6badc6801978",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["id is required", "shop_id is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "30a8537e-3d01-47c9-ad39-3ad7e3912acf",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.0015",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.0015). Top up at top_up_url: $10 at least, about 6,666 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.0015）。到 top_up_url 充值：最低 $10，按这次的价格约够 6,666 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "2402a707-46dd-4261-bb3f-e1dcee018c5b",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/shopee/products/skus/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `shopee.products.skus.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/shopee/products/skus/list.md and help me use the DataXAPI endpoint shopee.products.skus.list (Shopee product variants).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fshopee%2Fproducts%2Fskus%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20shopee.products.skus.list%20%28Shopee%20product%20variants%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fshopee%2Fproducts%2Fskus%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20shopee.products.skus.list%20%28Shopee%20product%20variants%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More E-commerce data on other platforms: [JD.com variant prices and stock](https://dataxapi.com/apis/jd/products/skus/list/), [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list/), [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/), [Xiaohongshu product reviews](https://dataxapi.com/apis/xiaohongshu/shop/products/reviews/list/), [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/), [Google Maps place search](https://dataxapi.com/apis/google_maps/places/search/), [Google Maps place details](https://dataxapi.com/apis/google_maps/places/get/), [Google Maps place reviews](https://dataxapi.com/apis/google_maps/places/reviews/list/), [Google Maps nearby search](https://dataxapi.com/apis/google_maps/places/nearby/search/), [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/), [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get/), [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search/), [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list/), [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/), [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get/), [AliExpress product reviews](https://dataxapi.com/apis/aliexpress/products/reviews/list/), [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search/), [Amazon product details](https://dataxapi.com/apis/amazon/products/get/), [Amazon seller offers](https://dataxapi.com/apis/amazon/products/offers/list/), [Amazon product reviews](https://dataxapi.com/apis/amazon/products/reviews/list/), [Amazon product search](https://dataxapi.com/apis/amazon/products/search/), [Amazon stock level](https://dataxapi.com/apis/amazon/products/stock/get/), [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending/)

Shopee endpoints: [Shopee product search](https://dataxapi.com/apis/shopee/products/search/), [Shopee product variants](https://dataxapi.com/apis/shopee/products/skus/list/)

Related: [All Shopee endpoints](https://dataxapi.com/apis/shopee/), [E-commerce data](https://dataxapi.com/categories/commerce/), [The product variant object's fields](https://dataxapi.com/docs/objects/shop_variant/)

## Questions

### How much does the Shopee product variants API cost?

$0.0015 per call. The most one call can cost is $0.0015.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

About 100 items a page, 500 at most. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

### What happens if the object does not exist?

A missing target may also return an empty list.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/shopee/products/skus/list/)
