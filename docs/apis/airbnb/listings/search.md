# Airbnb listings search API

Search Airbnb by destination: title, price shown, check-in and check-out dates, rating, review count and image. Up to 20 items a call; $0.0030 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/airbnb/listings/search`
- ID: `airbnb.listings.search`
- Also known as: Airbnb rentals
- Price: $0.0030 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 20 a page, a page, with a cursor for the next
- Returns short stay, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=airbnb.listings.search&params=%7B%22query%22%3A%22Rome%22%7D)
- In Chinese: [Airbnb 房源搜索 API](https://dataxapi.com/zh/apis/airbnb/listings/search/)

## What you get

Figures, prices and dates recorded 2026-12-17 23:39 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Title | Courtyard studio in Rome |
| Rating | 4.93 |
| Displayed price and stay length | €342 for 3 nights |
| Check in | 2027-04-08 |
| Check out | 2027-04-11 |
| Review count | 81 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | Search terms. Example: `Rome`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 20) pages, at most 5, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of short stay objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | Id. | `compact` | Yes |
| `url` | link | Listing URL. | `compact` | Yes |
| `title` | text | Title. | `compact` | Yes |
| `price_text` | text | Displayed price and stay length. | `compact` | Yes |
| `check_in` | text | Check in. | `compact` | Yes |
| `check_out` | text | Check out. | `compact` | Yes |
| `rating` | number | Rating. | `compact` | Yes |
| `review_count` | integer | Review count. | `compact` | Yes |
| `image` | link | Listing image. | `standard` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 296 B, `standard` 431 B, `full` 431 B (measured on the response recorded 2026-12-17 23:39 UTC).

## Paging

20 items a page. The page size is the platform's; with `limit` one request gets several pages, at most 5, each charged as one call ($0.003), so at most $0.015.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 1 hour. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0030, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0030 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 5 pages: $0.0150 at most; with `X-Max-Price`, only the pages it covers |

Prices as read 2026-12-27 06:22 UTC, under price book 184, in effect since 2026-12-27 06:20 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/airbnb/listings/search" \
  --data-urlencode "query=Rome" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.airbnb.listings.search(query="Rome")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.airbnb.listings.search({ query: "Rome" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call airbnb.listings.search query=Rome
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

Add this to your MCP client, then ask your agent to call `airbnb.listings.search`.

## Responses

### 200

From a response recorded 2026-12-17 23:39 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 8.9 KB in the standard view (6.3 KB compact, 8.9 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "0adda6b4-0d26-4d14-a748-72e76a446210",
  "data": {
    "items": [
      {
        "id": "1513677247633828",
        "url": "https://stays.example.org/1513677247633828",
        "title": "Courtyard studio in Rome",
        "price_text": "€342 for 3 nights",
        "check_in": "2027-04-08",
        "check_out": "2027-04-11",
        "rating": 4.93,
        "review_count": 81,
        "image": "https://stays.example.org/rome/studio.jpg"
      },
      // … 19 more
    ]
  },
  "page": {
    "next_cursor": "c1.4yJXB9rkKvr-6l79tqVn8WF_f-oOmlSCbVrClUUM",
    "cursor_expires_at": "2026-12-18T00:39:59.000Z",
    "has_more": true,
    "returned": 20
  },
  "warnings": [
    {
      "code": "fields_unparsed",
      "item": 16,
      "fields": ["rating", "review_count"]
    }
  ],
  "meta": {
    "capability": "airbnb.listings.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:59.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

### Empty

From a response recorded 2026-12-17 23:41 UTC. The request ID and balance are made up.

Size as sent: 405 B in the standard view (405 B compact, 405 B full).

```jsonc
{
  "code": "ok",
  "request_id": "e8b6ac2b-3c88-4355-bca8-0822c60d4cd0",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "airbnb.listings.search",
    "result_status": "empty",
    "fetched_at": "2026-12-17T23:41:26.000Z",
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
  "request_id": "267c8ade-3a73-44a3-a1ff-37e361d83dbd",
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
  "request_id": "4a7b05f3-4acc-4e52-a2dd-17167dc8c1a8",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.003",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.003). Top up at top_up_url: $10 at least, about 3,333 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.003）。到 top_up_url 充值：最低 $10，按这次的价格约够 3,333 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "061c2ad8-5e52-4d9d-b225-3456806cc35b",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/airbnb/listings/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `airbnb.listings.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/airbnb/listings/search.md and help me use the DataXAPI endpoint airbnb.listings.search (Airbnb listings search).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fairbnb%2Flistings%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20airbnb.listings.search%20%28Airbnb%20listings%20search%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fairbnb%2Flistings%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20airbnb.listings.search%20%28Airbnb%20listings%20search%29.)

## Related

Part of DataXAPI's Jobs and real estate data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, AI images and video.

More Jobs and real estate data on other platforms: [Company search](https://dataxapi.com/apis/company/profiles/search/), [Company data by domain](https://dataxapi.com/apis/company/profiles/get/), [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search/), [LinkedIn job details](https://dataxapi.com/apis/linkedin/jobs/get/), [Indeed job details](https://dataxapi.com/apis/indeed/jobs/get/), [Glassdoor jobs by company](https://dataxapi.com/apis/glassdoor/jobs/search/), [Indeed job search](https://dataxapi.com/apis/indeed/jobs/search/), [Zillow property search](https://dataxapi.com/apis/zillow/listings/search/), [Zillow property details and Zestimate](https://dataxapi.com/apis/zillow/listings/get/), [Upwork freelance project search](https://dataxapi.com/apis/upwork/jobs/search/)

Airbnb endpoints: [Airbnb reviews](https://dataxapi.com/apis/airbnb/listings/reviews/list/), [Airbnb listings search](https://dataxapi.com/apis/airbnb/listings/search/)

How-to guides and answers: [Zillow property data by API: 4 ways and what they cost](https://dataxapi.com/compare/zillow-property-data-apis/)

Related: [All Airbnb endpoints](https://dataxapi.com/apis/airbnb/), [Jobs and real estate data](https://dataxapi.com/categories/jobs-real-estate/), [The short stay object's fields](https://dataxapi.com/docs/objects/stay_listing/)

## Questions

### How much does the Airbnb listings search API cost?

$0.0030 per call. The most one call (one page) can cost is $0.0030. With limit, one request is at most 5 pages, $0.0150.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

20 items a page. The page size is the platform's; with limit one request gets several pages, at most 5, each charged as one call ($0.003), so at most $0.015. For the next page pass page.next_cursor as cursor; a cursor is valid for 1 hour. page.has_more is false on the last page.

---

Last checked 2026-12-27 06:22 UTC. Catalog revision 974cce55a7e1570e. [HTML version](https://dataxapi.com/apis/airbnb/listings/search/)
