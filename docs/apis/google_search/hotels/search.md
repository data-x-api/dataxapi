# Google Hotels search API

Search Google Hotels by place and dates: each hotel's nightly and total price, rating, reviews, stars, amenities, position and photos, about 20 a call. About 20 items a call, 40 at most; $0.0030 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/google_search/hotels/search`
- ID: `google_search.hotels.search`
- Also known as: google hotels, hotels, hotel search, hotel prices, find hotels
- Price: $0.0030 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: up to 40 a page, everything in one answer, no paging
- Returns hotel, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=google_search.hotels.search&params=%7B%22query%22%3A%22hotels+in+Lisbon%22%2C%22check_in%22%3A%222027-03-10%22%2C%22check_out%22%3A%222027-03-12%22%7D)
- In Chinese: [Google 酒店搜索 API](https://dataxapi.com/zh/apis/google_search/hotels/search/)

## What you get

The first 7 rows of a response recorded 2026-12-26 13:48 UTC.

| Field | Value |
| --- | --- |
| price_per_night | 71 |
| total_price | 142 |
| rating | 4.5 |
| review_count | 609 |
| latitude | 38.71 |
| longitude | -9.14 |
| amenities[] | Free breakfast |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | A place or a hotel, such as hotels in Lisbon. Example: `hotels in Lisbon`. |
| `check_in` | text | Yes | Check-in date, such as 2027-03-10, not in the past. Example: `2027-03-10`. |
| `check_out` | text | Yes | Check-out date, after the check-in, up to 30 nights. Example: `2027-03-12`. |
| `region` | text |  | The country the prices are seen from, two uppercase letters, default US; HK and TW are not taken. Example: `GB`. |
| `adults` | integer |  | Adults in the room, 1 to 6, default 2. Example: `1`. |
| `currency` | text |  | Currency of the prices, default USD. One of USD, EUR, GBP, JPY, HKD, SGD, AUD, NZD, CHF, SEK, NOK, DKK, PLN, CZK, HUF, TRY, RUB, INR, THB, MYR, AED, SAR, ZAR, BRL, MXN; for another, look up the hotel's details. Example: `EUR`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of hotel objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | The hotel's ID, for its details and offers. | `compact` | Yes |
| `name` | text | Name. | `compact` | Yes |
| `price_per_night` | number | Lowest price a night; null where there is none for the dates. | `compact` | Yes |
| `total_price` | number | Price of the whole stay. | `compact` | Yes |
| `currency` | text | Currency of the prices. | `compact` | Yes |
| `rating` | number | Google rating, out of 5. | `compact` | Yes |
| `review_count` | integer | Reviews. | `compact` | Yes |
| `stars` | integer | Star class; null where it has none. | `compact` | Yes |
| `description` | text | One-line description. | `compact` | Yes |
| `address` | text | Address. | `compact` | Not provided here |
| `phone` | text | Phone. | `compact` | Not provided here |
| `website` | link | Website. | `compact` | Not provided here |
| `check_in_time` | text | Check-in from. | `compact` | Not provided here |
| `check_out_time` | text | Check-out by. | `compact` | Not provided here |
| `latitude` | number | Latitude. | `standard` | Yes |
| `longitude` | number | Longitude. | `standard` | Yes |
| `amenities` | list of text | Amenities. | `compact` | Yes |
| `images` | list of link | Images. | `standard` | Yes |
| `offers` | list of object | Offers by booking site. | `compact` | Not provided here |
| `offers[].site` | text | Booking site. | `compact` | Not provided here |
| `offers[].price_per_night` | number | Price a night. | `compact` | Not provided here |
| `offers[].total_price` | number | Total price. | `compact` | Not provided here |
| `offers[].url` | link | Booking link. | `standard` | Not provided here |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 443 B, `standard` 2.5 KB, `full` 2.5 KB (measured on the response recorded 2026-12-26 13:48 UTC).

## Paging

About 20 items a page, 40 at most. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0030, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0030 (send `X-Max-Price` to refuse anything above your own limit) |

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
curl -G "https://api.dataxapi.com/v1/google_search/hotels/search" \
  --data-urlencode "query=hotels in Lisbon" \
  --data-urlencode "check_in=2027-03-10" \
  --data-urlencode "check_out=2027-03-12" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_search.hotels.search(query="hotels in Lisbon", check_in="2027-03-10", check_out="2027-03-12")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google_search.hotels.search({ query: "hotels in Lisbon", check_in: "2027-03-10", check_out: "2027-03-12" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call google_search.hotels.search 'query=hotels in Lisbon' check_in=2027-03-10 check_out=2027-03-12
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

Add this to your MCP client, then ask your agent to call `google_search.hotels.search`.

## Responses

### 200

From a response recorded 2026-12-26 13:48 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 50.3 KB in the standard view (9.2 KB compact, 50.3 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "1dc7c653-e4ac-41f2-9383-b8ee31bfdc73",
  "data": {
    "items": [
      {
        "id": "ChgIexampleexampleexampleexampleexample",
        "name": "Harbour View Hotel",
        "price_per_night": 71,
        "total_price": 142,
        "currency": "USD",
        "rating": 4.5,
        "review_count": 609,
        "stars": null,
        "description": "Quiet rooms by the river, with breakfast and a roof terrace.",
        "latitude": 38.7130722,
        "longitude": -9.140006600000001,
        "amenities": [
          "Free breakfast",
          "Free Wi-Fi",
          // … 7 more
        ],
        "images": [
          "https://harbour-view.example.com/room.jpg",
          "https://harbour-view.example.com/room.jpg",
          // … 7 more
        ]
      },
      // … 19 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.hotels.search",
    "result_status": "complete",
    "fetched_at": "2026-12-26T13:48:27.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "address": "capability",
      "phone": "capability",
      "website": "capability",
      "check_in_time": "capability",
      "check_out_time": "capability",
      "offers": "capability"
    },
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

### Empty

From a response recorded 2026-12-26 13:48 UTC. The request ID and balance are made up.

Size as sent: 557 B in the standard view (557 B compact, 557 B full).

```jsonc
{
  "code": "ok",
  "request_id": "dd06d2e8-0d61-46b8-97f0-db88edd841fa",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.hotels.search",
    "result_status": "empty",
    "fetched_at": "2026-12-26T13:48:27.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "address": "capability",
      "phone": "capability",
      "website": "capability",
      "check_in_time": "capability",
      "check_out_time": "capability",
      "offers": "capability"
    },
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "4e7336d5-c780-4bde-8bd2-198920f60358",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": [
    "query is required",
    "check_in is required",
    "check_out is required"
  ],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "e18513d2-9459-4a76-98e5-51b38e884f75",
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
  "request_id": "138b38a7-a6f3-4ecb-9494-133af8b1f70a",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/google_search/hotels/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `google_search.hotels.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/google_search/hotels/search.md and help me use the DataXAPI endpoint google_search.hotels.search (Google Hotels search).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_search%2Fhotels%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_search.hotels.search%20%28Google%20Hotels%20search%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_search%2Fhotels%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_search.hotels.search%20%28Google%20Hotels%20search%29.)

## Related

Part of DataXAPI's Web search and scraping data. The same key also works for: Social media, Creators, Ads, E-commerce, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Web search and scraping data on other platforms: [URL to Markdown](https://dataxapi.com/apis/web/pages/get/), [Web page HTML](https://dataxapi.com/apis/web/html/get/), [Site crawl](https://dataxapi.com/apis/web/pages/list/), [Site URL discovery](https://dataxapi.com/apis/web/urls/list/)

Google Search endpoints: [Google search with page text](https://dataxapi.com/apis/google_search/sources/search/), [Google search results](https://dataxapi.com/apis/google_search/results/search/), [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google Images search](https://dataxapi.com/apis/google_search/images/search/), [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search/), [Google Patents search](https://dataxapi.com/apis/google_search/patents/search/), [Google local results](https://dataxapi.com/apis/google_search/local_results/search/), [Google News search](https://dataxapi.com/apis/google_search/news/search/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/), [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/), [Google Flights search](https://dataxapi.com/apis/google_search/flights/search/), [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list/), [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search/), [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get/), [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search/), [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get/), [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get/), [Google AI Overviews (full)](https://dataxapi.com/apis/google_search/full/ai_overviews/get/), [Google SERP](https://dataxapi.com/apis/google_search/full/results/search/), [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/), [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list/), [Google Shopping search](https://dataxapi.com/apis/google_search/products/search/), [Google Videos search](https://dataxapi.com/apis/google_search/videos/search/), [Google Lens image search](https://dataxapi.com/apis/google_search/lens/search/)

Related: [All Google Search endpoints](https://dataxapi.com/apis/google_search/), [Web search and scraping data](https://dataxapi.com/categories/web-search/), [The hotel object's fields](https://dataxapi.com/docs/objects/hotel/)

## Questions

### How much does the Google Hotels search API cost?

$0.0030 per call. The most one call can cost is $0.0030.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

About 20 items a page, 40 at most. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/google_search/hotels/search/)
