# Pinduoduo subsidy batch check API

Check subsidies for 1–50 product IDs in one batch and get one flag per distinct ID in first-seen order, with unknown IDs marked false, from $0.0120 per call with no charge for failures.

- Endpoint: `POST https://api.dataxapi.com/v1/pinduoduo/products/subsidy/list`
- ID: `pinduoduo.products.subsidy.list`
- Also known as: Pinduoduo subsidy batch check API
- Price: $0.0120 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: One result per distinct product ID, in first-seen order, in one batch
- Returns subsidy status, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=pinduoduo.products.subsidy.list&params=%7B%22product_ids%22%3A%5B%221028784850618%22%2C%221014177893808%22%2C%22758668302780%22%2C%22474421028039%22%2C%22999999999999999%22%5D%7D)
- In Chinese: [拼多多百亿补贴批量查询 API](https://dataxapi.com/zh/apis/pinduoduo/products/subsidy/list/)

## One receipt for the batch

A five-ID batch yielded one match. An all-false batch is equally valid. Use each returned ID to join against your price sheet.

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `product_ids` | list of text | Yes | 1 to 50 numeric strings. Duplicate IDs are checked once. Example: `["1028784850618","1014177893808","758668302780","474421028039","999999999999999"]`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

Search group prices and check subsidy batches

Search query=露营推车. Deduplicate IDs as text and send product_ids in groups of 50, rounding up daily. Recheck the original list tomorrow. An all-false batch still incurs one batch charge. Keep group and coupon prices separate and match variant and currency first.

Compare listings on other marketplaces · https://github.com/data-x-api/ecommerce-data-api/blob/main/examples/price_compare.py

Pinduoduo product search (pinduoduo.products.search) · Search pages per day × Days · $0.012/page · empty result budget $0 · cap $0.012 per call

Pinduoduo subsidy batch check (pinduoduo.products.subsidy.list) · ceil(Distinct IDs per day ÷ 50) × Days · $0.012/batch · cap $0.012 per call

Default estimate $0.024. Upper bound $0.024. Fetch one page per call until the cursor ends. Only the listed empty and not-found outcomes replace regular charges. Check receipts for actual charges. Local estimate only, no requests or scheduling.

Every request to this endpoint is a POST, with its parameters in the JSON body.

## Returned fields

`data.items` is a list of subsidy status objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | Product ID. | `compact` | Yes |
| `is_subsidy` | yes/no | Currently in the subsidy pool. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 42 B, `standard` 42 B, `full` 42 B (measured on the response recorded 2026-12-29 18:50 UTC).

## Paging

Submit 1–50 product IDs per call. Each distinct ID gets one result in first-seen order. A single charge covers the entire batch. There is no pagination, cursor or limit parameter. A false flag does not establish that the product exists.

One batch costs $0.0120 whether you submit one ID or 50.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0120, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0120 (send `X-Max-Price` to refuse anything above your own limit) |

At 50 distinct IDs per batch, checking 1,000 IDs takes 20 calls and costs $0.2400.

Prices as read 2027-01-01 06:16 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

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
curl "https://api.dataxapi.com/v1/pinduoduo/products/subsidy/list" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_ids":["1028784850618","1014177893808","758668302780","474421028039","999999999999999"]}'
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.pinduoduo.products.subsidy.list(product_ids=["1028784850618", "1014177893808", "758668302780", "474421028039", "999999999999999"])
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.pinduoduo.products.subsidy.list({ product_ids: ["1028784850618", "1014177893808", "758668302780", "474421028039", "999999999999999"] });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call pinduoduo.products.subsidy.list product_ids=1028784850618,1014177893808,758668302780,474421028039,999999999999999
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

Add this to your MCP client, then ask your agent to call `pinduoduo.products.subsidy.list`.

## Responses

### 200

From a response recorded 2026-12-29 18:50 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 625 B in the standard view (625 B compact, 625 B full).

```jsonc
{
  "code": "ok",
  "request_id": "fafe07e6-21c4-4666-a2ea-a27059ef9d65",
  "data": {
    "items": [
      { "id": "1028784850618", "is_subsidy": true },
      // … 4 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 5
  },
  "warnings": [],
  "meta": {
    "capability": "pinduoduo.products.subsidy.list",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:50:03.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.012",
      "currency": "USD",
      "balance_after": "9.988"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "60fd6044-6e11-4553-affd-23313e866e2c",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["product_ids is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "af909040-fee7-4187-bbca-419f87c05b48",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.012",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.012). Top up at top_up_url: $10 at least, about 833 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.012）。到 top_up_url 充值：最低 $10，按这次的价格约够 833 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "605e63a6-0293-4f6e-9e16-57aa1e936be3",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/pinduoduo/products/subsidy/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `pinduoduo.products.subsidy.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/pinduoduo/products/subsidy/list.md and help me use the DataXAPI endpoint pinduoduo.products.subsidy.list (Pinduoduo subsidy batch check).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fpinduoduo%2Fproducts%2Fsubsidy%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20pinduoduo.products.subsidy.list%20%28Pinduoduo%20subsidy%20batch%20check%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fpinduoduo%2Fproducts%2Fsubsidy%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20pinduoduo.products.subsidy.list%20%28Pinduoduo%20subsidy%20batch%20check%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More E-commerce data on other platforms: [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list/), [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/), [Xiaohongshu product reviews](https://dataxapi.com/apis/xiaohongshu/shop/products/reviews/list/), [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/), [Google Maps place search](https://dataxapi.com/apis/google_maps/places/search/), [Google Maps place details](https://dataxapi.com/apis/google_maps/places/get/), [Google Maps place reviews](https://dataxapi.com/apis/google_maps/places/reviews/list/), [Google Maps nearby search](https://dataxapi.com/apis/google_maps/places/nearby/search/), [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/), [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get/), [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search/), [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list/), [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/), [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get/), [AliExpress product reviews](https://dataxapi.com/apis/aliexpress/products/reviews/list/), [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search/), [Amazon product details](https://dataxapi.com/apis/amazon/products/get/), [Amazon seller offers](https://dataxapi.com/apis/amazon/products/offers/list/), [Amazon product reviews](https://dataxapi.com/apis/amazon/products/reviews/list/), [Amazon product search](https://dataxapi.com/apis/amazon/products/search/), [Amazon stock level](https://dataxapi.com/apis/amazon/products/stock/get/), [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending/), [eBay product search](https://dataxapi.com/apis/ebay/products/search/)

Pinduoduo endpoints: [Pinduoduo product search](https://dataxapi.com/apis/pinduoduo/products/search/), [Pinduoduo subsidy batch check](https://dataxapi.com/apis/pinduoduo/products/subsidy/list/)

Related: [All Pinduoduo endpoints](https://dataxapi.com/apis/pinduoduo/), [E-commerce data](https://dataxapi.com/categories/commerce/), [The subsidy status object's fields](https://dataxapi.com/docs/objects/subsidy_status/)

## Questions

### How much does the Pinduoduo subsidy batch check API cost?

$0.0120 per call. The most one call can cost is $0.0120.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

Submit 1–50 product IDs per call. Each distinct ID gets one result in first-seen order. A single charge covers the entire batch. There is no pagination, cursor or limit parameter. A false flag does not establish that the product exists. One batch costs $0.0120 whether you submit one ID or 50.

---

Last checked 2027-01-01 06:16 UTC. Catalog revision 7dca118fb25c8e0c. [HTML version](https://dataxapi.com/apis/pinduoduo/products/subsidy/list/)
