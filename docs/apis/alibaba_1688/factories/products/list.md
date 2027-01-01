# 1688 factory product list API

List about 20 offers per factory page with MOQ, unit, volume prices and photos, from $0.0150 per call with no charge for failures.

- Endpoint: `GET https://api.dataxapi.com/v1/alibaba_1688/factories/products/list`
- ID: `alibaba_1688.factories.products.list`
- Also known as: 1688 factory product list API
- Price: $0.0150 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: up to 50 a page, a page, with a cursor for the next
- Returns factory offer, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=alibaba_1688.factories.products.list&params=%7B%22id%22%3A%22b2b-22211672588606e7aa%22%7D)
- In Chinese: [1688 工厂在售商品 API](https://dataxapi.com/zh/apis/alibaba_1688/factories/products/list/)

## What you get

The first 2 rows of a response recorded 2026-12-29 18:49 UTC.

| min_quantity | price |
| --- | --- |
| 1 | 209.9 |
| 10 | 199.4 |

## Connect a factory to an offer

One inventory page contained 20 offers. Passing one of the offer IDs to the 1688 product detail endpoint returned the same ID. Keep that ID alongside the factory member ID.

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | Yes | The member_id from factory search. Example: `b2b-22211672588606e7aa`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 20) pages, at most 5, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

From factory search to inventory

Search query=露营推车. Pass member_id unchanged as id to the profile and inventory calls. Save sponsorship, product ID and minimum order. Recheck that member tomorrow and match variant and unit before comparing prices.

Recheck prices by product ID · https://github.com/data-x-api/ecommerce-data-api/blob/main/examples/price_watch.py

1688 source factory search (alibaba_1688.factories.search) · Search pages per day × Days · $0.02/page · empty result budget $0 · cap $0.02 per call

1688 factory profile (alibaba_1688.factories.get) · Factories per day × Days · $0.003/call · No not-found price listed. Reserve the cap and check the receipt. · cap $0.003 per call

1688 factory product list (alibaba_1688.factories.products.list) · Factories per day × Pages per catalog × Days · $0.015/page · empty result budget $0 · cap $0.015 per call

Default estimate $0.038. Upper bound $0.038. Fetch one page per call until the cursor ends. Only the listed empty and not-found outcomes replace regular charges. Check receipts for actual charges. Local estimate only, no requests or scheduling.

## Returned fields

`data.items` is a list of factory offer objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | Product ID. | `compact` | Yes |
| `title` | text | Product title. | `compact` | Yes |
| `url` | link | Product URL. | `compact` | Yes |
| `price` | amount | Unit price. | `compact` | Yes |
| `currency` | text | Currency. | `compact` | Yes |
| `images` | list of link | Product images. | `compact` | Yes |
| `member_id` | text | Factory member ID. | `compact` | Yes |
| `minimum_order` | integer | Minimum order quantity. | `compact` | Yes |
| `unit` | text | Unit. | `compact` | Yes |
| `sales_count` | integer | Units sold. | `compact` | Yes |
| `price_tiers` | list of object | Volume pricing. | `compact` | Yes |
| `price_tiers[].min_quantity` | integer | Minimum quantity. | `compact` | Yes |
| `price_tiers[].price` | amount | Unit price. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 647 B, `standard` 647 B, `full` 647 B (measured on the response recorded 2026-12-29 18:49 UTC).

## Paging

About 20 items a page, 50 at most. The page size is the platform's; with `limit` one request gets several pages, at most 5, each charged as one call ($0.015), so at most $0.075.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 30 minutes. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0150, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0150 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 5 pages: $0.0750 at most; with `X-Max-Price`, only the pages it covers |

Prices as read 2027-01-01 06:16 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

## If the object does not exist

Lists active offers for the factory member.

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
curl -G "https://api.dataxapi.com/v1/alibaba_1688/factories/products/list" \
  --data-urlencode "id=b2b-22211672588606e7aa" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.alibaba_1688.factories.products.list(id="b2b-22211672588606e7aa")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.alibaba_1688.factories.products.list({ id: "b2b-22211672588606e7aa" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call alibaba_1688.factories.products.list id=b2b-22211672588606e7aa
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

Add this to your MCP client, then ask your agent to call `alibaba_1688.factories.products.list`.

## Responses

### 200

From a response recorded 2026-12-29 18:49 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 13.1 KB in the standard view (13.1 KB compact, 13.1 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "5411c8be-9e46-410b-8c1e-34d1537478b0",
  "data": {
    "items": [
      {
        "id": "1405271093893461",
        "title": "关于周末露营，我踩过的五个坑",
        "url": "https://www.dataxapi.com/examples/1405271093893461",
        "price": "209.9",
        "currency": "CNY",
        "images": [
          "https://images.dataxapi.com/examples/984d77e80268d588.jpg",
          "https://images.dataxapi.com/examples/b7a3f4437ac99182.jpg",
          // … 1 more
        ],
        "member_id": "b2b-22211672588606e7aa",
        "minimum_order": 1,
        "unit": "辆",
        "sales_count": 9,
        "price_tiers": [
          { "min_quantity": 1, "price": "209.9" },
          { "min_quantity": 10, "price": "199.4" },
          // … 1 more
        ]
      },
      // … 19 more
    ]
  },
  "page": {
    "next_cursor": "c1.Da94WbjheAn5mQV8VYVwmDcq0WZDgjjSjYnuA9iL",
    "cursor_expires_at": "2026-12-29T19:19:52.000Z",
    "has_more": true,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.factories.products.list",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:52.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.015",
      "currency": "USD",
      "balance_after": "9.985"
    }
  }
}
```

### 200 · Another example

From a recording of 2026-12-29 18:49 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 419 B in the standard view (419 B compact, 419 B full).

```jsonc
{
  "code": "ok",
  "request_id": "e9539fd0-9384-416b-b36c-5ef5c178f71e",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.factories.products.list",
    "result_status": "empty",
    "fetched_at": "2026-12-29T18:49:52.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": { "amount": "0", "currency": "USD", "balance_after": "10" }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "60e1c83a-a9ab-4e84-a0b1-6a756681280a",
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
  "request_id": "b4d70762-454d-4c5d-9e78-49215fe6a66e",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.015",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.015). Top up at top_up_url: $10 at least, about 666 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.015）。到 top_up_url 充值：最低 $10，按这次的价格约够 666 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "3eb4d947-095d-49ec-9fea-d1a8b4021804",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/alibaba_1688/factories/products/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `alibaba_1688.factories.products.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/alibaba_1688/factories/products/list.md and help me use the DataXAPI endpoint alibaba_1688.factories.products.list (1688 factory product list).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Falibaba_1688%2Ffactories%2Fproducts%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20alibaba_1688.factories.products.list%20%281688%20factory%20product%20list%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Falibaba_1688%2Ffactories%2Fproducts%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20alibaba_1688.factories.products.list%20%281688%20factory%20product%20list%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More E-commerce data on other platforms: [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list/), [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/), [Xiaohongshu product reviews](https://dataxapi.com/apis/xiaohongshu/shop/products/reviews/list/), [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/), [Google Maps place search](https://dataxapi.com/apis/google_maps/places/search/), [Google Maps place details](https://dataxapi.com/apis/google_maps/places/get/), [Google Maps place reviews](https://dataxapi.com/apis/google_maps/places/reviews/list/), [Google Maps nearby search](https://dataxapi.com/apis/google_maps/places/nearby/search/), [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/), [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get/), [AliExpress product reviews](https://dataxapi.com/apis/aliexpress/products/reviews/list/), [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search/), [Amazon product details](https://dataxapi.com/apis/amazon/products/get/), [Amazon seller offers](https://dataxapi.com/apis/amazon/products/offers/list/), [Amazon product reviews](https://dataxapi.com/apis/amazon/products/reviews/list/), [Amazon product search](https://dataxapi.com/apis/amazon/products/search/), [Amazon stock level](https://dataxapi.com/apis/amazon/products/stock/get/), [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending/)

1688 endpoints: [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get/), [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search/), [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list/), [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/), [1688 source factory search](https://dataxapi.com/apis/alibaba_1688/factories/search/), [1688 factory profile](https://dataxapi.com/apis/alibaba_1688/factories/get/), [1688 factory product list](https://dataxapi.com/apis/alibaba_1688/factories/products/list/)

How-to guides and answers: [How do I match a 1688 factory profile to its live product catalog?](https://dataxapi.com/answers/1688-factory-profile-catalog-match/)

Related: [All 1688 endpoints](https://dataxapi.com/apis/alibaba_1688/), [E-commerce data](https://dataxapi.com/categories/commerce/), [The factory offer object's fields](https://dataxapi.com/docs/objects/factory_offer/)

## Questions

### How much does the 1688 factory product list API cost?

$0.0150 per call. The most one call (one page) can cost is $0.0150. With limit, one request is at most 5 pages, $0.0750.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

About 20 items a page, 50 at most. The page size is the platform's; with limit one request gets several pages, at most 5, each charged as one call ($0.015), so at most $0.075. For the next page pass page.next_cursor as cursor; a cursor is valid for 30 minutes. page.has_more is false on the last page.

### What happens if the object does not exist?

Lists active offers for the factory member.

---

Last checked 2027-01-01 06:16 UTC. Catalog revision 7dca118fb25c8e0c. [HTML version](https://dataxapi.com/apis/alibaba_1688/factories/products/list/)
