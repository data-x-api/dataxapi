# Google Maps place reviews API

Get 20 reviews of one place on Google Maps by its place ID, newest or most relevant first: stars, text, time, likes, reviewer and the owner's reply. Up to 20 items a call; $0.0012 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/google_maps/places/reviews/list`
- ID: `google_maps.places.reviews.list`
- Also known as: google maps reviews, google reviews of a business, google place reviews, google maps review scraper
- Price: $0.0012 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 20 a page, everything in one answer, no paging
- Returns place review, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=google_maps.places.reviews.list&params=%7B%22id%22%3A%22ChIJLU7jZClu5kcR4PcOOO6p3I0%22%7D)
- In Chinese: [Google 地图地点评价 API](https://dataxapi.com/zh/apis/google_maps/places/reviews/list/)

## What you get

The first 5 rows of a response recorded 2026-12-02 06:45 UTC.

| Field | Value |
| --- | --- |
| rating | 5 |
| published_at | 2026-11-30 14:55 UTC |
| author.reviews | 111 |
| author.local_guide | true |
| metrics.likes | 0 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | Yes | Place ID (Google's), the id the place search and place details return. Example: `ChIJLU7jZClu5kcR4PcOOO6p3I0`. |
| `sort` | text |  | Newest first, or the ones Google finds most relevant first. Values: `latest` (default), `relevance`. Example: `latest`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of place review objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID of the review. | `compact` | Yes |
| `url` | link | Link that opens the review on the map. | `standard` | Yes |
| `text` | text | Text of the review; null when the visitor gave stars and wrote nothing. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `rating` | number | Stars given to the place, 1 to 5. | `compact` | Yes |
| `published_at` | time | When it was posted; for a review edited since, when it was last edited. | `compact` | Yes |
| `author` | object | Reviewer. | `compact` | Yes |
| `author.id` | text | Reviewer's ID on the map. | `compact` | Yes |
| `author.name` | text | Reviewer's public name on the map. | `compact` | Yes |
| `author.url` | link | Reviewer's page on the map. | `standard` | Yes |
| `author.avatar_url` | link | Reviewer's avatar. | `standard` | Yes |
| `author.reviews` | integer | How many reviews the reviewer has written in all. | `standard` | Yes |
| `author.local_guide` | yes/no | Whether the reviewer is one of the map's Local Guides. | `standard` | Yes |
| `metrics` | object | Review counts. | `compact` | Yes |
| `metrics.likes` | integer | Likes (marked helpful). | `compact` | Yes |
| `owner_reply` | text | The owner's reply; null where there is none. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `standard` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 327 B, `standard` 811 B, `full` 811 B (measured on the response recorded 2026-12-02 06:45 UTC).

## Paging

20 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0012, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0012 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-31 06:19 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

## If the object does not exist

A place that does not exist cannot be told from a place nobody has reviewed: both return an empty result, not a 404, and are not charged.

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
curl -G "https://api.dataxapi.com/v1/google_maps/places/reviews/list" \
  --data-urlencode "id=ChIJLU7jZClu5kcR4PcOOO6p3I0" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_maps.places.reviews.list(id="ChIJLU7jZClu5kcR4PcOOO6p3I0")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google_maps.places.reviews.list({ id: "ChIJLU7jZClu5kcR4PcOOO6p3I0" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call google_maps.places.reviews.list id=ChIJLU7jZClu5kcR4PcOOO6p3I0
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

Add this to your MCP client, then ask your agent to call `google_maps.places.reviews.list`.

## Responses

### 200

From a response recorded 2026-12-02 06:45 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 4.4 KB in the standard view (2.0 KB compact, 4.4 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "8c21e486-8fc9-4012-8658-e3a93a492027",
  "data": {
    "items": [
      {
        "id": "Ci9DQUlRQUNvZENodHljRjloCRGvFZFh652faKmfPUxO",
        "url": "https://www.google.com/maps/reviews/data=!4m5!14m4!1m3!1m2!1sCi9DQUlRQUNvZENodHljRjloCRGvFZFh652faKmfPUxO",
        "text": "Clean, quiet and easy to find. Would come back.",
        "rating": 5,
        "published_at": "2026-11-30T14:55:25.000Z",
        "author": {
          "id": "124037944925761450716",
          "name": "Field Notes Studio",
          "url": "https://www.google.com/maps/contrib/124037944925761450716",
          "avatar_url": "https://lh3.googleusercontent.com/a-/NFq8Gwna_PjvKKXDOmHseHCr5E6vpfwcGPb9_GZ7=s120-c",
          "reviews": 111,
          "local_guide": true
        },
        "metrics": { "likes": 0 },
        "owner_reply": null
      },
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
    "capability": "google_maps.places.reviews.list",
    "result_status": "complete",
    "fetched_at": "2026-12-02T06:45:33.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.0012",
      "currency": "USD",
      "balance_after": "9.9988"
    }
  }
}
```

### Empty

From a recording of 2026-12-02 06:45 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 414 B in the standard view (414 B compact, 414 B full).

```jsonc
{
  "code": "ok",
  "request_id": "f8feaab1-bd6a-40be-8995-e235b7384cd2",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "google_maps.places.reviews.list",
    "result_status": "empty",
    "fetched_at": "2026-12-02T06:45:33.000Z",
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
  "request_id": "0ebdff3a-4a32-43c5-aaea-1630c4bb6b96",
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
  "request_id": "c6643f22-a419-4046-bcb1-d0aaa5573ee8",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.0012",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.0012). Top up at top_up_url: $10 at least, about 8,333 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.0012）。到 top_up_url 充值：最低 $10，按这次的价格约够 8,333 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "2d2e2618-f8a2-4dfa-b853-b1f5cf95c714",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/google_maps/places/reviews/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `google_maps.places.reviews.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/google_maps/places/reviews/list.md and help me use the DataXAPI endpoint google_maps.places.reviews.list (Google Maps place reviews).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_maps%2Fplaces%2Freviews%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_maps.places.reviews.list%20%28Google%20Maps%20place%20reviews%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_maps%2Fplaces%2Freviews%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_maps.places.reviews.list%20%28Google%20Maps%20place%20reviews%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More E-commerce data on other platforms: [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list/), [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/), [Xiaohongshu product reviews](https://dataxapi.com/apis/xiaohongshu/shop/products/reviews/list/), [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/), [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/), [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get/), [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search/), [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list/), [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/), [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get/), [AliExpress product reviews](https://dataxapi.com/apis/aliexpress/products/reviews/list/), [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search/), [Amazon product details](https://dataxapi.com/apis/amazon/products/get/), [Amazon seller offers](https://dataxapi.com/apis/amazon/products/offers/list/), [Amazon product reviews](https://dataxapi.com/apis/amazon/products/reviews/list/), [Amazon product search](https://dataxapi.com/apis/amazon/products/search/), [Amazon stock level](https://dataxapi.com/apis/amazon/products/stock/get/), [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending/), [eBay product search](https://dataxapi.com/apis/ebay/products/search/), [eBay sold listings](https://dataxapi.com/apis/ebay/sold/list/)

Google Maps endpoints: [Google Maps place search](https://dataxapi.com/apis/google_maps/places/search/), [Google Maps place details](https://dataxapi.com/apis/google_maps/places/get/), [Google Maps place reviews](https://dataxapi.com/apis/google_maps/places/reviews/list/), [Google Maps nearby search](https://dataxapi.com/apis/google_maps/places/nearby/search/), [Google Maps business contacts](https://dataxapi.com/apis/google_maps/contacts/search/)

Related: [E-commerce data](https://dataxapi.com/categories/commerce/), [The place review object's fields](https://dataxapi.com/docs/objects/place_review/)

## Questions

### How much does the Google Maps place reviews API cost?

$0.0012 per call. The most one call can cost is $0.0012.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

20 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

### What happens if the object does not exist?

A place that does not exist cannot be told from a place nobody has reviewed: both return an empty result, not a 404, and are not charged.

---

Last checked 2026-12-31 06:19 UTC. Catalog revision d47997e3f68b38b0. [HTML version](https://dataxapi.com/apis/google_maps/places/reviews/list/)
