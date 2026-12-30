# Google Play reviews API

Page through an app's Google Play reviews: text, stars, app version, date and the developer's reply, 40 a page, by country and language. Up to 40 items a call; $0.0030 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/google_play/apps/reviews/list`
- ID: `google_play.apps.reviews.list`
- Also known as: Play Store reviews, Android app reviews
- Price: $0.0030 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 40 a page, a page, with a cursor for the next
- Returns app or business review, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=google_play.apps.reviews.list&params=%7B%22id%22%3A%22com.android.chrome%22%2C%22region%22%3A%22us%22%2C%22lang%22%3A%22en%22%7D)
- In Chinese: [Google Play 应用评价 API](https://dataxapi.com/zh/apis/google_play/apps/reviews/list/)

## What you get

Figures, prices and dates recorded 2026-12-17 23:39 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Text | The instructions were clear and easy to follow. |
| Rating out of five | 5 |
| Published at | 2026-12-16 23:37 UTC |
| Version | 3.8.2 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | Yes | ID of the first resource in the path. Example: `com.android.chrome`. |
| `region` | text | Yes | Two-letter lowercase country or region code, such as us. Example: `us`. |
| `lang` | text | Yes | Language code. Example: `en`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 40) pages, at most 3, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of app or business review objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | Id. | `compact` | Yes |
| `parent_id` | text | Reviewed object ID. | `compact` | Yes |
| `text` | text | Text. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `rating` | number | Rating out of five. | `compact` | Yes |
| `title` | text | Title. | `compact` | Not provided here |
| `published_at` | time | Published at. | `compact` | Yes |
| `version` | text | Version. | `compact` | Yes |
| `reply` | text | Reply. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `standard` | Yes |
| `url` | link | Review URL. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 391 B, `standard` 438 B, `full` 438 B (measured on the response recorded 2026-12-17 23:39 UTC).

## Paging

40 items a page. The page size is the platform's; with `limit` one request gets several pages, at most 3, each charged as one call ($0.003), so at most $0.009.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 1 hour. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0030, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0030 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 3 pages: $0.0090 at most; with `X-Max-Price`, only the pages it covers |

Prices as read 2026-12-30 06:16 UTC, under price book 196, in effect since 2026-12-29 21:33 UTC; the Playground reads the price in force before a run.

## If the object does not exist

An absent target can also return an empty list.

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
curl -G "https://api.dataxapi.com/v1/google_play/apps/reviews/list" \
  --data-urlencode "id=com.android.chrome" \
  --data-urlencode "region=us" \
  --data-urlencode "lang=en" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_play.apps.reviews.list(id="com.android.chrome", region="us", lang="en")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google_play.apps.reviews.list({ id: "com.android.chrome", region: "us", lang: "en" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call google_play.apps.reviews.list id=com.android.chrome region=us lang=en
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

Add this to your MCP client, then ask your agent to call `google_play.apps.reviews.list`.

## Responses

### 200

From a response recorded 2026-12-17 23:39 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 19.4 KB in the standard view (17.6 KB compact, 19.4 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "dc8b5b0b-4872-4e45-b463-adecdf3c713b",
  "data": {
    "items": [
      {
        "id": "1081725099667728",
        "parent_id": "1186448585219442",
        "text": "The instructions were clear and easy to follow.",
        "rating": 5,
        "published_at": "2026-12-16T23:37:57.107Z",
        "version": "3.8.2",
        "url": "https://reviews.example.org/1081725099667728"
      },
      // … 39 more
    ]
  },
  "page": {
    "next_cursor": "c1.1WIkQQ6bXxEq0F9p8gWDwynsdZuRy7azGRUvhW0N",
    "cursor_expires_at": "2026-12-18T00:39:28.000Z",
    "has_more": true,
    "returned": 40
  },
  "warnings": [
    {
      "code": "fields_unparsed",
      "item": 0,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 1,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 4,
      "fields": ["version", "reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 5,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 7,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 8,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 9,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 10,
      "fields": ["version", "reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 11,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 13,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 14,
      "fields": ["version", "reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 15,
      "fields": ["version"]
    },
    {
      "code": "fields_unparsed",
      "item": 16,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 17,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 18,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 19,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 20,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 23,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 24,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 25,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 26,
      "fields": ["version", "reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 27,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 28,
      "fields": ["version", "reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 29,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 30,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 31,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 32,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 33,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 35,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 36,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 37,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 38,
      "fields": ["reply"]
    },
    {
      "code": "fields_unparsed",
      "item": 39,
      "fields": ["reply"]
    }
  ],
  "meta": {
    "capability": "google_play.apps.reviews.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:28.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "title": "capability" },
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

### Empty

From a response recorded 2026-12-17 23:40 UTC. The request ID and balance are made up.

Size as sent: 432 B in the standard view (432 B compact, 432 B full).

```jsonc
{
  "code": "ok",
  "request_id": "89c1ff1e-abf8-4ae9-81ba-f1ee33adfdee",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "google_play.apps.reviews.list",
    "result_status": "empty",
    "fetched_at": "2026-12-17T23:40:42.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "title": "capability" },
    "billing": { "amount": "0", "currency": "USD", "balance_after": "10" }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "868e139a-9a7b-46a0-a659-dd081f4202c4",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["id is required", "region is required", "lang is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "a4ad2b43-947e-4707-8fa2-9b0ae6093d29",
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
  "request_id": "827412cb-08d3-436e-a3d7-74fab5cfddd1",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/google_play/apps/reviews/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `google_play.apps.reviews.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/google_play/apps/reviews/list.md and help me use the DataXAPI endpoint google_play.apps.reviews.list (Google Play reviews).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_play%2Fapps%2Freviews%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_play.apps.reviews.list%20%28Google%20Play%20reviews%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_play%2Fapps%2Freviews%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_play.apps.reviews.list%20%28Google%20Play%20reviews%29.)

## Related

Part of DataXAPI's Apps and reviews data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Jobs and real estate, AI images and video.

More Apps and reviews data on other platforms: [App Store reviews](https://dataxapi.com/apis/app_store/apps/reviews/list/), [Trustpilot reviews](https://dataxapi.com/apis/trustpilot/companies/reviews/list/), [Airbnb reviews](https://dataxapi.com/apis/airbnb/listings/reviews/list/), [Tripadvisor reviews](https://dataxapi.com/apis/tripadvisor/places/reviews/list/), [Yelp reviews](https://dataxapi.com/apis/yelp/places/reviews/list/), [App Store app details](https://dataxapi.com/apis/app_store/apps/get/), [App Store search](https://dataxapi.com/apis/app_store/apps/search/), [G2 software reviews](https://dataxapi.com/apis/g2/products/reviews/list/), [G2 software alternatives](https://dataxapi.com/apis/g2/products/alternatives/list/)

Google Play endpoints: [Google Play app details](https://dataxapi.com/apis/google_play/apps/get/), [Google Play search](https://dataxapi.com/apis/google_play/apps/search/), [Google Play reviews](https://dataxapi.com/apis/google_play/apps/reviews/list/)

How-to guides and answers: [How to find a rival app's weak spots in its store reviews](https://dataxapi.com/guides/find-complaints-in-app-reviews/), [Export App Store and Google Play reviews, rivals' too](https://dataxapi.com/answers/export-app-store-and-google-play-reviews/)

Related: [All Google Play endpoints](https://dataxapi.com/apis/google_play/), [Apps and reviews data](https://dataxapi.com/categories/apps-reviews/), [The app or business review object's fields](https://dataxapi.com/docs/objects/business_review/)

## Questions

### How much does the Google Play reviews API cost?

$0.0030 per call. The most one call (one page) can cost is $0.0030. With limit, one request is at most 3 pages, $0.0090.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

40 items a page. The page size is the platform's; with limit one request gets several pages, at most 3, each charged as one call ($0.003), so at most $0.009. For the next page pass page.next_cursor as cursor; a cursor is valid for 1 hour. page.has_more is false on the last page.

### What happens if the object does not exist?

An absent target can also return an empty list.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/google_play/apps/reviews/list/)
