# App Store search API

Search the App Store by keyword and country: developer, rating, number of ratings, price, version and app ID. Up to 18 items a call; $0.0009 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/app_store/apps/search`
- ID: `app_store.apps.search`
- Also known as: iPhone app search
- Price: $0.0009 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 18 a page, everything in one answer, no paging
- Returns store app, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=app_store.apps.search&params=%7B%22query%22%3A%22coffee%22%2C%22region%22%3A%22us%22%7D)
- In Chinese: [App Store 应用搜索 API](https://dataxapi.com/zh/apis/app_store/apps/search/)

## What you get

The first 4 rows of a response recorded 2026-12-17 23:39 UTC.

| Field | Value |
| --- | --- |
| rating | 4.82 |
| rating_count | 1,899,248 |
| price | 0 |
| updated_at | 2026-10-19 20:47 UTC |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | Search terms. Example: `coffee`. |
| `region` | text | Yes | Two-letter lowercase country or region code, such as us. Example: `us`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of store app objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | Store ID or Android package name. | `compact` | Yes |
| `title` | text | Title. | `compact` | Yes |
| `url` | link | Store URL. | `compact` | Yes |
| `developer` | text | Developer. | `compact` | Yes |
| `description` | text | Description. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `standard` | Yes |
| `rating` | number | Rating. | `compact` | Yes |
| `rating_count` | integer | Rating count. | `compact` | Yes |
| `price` | amount | Price. | `compact` | Yes |
| `currency` | text | Currency. | `compact` | Yes |
| `version` | text | Version. | `compact` | Yes |
| `updated_at` | time | Updated at. | `compact` | Yes |
| `installs` | text | Install range. | `compact` | Not provided here |
| `image` | link | Icon URL. | `standard` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 285 B, `standard` 3.4 KB, `full` 3.4 KB (measured on the response recorded 2026-12-17 23:39 UTC).

## Paging

18 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0009, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0009 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2027-01-02 06:34 UTC, under price book 202, in effect since 2027-01-01 17:10 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/app_store/apps/search" \
  --data-urlencode "query=coffee" \
  --data-urlencode "region=us" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.app_store.apps.search(query="coffee", region="us")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.app_store.apps.search({ query: "coffee", region: "us" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call app_store.apps.search query=coffee region=us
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

Add this to your MCP client, then ask your agent to call `app_store.apps.search`.

## Responses

### 200

From a response recorded 2026-12-17 23:39 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 55.4 KB in the standard view (4.9 KB compact, 55.4 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "b2a820fa-cc0e-46d7-9c69-09119ae5633c",
  "data": {
    "items": [
      {
        "id": "6873353997",
        "title": "Brewleaf Coffee Journal",
        "url": "https://apps.example.org/brewleaf",
        "developer": "Brewleaf Studio",
        "description": "Track grind settings, brew times and tasting notes for each coffee.",
        "rating": 4.82,
        "rating_count": 1899248,
        "price": "0",
        "currency": null,
        "version": "3.8.2",
        "updated_at": "2026-10-19T20:47:47.000Z",
        "image": "https://apps.example.org/brewleaf.png"
      },
      // … 15 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 16
  },
  "warnings": [],
  "meta": {
    "capability": "app_store.apps.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:14.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "installs": "capability" },
    "billing": {
      "amount": "0.0009",
      "currency": "USD",
      "balance_after": "9.9991"
    }
  }
}
```

### Empty

From a response recorded 2026-12-17 23:41 UTC. The request ID and balance are made up.

Size as sent: 427 B in the standard view (427 B compact, 427 B full).

```jsonc
{
  "code": "ok",
  "request_id": "6788e6d4-d661-481d-9963-803895a3ef3c",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "app_store.apps.search",
    "result_status": "empty",
    "fetched_at": "2026-12-17T23:41:24.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "installs": "capability" },
    "billing": {
      "amount": "0.0009",
      "currency": "USD",
      "balance_after": "9.9991"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "fdd399b8-5d2d-4383-81c6-8c07d9577e8c",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["query is required", "region is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "2df1b0ef-9992-481a-bffe-5fe1fe4345f2",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.0009",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.0009). Top up at top_up_url: $10 at least, about 11,111 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.0009）。到 top_up_url 充值：最低 $10，按这次的价格约够 11,111 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "2ab119c6-9f69-4371-8494-525c3c94c91c",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/app_store/apps/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `app_store.apps.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/app_store/apps/search.md and help me use the DataXAPI endpoint app_store.apps.search (App Store search).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fapp_store%2Fapps%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20app_store.apps.search%20%28App%20Store%20search%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fapp_store%2Fapps%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20app_store.apps.search%20%28App%20Store%20search%29.)

## Related

Part of DataXAPI's Apps and reviews data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Jobs and real estate, AI images and video.

More Apps and reviews data on other platforms: [Google Play app details](https://dataxapi.com/apis/google_play/apps/get/), [Google Play search](https://dataxapi.com/apis/google_play/apps/search/), [Google Play reviews](https://dataxapi.com/apis/google_play/apps/reviews/list/), [Trustpilot reviews](https://dataxapi.com/apis/trustpilot/companies/reviews/list/), [Airbnb reviews](https://dataxapi.com/apis/airbnb/listings/reviews/list/), [Tripadvisor reviews](https://dataxapi.com/apis/tripadvisor/places/reviews/list/), [Yelp reviews](https://dataxapi.com/apis/yelp/places/reviews/list/), [G2 software reviews](https://dataxapi.com/apis/g2/products/reviews/list/), [G2 software alternatives](https://dataxapi.com/apis/g2/products/alternatives/list/)

App Store endpoints: [App Store app details](https://dataxapi.com/apis/app_store/apps/get/), [App Store search](https://dataxapi.com/apis/app_store/apps/search/), [App Store reviews](https://dataxapi.com/apis/app_store/apps/reviews/list/)

How-to guides and answers: [Export App Store and Google Play reviews, rivals' too](https://dataxapi.com/answers/export-app-store-and-google-play-reviews/)

Related: [All App Store endpoints](https://dataxapi.com/apis/app_store/), [Apps and reviews data](https://dataxapi.com/categories/apps-reviews/), [The store app object's fields](https://dataxapi.com/docs/objects/store_app/)

## Questions

### How much does the App Store search API cost?

$0.0009 per call. The most one call can cost is $0.0009.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

18 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/app_store/apps/search/)
