# Google hotel details and offers API

Look up one hotel by ID: the nightly and total price and booking link on each site that sells it, with its address, phone, website, check-in and check-out times and amenities. One object a call; $0.0030 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/google_search/hotels/get`
- ID: `google_search.hotels.get`
- Also known as: hotel details, hotel price comparison, hotel offers by booking site
- Price: $0.0030 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one hotel object
- Returns hotel, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=google_search.hotels.get&params=%7B%22id%22%3A%22ChgI4ICPwr242aEBGgwvZy8xMnZyNjhmamYQAQ%22%2C%22check_in%22%3A%222027-03-10%22%2C%22check_out%22%3A%222027-03-12%22%7D)
- In Chinese: [Google 酒店详情与报价 API](https://dataxapi.com/zh/apis/google_search/hotels/get/)

## What you get

The first 2 rows of a response recorded 2026-12-26 13:48 UTC.

| price_per_night | total_price |
| --- | --- |
| 80.33 | 160.65 |
| 71.21 | 142.41 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | Yes | The hotel's ID, from a Google Hotels search. Example: `ChgI4ICPwr242aEBGgwvZy8xMnZyNjhmamYQAQ`. |
| `check_in` | text | Yes | Check-in date, such as 2027-03-10, not in the past. Example: `2027-03-10`. |
| `check_out` | text | Yes | Check-out date, after the check-in, up to 30 nights. Example: `2027-03-12`. |
| `region` | text |  | The country the prices are seen from, two uppercase letters, default US; HK and TW are not taken. Example: `GB`. |
| `adults` | integer |  | Adults in the room, 1 to 6, default 2. Example: `1`. |
| `currency` | text |  | Currency of the prices, a three-letter code such as EUR, default USD. Example: `CNY`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one hotel object. Preview: the structure may change, announced beforehand.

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
| `stars` | integer | Star class; null where it has none. | `compact` | Not provided here |
| `description` | text | One-line description. | `compact` | Not provided here |
| `address` | text | Address. | `compact` | Yes |
| `phone` | text | Phone. | `compact` | Yes |
| `website` | link | Website. | `compact` | Yes |
| `check_in_time` | text | Check-in from. | `compact` | Yes |
| `check_out_time` | text | Check-out by. | `compact` | Yes |
| `latitude` | number | Latitude. | `standard` | Yes |
| `longitude` | number | Longitude. | `standard` | Yes |
| `amenities` | list of text | Amenities. | `compact` | Yes |
| `images` | list of link | Images. | `standard` | Yes |
| `offers` | list of object | Offers by booking site. | `compact` | Yes |
| `offers[].site` | text | Booking site. | `compact` | Yes |
| `offers[].price_per_night` | number | Price a night. | `compact` | Yes |
| `offers[].total_price` | number | Total price. | `compact` | Yes |
| `offers[].url` | link | Booking link. | `standard` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 1.8 KB, `standard` 17.5 KB, `full` 17.5 KB (measured on the response recorded 2026-12-26 13:48 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0030, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0030 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-31 06:19 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

## If the object does not exist

The answer is 404 `not_found` and nothing is charged. `reason` says which: `not_found` (it does not exist) or `private_or_deleted`.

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
| 404 | `not_found` | The object does not exist, is private or was deleted | No | No |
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
curl -G "https://api.dataxapi.com/v1/google_search/hotels/get" \
  --data-urlencode "id=ChgI4ICPwr242aEBGgwvZy8xMnZyNjhmamYQAQ" \
  --data-urlencode "check_in=2027-03-10" \
  --data-urlencode "check_out=2027-03-12" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_search.hotels.get(id="ChgI4ICPwr242aEBGgwvZy8xMnZyNjhmamYQAQ", check_in="2027-03-10", check_out="2027-03-12")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google_search.hotels.get({ id: "ChgI4ICPwr242aEBGgwvZy8xMnZyNjhmamYQAQ", check_in: "2027-03-10", check_out: "2027-03-12" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call google_search.hotels.get id=ChgI4ICPwr242aEBGgwvZy8xMnZyNjhmamYQAQ check_in=2027-03-10 check_out=2027-03-12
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

Add this to your MCP client, then ask your agent to call `google_search.hotels.get`.

## Responses

### 200

From a response recorded 2026-12-26 13:48 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 17.8 KB in the standard view (2.2 KB compact, 17.8 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "fd9e5a34-4636-4d6a-83ad-8190aff4dfbd",
  "data": {
    "item": {
      "id": "ChgI4ICPwr242aEBGgwvZy8xMnZyNjhmamYQAQ",
      "name": "Harbour View Hotel",
      "price_per_night": 71.20703,
      "total_price": 142.41406,
      "currency": "USD",
      "rating": 4.5,
      "review_count": 609,
      "address": "18 Harbour Street, Lisbon, Portugal",
      "phone": "+351 210 000 000",
      "website": "https://harbour-view.example.com/",
      "check_in_time": "15:00",
      "check_out_time": "12:00",
      "latitude": 38.7130722,
      "longitude": -9.140006600000001,
      "amenities": [
        "Wi-Fi",
        "Smoke-free property",
        // … 29 more
      ],
      "images": [
        "https://harbour-view.example.com/room.jpg",
        "https://harbour-view.example.com/room.jpg",
        // … 7 more
      ],
      "offers": [
        {
          "site": "Hotel website",
          "price_per_night": 80.32575,
          "total_price": 160.6515,
          "url": "https://travel.example.com/book/harbour-view"
        },
        {
          "site": "Example Stays",
          "price_per_night": 71.20703,
          "total_price": 142.41406,
          "url": "https://travel.example.com/book/harbour-view"
        },
        // … 11 more
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.hotels.get",
    "result_status": "complete",
    "fetched_at": "2026-12-26T13:48:27.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "description": "capability", "stars": "capability" },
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
  "request_id": "1b546cc1-6d3a-4752-ac88-1937cb783327",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": [
    "id is required",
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
  "request_id": "12e2d3fc-eb4f-4980-a5d7-b88d61a12abd",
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

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "46fbf1a2-2e10-4eb0-a177-7c3fc247699c",
  "message": "The object does not exist, is private or was deleted",
  "message_zh": "对象不存在、私密或已删除",
  "charged": false,
  "retry": "no",
  "retry_after_seconds": null,
  "param": null,
  "reason": "not_found",
  "docs_url": "https://dataxapi.com/docs/errors#not_found"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "aff40db8-b39e-4100-a288-f2e4a54b2f30",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/google_search/hotels/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `google_search.hotels.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/google_search/hotels/get.md and help me use the DataXAPI endpoint google_search.hotels.get (Google hotel details and offers).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_search%2Fhotels%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_search.hotels.get%20%28Google%20hotel%20details%20and%20offers%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_search%2Fhotels%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_search.hotels.get%20%28Google%20hotel%20details%20and%20offers%29.)

## Related

Part of DataXAPI's Web search and scraping data. The same key also works for: Social media, Creators, Ads, E-commerce, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Web search and scraping data on other platforms: [URL to Markdown](https://dataxapi.com/apis/web/pages/get/), [Web page HTML](https://dataxapi.com/apis/web/html/get/), [Site crawl](https://dataxapi.com/apis/web/pages/list/), [Site URL discovery](https://dataxapi.com/apis/web/urls/list/)

Google Search endpoints: [Google search with page text](https://dataxapi.com/apis/google_search/sources/search/), [Google search results](https://dataxapi.com/apis/google_search/results/search/), [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google Images search](https://dataxapi.com/apis/google_search/images/search/), [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search/), [Google Patents search](https://dataxapi.com/apis/google_search/patents/search/), [Google local results](https://dataxapi.com/apis/google_search/local_results/search/), [Google News search](https://dataxapi.com/apis/google_search/news/search/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/), [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/), [Google Flights search](https://dataxapi.com/apis/google_search/flights/search/), [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list/), [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search/), [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get/), [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search/), [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get/), [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get/), [Google AI Overviews (full)](https://dataxapi.com/apis/google_search/full/ai_overviews/get/), [Google SERP](https://dataxapi.com/apis/google_search/full/results/search/), [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/), [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list/), [Google Shopping search](https://dataxapi.com/apis/google_search/products/search/), [Google Videos search](https://dataxapi.com/apis/google_search/videos/search/), [Google Lens image search](https://dataxapi.com/apis/google_search/lens/search/)

Related: [All Google Search endpoints](https://dataxapi.com/apis/google_search/), [Web search and scraping data](https://dataxapi.com/categories/web-search/), [The hotel object's fields](https://dataxapi.com/docs/objects/hotel/)

## Questions

### How much does the Google hotel details and offers API cost?

$0.0030 per call. The most one call can cost is $0.0030.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2026-12-31 06:19 UTC. Catalog revision d47997e3f68b38b0. [HTML version](https://dataxapi.com/apis/google_search/hotels/get/)
