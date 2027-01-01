# Xiaohongshu (RedNote) shop inventory API

List a shop’s SPUs, SKUs, sales and prices before and after coupons in default order, from $0.0450 per call with no charge for failures.

- Endpoint: `GET https://api.dataxapi.com/v1/xiaohongshu/shop/sellers/products/list`
- ID: `xiaohongshu.shop.sellers.products.list`
- Also known as: Xiaohongshu shop inventory API
- Price: $0.0450 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: up to 50 a page, a page, with a cursor for the next
- Returns shop listing, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=xiaohongshu.shop.sellers.products.list&params=%7B%22id%22%3A%2265f8192356541c000144734a%22%7D)
- In Chinese: [小红书店铺在售商品 API](https://dataxapi.com/zh/apis/xiaohongshu/shop/sellers/products/list/)

## What you get

The first 5 rows of a response recorded 2026-12-29 18:49 UTC.

| Field | Value |
| --- | --- |
| price | 13.57 |
| coupon_price | 13.57 |
| currency | CNY |
| sold_count | 1,489 |
| sales_text | 已售1489 |

## Track variants across two pages

Both pages returned 18 rows. Keep the same shop and cursor order. Match SKU IDs before comparing prices. A folding table showed CNY 13.57 in both price fields.

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | Yes | shop.id from product search or details. Example: `65f8192356541c000144734a`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 18) pages, at most 6, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

Track variants in a shop

Search query=防晒霜 and pass shop.id as id to both shop calls. Restart from page one tomorrow with fresh cursors. Match region, shop, spu_id, sku_id, currency and order terms. Leave missing coupon prices blank.

Compare listings on other marketplaces · https://github.com/data-x-api/ecommerce-data-api/blob/main/examples/price_compare.py

Xiaohongshu product search (xiaohongshu.shop.products.search) · Search pages per day × Days · $0.02/page · empty result budget $0.02 · cap $0.02 per call

Xiaohongshu storefront profile (xiaohongshu.shop.sellers.get) · Shops per day × Days · $0.045/call · No not-found price listed. Reserve the cap and check the receipt. · cap $0.045 per call

Xiaohongshu shop inventory (xiaohongshu.shop.sellers.products.list) · Shops per day × Pages per catalog × Days · $0.045/page · empty result budget $0.045 · cap $0.045 per call

Default estimate $0.11. Upper bound $0.11. Fetch one page per call until the cursor ends. Only the listed empty and not-found outcomes replace regular charges. Check receipts for actual charges. Local estimate only, no requests or scheduling.

## Returned fields

`data.items` is a list of shop listing objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `shop_id` | text | Shop ID. | `compact` | Yes |
| `sku_id` | text | SKU ID. | `compact` | Yes |
| `spu_id` | text | SPU ID. | `compact` | Yes |
| `title` | text | Product title. | `compact` | Yes |
| `image` | link | Main image. | `compact` | Yes |
| `price` | amount | Listed price before coupons. | `compact` | Yes |
| `coupon_price` | amount | Price shown after coupons. | `compact` | Yes |
| `currency` | text | Currency. | `compact` | Yes |
| `sold_count` | integer | Units sold. | `compact` | Yes |
| `sales_text` | text | Sales label. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 458 B, `standard` 458 B, `full` 458 B (measured on the response recorded 2026-12-29 18:49 UTC).

## Paging

About 18 items a page, 50 at most. The page size is the platform's; with `limit` one request gets several pages, at most 6, each charged as one call ($0.045), so at most $0.27.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 30 minutes. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0450, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0450 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 6 pages: $0.27 at most; with `X-Max-Price`, only the pages it covers |

Prices as read 2027-01-01 06:16 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

## If the object does not exist

Lists current offers under the specified shop ID.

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
curl -G "https://api.dataxapi.com/v1/xiaohongshu/shop/sellers/products/list" \
  --data-urlencode "id=65f8192356541c000144734a" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.xiaohongshu.shop.sellers.products.list(id="65f8192356541c000144734a")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.xiaohongshu.shop.sellers.products.list({ id: "65f8192356541c000144734a" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call xiaohongshu.shop.sellers.products.list id=65f8192356541c000144734a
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

Add this to your MCP client, then ask your agent to call `xiaohongshu.shop.sellers.products.list`.

## Responses

### 200

From a response recorded 2026-12-29 18:49 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 8.5 KB in the standard view (8.5 KB compact, 8.5 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "0b624ff4-d060-473d-9776-b8b0904e7867",
  "data": {
    "items": [
      {
        "shop_id": "65f8192356541c000144734a",
        "sku_id": "b80cfc4e170b7f568c876c45",
        "spu_id": "86df351f5c44f6c80b051279",
        "title": "实测一个月周末露营，结论有点意外",
        "image": "https://www.xiaohongshu.com/explore/61469dc40000000078af0c19",
        "price": "13.57",
        "coupon_price": "13.57",
        "currency": "CNY",
        "sold_count": 1489,
        "sales_text": "已售1489"
      },
      // … 17 more
    ]
  },
  "page": {
    "next_cursor": "c1.1oMo52m40cxgNqzlY82dKsHweBDEi40N1AGSBNDG",
    "cursor_expires_at": "2026-12-29T19:19:33.000Z",
    "has_more": true,
    "returned": 18
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.shop.sellers.products.list",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:33.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.045",
      "currency": "USD",
      "balance_after": "9.955"
    }
  }
}
```

### 200 · Another example

From a recording of 2026-12-29 18:49 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 421 B in the standard view (421 B compact, 421 B full).

```jsonc
{
  "code": "ok",
  "request_id": "0627e5c7-7c08-4578-8c2d-dcd302ed1f65",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.shop.sellers.products.list",
    "result_status": "empty",
    "fetched_at": "2026-12-29T18:49:33.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.045",
      "currency": "USD",
      "balance_after": "9.955"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "e7767b85-ac8d-4f06-a260-2938daafa3c0",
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
  "request_id": "cc88c75f-8ed7-4bea-ad31-fa7d07fac87a",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.045",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.045). Top up at top_up_url: $10 at least, about 222 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.045）。到 top_up_url 充值：最低 $10，按这次的价格约够 222 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "52f44384-6334-4839-9071-c26199547ab6",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/xiaohongshu/shop/sellers/products/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `xiaohongshu.shop.sellers.products.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/xiaohongshu/shop/sellers/products/list.md and help me use the DataXAPI endpoint xiaohongshu.shop.sellers.products.list (Xiaohongshu (RedNote) shop inventory).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fxiaohongshu%2Fshop%2Fsellers%2Fproducts%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20xiaohongshu.shop.sellers.products.list%20%28Xiaohongshu%20%28RedNote%29%20shop%20inventory%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fxiaohongshu%2Fshop%2Fsellers%2Fproducts%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20xiaohongshu.shop.sellers.products.list%20%28Xiaohongshu%20%28RedNote%29%20shop%20inventory%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

Xiaohongshu Shop endpoints: [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/), [Xiaohongshu product reviews](https://dataxapi.com/apis/xiaohongshu/shop/products/reviews/list/), [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/), [Xiaohongshu storefront profile](https://dataxapi.com/apis/xiaohongshu/shop/sellers/get/), [Xiaohongshu shop inventory](https://dataxapi.com/apis/xiaohongshu/shop/sellers/products/list/)

Xiaohongshu (RedNote) endpoints: [Xiaohongshu image search](https://dataxapi.com/apis/xiaohongshu/images/search/), [Xiaohongshu note detail](https://dataxapi.com/apis/xiaohongshu/notes/get/), [Xiaohongshu comment replies](https://dataxapi.com/apis/xiaohongshu/comments/replies/list/), [Xiaohongshu note comments](https://dataxapi.com/apis/xiaohongshu/notes/comments/list/), [Xiaohongshu note search](https://dataxapi.com/apis/xiaohongshu/notes/search/), [Xiaohongshu topic notes](https://dataxapi.com/apis/xiaohongshu/topics/notes/list/), [Xiaohongshu topic detail](https://dataxapi.com/apis/xiaohongshu/topics/get/), [Xiaohongshu trends](https://dataxapi.com/apis/xiaohongshu/trends/list/), [Xiaohongshu user profile](https://dataxapi.com/apis/xiaohongshu/users/get/), [Xiaohongshu user notes](https://dataxapi.com/apis/xiaohongshu/users/notes/list/), [Xiaohongshu user search](https://dataxapi.com/apis/xiaohongshu/users/search/), [Xiaohongshu search suggestions](https://dataxapi.com/apis/xiaohongshu/keywords/related/), [Xiaohongshu video note with its video and subtitles](https://dataxapi.com/apis/xiaohongshu/videos/get/), [Xiaohongshu video transcript (video to text)](https://dataxapi.com/apis/xiaohongshu/videos/transcript/get/), [RedNote (Xiaohongshu) image downloader, originals and live photos](https://dataxapi.com/apis/xiaohongshu/notes/media/get/), [RedNote (Xiaohongshu) video downloader](https://dataxapi.com/apis/xiaohongshu/videos/media/get/), [Xiaohongshu Diandian answers](https://dataxapi.com/apis/xiaohongshu/diandian/get/), [Xiaohongshu Diandian app answers](https://dataxapi.com/apis/xiaohongshu/app/diandian/get/), [Xiaohongshu Diandian web answers with screenshots](https://dataxapi.com/apis/xiaohongshu/web/diandian/get/), [Xiaohongshu breakout notes by small creators](https://dataxapi.com/apis/xiaohongshu/notes/breakout/list/)

Xiaohongshu PGY endpoints: [Xiaohongshu PGY keyword search index](https://dataxapi.com/apis/xiaohongshu/pgy/keywords/history/), [Xiaohongshu PGY related keywords](https://dataxapi.com/apis/xiaohongshu/pgy/keywords/related/), [Xiaohongshu PGY creator search](https://dataxapi.com/apis/xiaohongshu/pgy/creators/search/), [Xiaohongshu PGY creator detail](https://dataxapi.com/apis/xiaohongshu/pgy/creators/get/), [Xiaohongshu PGY creator audience profile](https://dataxapi.com/apis/xiaohongshu/pgy/creators/audience/get/), [Xiaohongshu PGY creator metrics](https://dataxapi.com/apis/xiaohongshu/pgy/creators/metrics/), [Xiaohongshu PGY creator notes](https://dataxapi.com/apis/xiaohongshu/pgy/creators/notes/list/), [Xiaohongshu PGY creator follower history](https://dataxapi.com/apis/xiaohongshu/pgy/creators/followers/history/), [Xiaohongshu PGY similar creators](https://dataxapi.com/apis/xiaohongshu/pgy/creators/related/), [Xiaohongshu PGY trending notes](https://dataxapi.com/apis/xiaohongshu/pgy/notes/trending/), [Xiaohongshu PGY creator costs and data summary](https://dataxapi.com/apis/xiaohongshu/pgy/creators/costs/metrics/), [Xiaohongshu PGY creator follower summary](https://dataxapi.com/apis/xiaohongshu/pgy/creators/followers/metrics/), [Xiaohongshu PGY creator core figures history](https://dataxapi.com/apis/xiaohongshu/pgy/creators/costs/history/), [Xiaohongshu PGY note metrics](https://dataxapi.com/apis/xiaohongshu/pgy/notes/get/), [Xiaohongshu PGY content search](https://dataxapi.com/apis/xiaohongshu/pgy/posts/search/), [Xiaohongshu PGY keyword overview](https://dataxapi.com/apis/xiaohongshu/pgy/keywords/metrics/), [Xiaohongshu livestream buyer search](https://dataxapi.com/apis/xiaohongshu/pgy/live_creators/search/)

Related: [All Xiaohongshu Shop endpoints](https://dataxapi.com/apis/xiaohongshu/shop/), [All Xiaohongshu (RedNote) endpoints](https://dataxapi.com/apis/xiaohongshu/), [E-commerce data](https://dataxapi.com/categories/commerce/), [The shop listing object's fields](https://dataxapi.com/docs/objects/shop_offer/)

## Questions

### How much does the Xiaohongshu (RedNote) shop inventory API cost?

$0.0450 per call. The most one call (one page) can cost is $0.0450. With limit, one request is at most 6 pages, $0.27.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

About 18 items a page, 50 at most. The page size is the platform's; with limit one request gets several pages, at most 6, each charged as one call ($0.045), so at most $0.27. For the next page pass page.next_cursor as cursor; a cursor is valid for 30 minutes. page.has_more is false on the last page.

### What happens if the object does not exist?

Lists current offers under the specified shop ID.

---

Last checked 2027-01-01 06:16 UTC. Catalog revision 7dca118fb25c8e0c. [HTML version](https://dataxapi.com/apis/xiaohongshu/shop/sellers/products/list/)
