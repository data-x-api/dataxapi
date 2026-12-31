# JD.com product reviews API

Page through the buyer reviews of a JD.com product: text, rating and date, up to 10 a page. Up to 10 items a call; $0.0200 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/jd/products/reviews/list`
- ID: `jd.products.reviews.list`
- Also known as: jd.com reviews, jd.com product reviews
- Price: $0.0200 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 10 a page, a page, with a cursor for the next
- Returns review, a preview structure that may still change
- Need the product ID? [JD.com product search](https://dataxapi.com/apis/jd/products/search/) → `id` · $0.0400 for one call each
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=jd.products.reviews.list&params=%7B%22id%22%3A%22100031736972%22%7D)
- In Chinese: [京东商品评价 API](https://dataxapi.com/zh/apis/jd/products/reviews/list/)

## What you get

Figures, prices and dates recorded 2026-12-17 21:36 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Text of the review | 颜色和图片一致，用了一周没问题 |
| The buyer's rating of the product | 5 |
| When it was written | 2026-12-13 06:04 UTC |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | Yes | ID of the first resource in the path. Example: `100031736972`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 10) pages, at most 10, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of review objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID. | `compact` | Yes |
| `product_id` | text | ID of the product it reviews. | `compact` | Yes |
| `text` | text | Text of the review; null when the buyer gave a rating and wrote nothing. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `rating` | number | The buyer's rating of the product, out of 5. | `compact` | Yes |
| `published_at` | time | When it was written. | `compact` | Yes |
| `author` | object | Reviewer. | `compact` | Not provided here |
| `author.id` | text | Reviewer's account ID. | `compact` | Not provided here |
| `author.name` | text | Reviewer's display name, as the platform shows it (it may be masked). | `compact` | Not provided here |
| `author.avatar_url` | link | Reviewer's avatar. | `standard` | Not provided here |
| `images` | list of link | Addresses of the pictures the buyer attached. | `standard` | Not provided here |
| `variant` | text | Which variant was bought, as the platform words it. | `standard` | Not provided here |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 349 B, `standard` 349 B, `full` 349 B (measured on the response recorded 2026-12-17 21:36 UTC).

## Paging

10 items a page. The page size is the platform's; with `limit` one request gets several pages, at most 10, each charged as one call ($0.02), so at most $0.2.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 30 minutes. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0200, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0200 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 10 pages: $0.2 at most; with `X-Max-Price`, only the pages it covers |

Prices as read 2026-12-31 06:19 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

## If the object does not exist

A missing target may also return an empty list.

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
curl -G "https://api.dataxapi.com/v1/jd/products/reviews/list" \
  --data-urlencode "id=100031736972" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.jd.products.reviews.list(id="100031736972")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.jd.products.reviews.list({ id: "100031736972" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call jd.products.reviews.list id=100031736972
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

Add this to your MCP client, then ask your agent to call `jd.products.reviews.list`.

## Responses

### 200

From a response recorded 2026-12-17 21:36 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 3.2 KB in the standard view (3.2 KB compact, 3.2 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "41a2c749-2a67-4432-9e56-450c64077e32",
  "data": {
    "items": [
      {
        "id": "1054953077823018",
        "product_id": "1583576638775907",
        "text": "颜色和图片一致，用了一周没问题",
        "rating": 5,
        "published_at": "2026-12-13T06:04:47.000Z"
      },
      // … 7 more
    ]
  },
  "page": {
    "next_cursor": "c1.5zXE51GSklj7-O8-D8-QfweJ5b61BL1-YSy4AOAa",
    "cursor_expires_at": "2026-12-17T22:06:02.000Z",
    "has_more": true,
    "returned": 8
  },
  "warnings": [],
  "meta": {
    "capability": "jd.products.reviews.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T21:36:02.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "images": "capability",
      "variant": "capability",
      "author": "capability"
    },
    "billing": {
      "amount": "0.02",
      "currency": "USD",
      "balance_after": "9.98"
    }
  }
}
```

### Empty

From a recording of 2026-12-17 21:36 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 473 B in the standard view (473 B compact, 473 B full).

```jsonc
{
  "code": "ok",
  "request_id": "20f88a75-0382-421f-963a-82572c5121c2",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "jd.products.reviews.list",
    "result_status": "empty",
    "fetched_at": "2026-12-17T21:36:02.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "images": "capability",
      "variant": "capability",
      "author": "capability"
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
  "request_id": "e923bac9-eb01-400d-abb8-e4bd0a0cd040",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["id is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "b4adf280-5589-4cf3-b745-a7235fc1a2d1",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.02",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.02). Top up at top_up_url: $10 at least, about 500 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.02）。到 top_up_url 充值：最低 $10，按这次的价格约够 500 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "56d1fa03-0814-4721-820f-bb442cff1533",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/jd/products/reviews/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `jd.products.reviews.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/jd/products/reviews/list.md and help me use the DataXAPI endpoint jd.products.reviews.list (JD.com product reviews).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fjd%2Fproducts%2Freviews%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20jd.products.reviews.list%20%28JD.com%20product%20reviews%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fjd%2Fproducts%2Freviews%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20jd.products.reviews.list%20%28JD.com%20product%20reviews%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

The same thing on other platforms: [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list/), [Xiaohongshu product reviews](https://dataxapi.com/apis/xiaohongshu/shop/products/reviews/list/), [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list/), [AliExpress product reviews](https://dataxapi.com/apis/aliexpress/products/reviews/list/), [Amazon product reviews](https://dataxapi.com/apis/amazon/products/reviews/list/)

More E-commerce data on other platforms: [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/), [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/), [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Google Maps place search](https://dataxapi.com/apis/google_maps/places/search/), [Google Maps place details](https://dataxapi.com/apis/google_maps/places/get/), [Google Maps place reviews](https://dataxapi.com/apis/google_maps/places/reviews/list/), [Google Maps nearby search](https://dataxapi.com/apis/google_maps/places/nearby/search/), [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/), [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get/), [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search/), [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/), [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get/), [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search/), [Amazon product details](https://dataxapi.com/apis/amazon/products/get/), [Amazon seller offers](https://dataxapi.com/apis/amazon/products/offers/list/), [Amazon product search](https://dataxapi.com/apis/amazon/products/search/), [Amazon stock level](https://dataxapi.com/apis/amazon/products/stock/get/)

JD.com endpoints: [JD.com product details](https://dataxapi.com/apis/jd/products/get/), [JD.com product reviews](https://dataxapi.com/apis/jd/products/reviews/list/), [JD.com product search](https://dataxapi.com/apis/jd/products/search/), [JD.com variant prices and stock](https://dataxapi.com/apis/jd/products/skus/list/)

How-to guides and answers: [Taobao, JD.com, 1688, Xianyu data API for non-sellers](https://dataxapi.com/answers/taobao-jd-1688-xianyu-product-data-api/)

Skills that use this endpoint: [Products and reviews](https://dataxapi.com/skills/products/)

Related: [All JD.com endpoints](https://dataxapi.com/apis/jd/), [E-commerce data](https://dataxapi.com/categories/commerce/), [The same thing on 2 platforms, side by side](https://dataxapi.com/roles/products-reviews-list/), [The review object's fields](https://dataxapi.com/docs/objects/review/)

## Questions

### How much does the JD.com product reviews API cost?

$0.0200 per call. The most one call (one page) can cost is $0.0200. With limit, one request is at most 10 pages, $0.2.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

10 items a page. The page size is the platform's; with limit one request gets several pages, at most 10, each charged as one call ($0.02), so at most $0.2. For the next page pass page.next_cursor as cursor; a cursor is valid for 30 minutes. page.has_more is false on the last page.

### What happens if the object does not exist?

A missing target may also return an empty list.

---

Last checked 2026-12-31 06:19 UTC. Catalog revision d47997e3f68b38b0. [HTML version](https://dataxapi.com/apis/jd/products/reviews/list/)
