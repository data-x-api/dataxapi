# Google Flights search API

Search Google Flights for one day between two airports, one way or round trip: each flight's price, airline, flight numbers, times, stops and total duration. About 20 items a call, 100 at most; $0.0030 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/google_search/flights/search`
- ID: `google_search.flights.search`
- Also known as: google flights, flights, airfare, flight search, flight prices, cheap flights, search flights
- Price: $0.0030 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: up to 100 a page, everything in one answer, no paging
- Returns flight, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=google_search.flights.search&params=%7B%22origin%22%3A%22JFK%22%2C%22destination%22%3A%22LHR%22%2C%22depart_date%22%3A%222027-03-10%22%7D)
- In Chinese: [Google 航班搜索 API](https://dataxapi.com/zh/apis/google_search/flights/search/)

## What you get

The first row of a response recorded 2026-12-26 13:48 UTC.

| duration_minutes |
| --- |
| 427 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `origin` | text | Yes | Three-letter code of the departure airport, such as JFK. Example: `JFK`. |
| `destination` | text | Yes | Three-letter code of the arrival airport, such as LHR. Example: `LHR`. |
| `depart_date` | text | Yes | Departure date, such as 2027-03-10, not in the past. Example: `2027-03-10`. |
| `return_date` | text |  | Return date; one way when left out. With it, outbound flights are listed, each at the lowest round-trip price going out on it; return flights are not listed. Example: `2027-03-17`. |
| `max_stops` | integer |  | Most stops, 0 to 2; 0 for nonstop only. Example: `0`. |
| `cabin` | text |  | Cabin: economy, premium_economy, business or first. Values: `economy` (default), `premium_economy`, `business`, `first`. Example: `business`. |
| `adults` | integer |  | Adults, 1 to 9, default 1; prices are for all travelers together. Example: `2`. |
| `children` | integer |  | Children, 0 to 8. Example: `1`. |
| `currency` | text |  | Currency of the prices, a three-letter code such as EUR, default USD. Example: `CNY`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of flight objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `flight_numbers` | text | Flight numbers, those of a connection in order, such as BA178, BA950. | `compact` | Yes |
| `airline` | text | Airline. | `compact` | Yes |
| `price` | number | Price for all travelers; null where Google shows none. | `compact` | Yes |
| `price_covers` | text | one_way: this flight alone; round_trip_from: the cheapest round trip that goes out on this flight. Values: `one_way`, `round_trip_from`. | `compact` | Yes |
| `currency` | text | Currency of the prices. | `compact` | Yes |
| `stops` | integer | Stops; 0 is nonstop. | `compact` | Yes |
| `duration_minutes` | integer | Total minutes, layovers included. | `compact` | Yes |
| `co2_kg` | integer | Estimated CO2, in kilograms. | `standard` | Yes |
| `legs` | list of object | Each leg. | `compact` | Yes |
| `legs[].flight_number` | text | Flight number. | `compact` | Yes |
| `legs[].departure_airport` | text | Departure airport code. | `compact` | Yes |
| `legs[].arrival_airport` | text | Arrival airport code. | `compact` | Yes |
| `legs[].departs_at` | text | Local departure time, such as 2027-03-10 08:15. | `compact` | Yes |
| `legs[].arrives_at` | text | Local arrival time. | `compact` | Yes |
| `legs[].duration_minutes` | integer | Minutes in the air. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 335 B, `standard` 348 B, `full` 348 B (measured on the response recorded 2026-12-26 13:48 UTC).

## Paging

About 20 items a page, 100 at most. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0030, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0030 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-30 06:16 UTC, under price book 196, in effect since 2026-12-29 21:33 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/google_search/flights/search" \
  --data-urlencode "origin=JFK" \
  --data-urlencode "destination=LHR" \
  --data-urlencode "depart_date=2027-03-10" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_search.flights.search(origin="JFK", destination="LHR", depart_date="2027-03-10")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google_search.flights.search({ origin: "JFK", destination: "LHR", depart_date: "2027-03-10" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call google_search.flights.search origin=JFK destination=LHR depart_date=2027-03-10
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

Add this to your MCP client, then ask your agent to call `google_search.flights.search`.

## Responses

### 200

From a response recorded 2026-12-26 13:48 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 7.2 KB in the standard view (6.9 KB compact, 7.2 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "575af831-2fcf-46d6-8295-40b220ef4479",
  "data": {
    "items": [
      {
        "flight_numbers": "EX178",
        "airline": "Example Airways",
        "price": 315,
        "price_covers": "one_way",
        "currency": "USD",
        "stops": 0,
        "duration_minutes": 427,
        "co2_kg": 613,
        "legs": [
          {
            "flight_number": "EX178",
            "departure_airport": "JFK",
            "arrival_airport": "LHR",
            "departs_at": "2027-03-10 09:33",
            "arrives_at": "2027-03-10 21:40",
            "duration_minutes": 427
          }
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
    "capability": "google_search.flights.search",
    "result_status": "complete",
    "fetched_at": "2026-12-26T13:48:27.000Z",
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

From a response recorded 2026-12-26 13:50 UTC. The request ID and balance are made up.

Size as sent: 411 B in the standard view (411 B compact, 411 B full).

```jsonc
{
  "code": "ok",
  "request_id": "638696cc-5393-4713-950d-9175f4f9148d",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.flights.search",
    "result_status": "empty",
    "fetched_at": "2026-12-26T13:50:50.000Z",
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

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "cfa64952-bb7c-4bac-a0a5-8529da5adb1d",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": [
    "origin is required",
    "destination is required",
    "depart_date is required"
  ],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "6ef6d120-e5af-49da-96a7-00e328be6c80",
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
  "request_id": "c8f268ad-ac91-4b90-a9f0-b915de1a13ca",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/google_search/flights/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `google_search.flights.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/google_search/flights/search.md and help me use the DataXAPI endpoint google_search.flights.search (Google Flights search).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_search%2Fflights%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_search.flights.search%20%28Google%20Flights%20search%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_search%2Fflights%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_search.flights.search%20%28Google%20Flights%20search%29.)

## Related

Part of DataXAPI's Web search and scraping data. The same key also works for: Social media, Creators, Ads, E-commerce, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Web search and scraping data on other platforms: [URL to Markdown](https://dataxapi.com/apis/web/pages/get/), [Web page HTML](https://dataxapi.com/apis/web/html/get/), [Site crawl](https://dataxapi.com/apis/web/pages/list/), [Site URL discovery](https://dataxapi.com/apis/web/urls/list/)

Google Search endpoints: [Google search with page text](https://dataxapi.com/apis/google_search/sources/search/), [Google search results](https://dataxapi.com/apis/google_search/results/search/), [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google Images search](https://dataxapi.com/apis/google_search/images/search/), [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search/), [Google Patents search](https://dataxapi.com/apis/google_search/patents/search/), [Google local results](https://dataxapi.com/apis/google_search/local_results/search/), [Google News search](https://dataxapi.com/apis/google_search/news/search/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/), [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/), [Google Flights search](https://dataxapi.com/apis/google_search/flights/search/), [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list/), [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search/), [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get/), [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search/), [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get/), [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get/), [Google AI Overviews (full)](https://dataxapi.com/apis/google_search/full/ai_overviews/get/), [Google SERP](https://dataxapi.com/apis/google_search/full/results/search/), [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/), [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list/), [Google Shopping search](https://dataxapi.com/apis/google_search/products/search/), [Google Videos search](https://dataxapi.com/apis/google_search/videos/search/), [Google Lens image search](https://dataxapi.com/apis/google_search/lens/search/)

Related: [All Google Search endpoints](https://dataxapi.com/apis/google_search/), [Web search and scraping data](https://dataxapi.com/categories/web-search/), [The flight object's fields](https://dataxapi.com/docs/objects/flight/)

## Questions

### How much does the Google Flights search API cost?

$0.0030 per call. The most one call can cost is $0.0030.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

About 20 items a page, 100 at most. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/google_search/flights/search/)
