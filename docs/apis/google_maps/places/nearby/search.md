# Google Maps nearby search API

Search Google Maps for places and businesses by words around a latitude and longitude, about 20 a page, with more pages behind a cursor: name, category, address, coordinates, phone, website, rating, review count, one-line description and place ID. Up to 20 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/google_maps/places/nearby/search`
- ID: `google_maps.places.nearby.search`
- Also known as: google maps search nearby, places near coordinates, google maps nearby businesses, search around a point on google maps
- Price: $0.0020 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 20 a page, a page, with a cursor for the next
- Returns place, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=google_maps.places.nearby.search&params=%7B%22query%22%3A%22pizza%22%2C%22coordinates%22%3A%2237.7749%2C-122.4194%22%7D)
- In Chinese: [Google 地图周边搜索 API](https://dataxapi.com/zh/apis/google_maps/places/nearby/search/)

## What you get

The first 4 rows of a response recorded 2026-12-02 07:01 UTC.

| Field | Value |
| --- | --- |
| latitude | 40.72 |
| longitude | -73.99 |
| rating | 4.8 |
| metrics.reviews | 1,257 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | What to look for, as typed into Google Maps' search box (such as pizza). Example: `pizza`. |
| `coordinates` | text | Yes | The point to look around: latitude and longitude in decimal degrees, separated by a comma (such as 40.7128,-74.006). Example: `37.7749,-122.4194`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 20) pages, at most 5, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of place objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID of the place (Google's place ID); pass it unchanged to the endpoint that lists the place's reviews. | `compact` | Yes |
| `url` | link | Link that opens the place on the map. | `compact` | Yes |
| `name` | text | Name of the place. | `compact` | Yes |
| `category` | text | Main category, in the map's words (such as Coffee shop). | `compact` | Yes |
| `categories` | list of text | Every category the map lists for it, the main one included. | `standard` | Yes |
| `description` | text | The map's one-line description of it; null where it has none. | `standard` | Yes |
| `address` | text | Full address, as the map writes it. | `compact` | Yes |
| `latitude` | number | Latitude, in decimal degrees. | `compact` | Yes |
| `longitude` | number | Longitude, in decimal degrees. | `compact` | Yes |
| `phone` | text | Phone number the place lists, as the map writes it (with or without the country code); null where it lists none. | `compact` | Yes |
| `website` | link | Website the place lists; null where it lists none. | `compact` | Yes |
| `rating` | number | Visitors' rating, out of 5; null for a place nobody has reviewed. | `compact` | Yes |
| `metrics` | object | Place counts. | `compact` | Yes |
| `metrics.reviews` | integer | Reviews. | `compact` | Yes |
| `hours` | list of object | Opening hours, one entry a day from Monday to Sunday; null where the map gives none. | `standard` | Not provided here |
| `hours[].day` | text | Day of the week: monday to sunday. Values: `monday`, `tuesday`, `wednesday`, `thursday`, `friday`, `saturday`, `sunday`. | `standard` | Not provided here |
| `hours[].hours` | text | Hours that day, in the map's words: from when to when, or closed, or open all day. | `standard` | Not provided here |
| `permanently_closed` | yes/no | Whether the map marks it permanently closed. | `standard` | Not provided here |
| `image_url` | link | The place's main photo on the map. | `standard` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 389 B, `standard` 671 B, `full` 671 B (measured on the response recorded 2026-12-02 07:01 UTC).

## Paging

20 items a page. The page size is the platform's; with `limit` one request gets several pages, at most 5, each charged as one call ($0.002), so at most $0.01.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 1 hour. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0020, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0020 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 5 pages: $0.0100 at most; with `X-Max-Price`, only the pages it covers |

Prices as read 2026-12-28 06:19 UTC, under price book 190, in effect since 2026-12-28 04:57 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/google_maps/places/nearby/search" \
  --data-urlencode "query=pizza" \
  --data-urlencode "coordinates=37.7749,-122.4194" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.google_maps.places.nearby.search(query="pizza", coordinates="37.7749,-122.4194")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.google_maps.places.nearby.search({ query: "pizza", coordinates: "37.7749,-122.4194" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call google_maps.places.nearby.search query=pizza coordinates=37.7749,-122.4194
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

Add this to your MCP client, then ask your agent to call `google_maps.places.nearby.search`.

## Responses

### 200

From a response recorded 2026-12-02 07:01 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 3.8 KB in the standard view (2.4 KB compact, 3.8 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "ee034278-ed4e-4b05-8a52-c7893bd7ec9e",
  "data": {
    "items": [
      {
        "id": "ChIJG4talQhPmIr0fEzOjVmdpe_",
        "url": "https://www.google.com/maps/place/?q=place_id:ChIJG4talQhPmIr0fEzOjVmdpe_",
        "name": "Harbor Pizza",
        "category": "Pizza",
        "categories": ["Pizza"],
        "description": null,
        "address": "101 Broadway, New York, NY 10001",
        "latitude": 40.723033,
        "longitude": -73.98969,
        "phone": "+1 212-555-0179",
        "website": "https://www.harborpizza.com/",
        "rating": 4.8,
        "metrics": { "reviews": 1257 },
        "image_url": "https://lh3.googleusercontent.com/p/6vGAZPipOJ5EYJjpJZnXC_evJ_Yx0W88Nyt1Y7W5=w408-h306"
      },
      // … 4 more
    ]
  },
  "page": {
    "next_cursor": "c1.RBh5ccAwH_0S1myp2pub4cxutN87HQoQ7bqdEoT_",
    "cursor_expires_at": "2026-12-02T08:01:11.000Z",
    "has_more": true,
    "returned": 5
  },
  "warnings": [],
  "meta": {
    "capability": "google_maps.places.nearby.search",
    "result_status": "complete",
    "fetched_at": "2026-12-02T07:01:11.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "hours": "capability",
      "permanently_closed": "capability"
    },
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

### Empty

From a recording of 2026-12-02 07:01 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 469 B in the standard view (469 B compact, 469 B full).

```jsonc
{
  "code": "ok",
  "request_id": "2ba555b0-3e45-4a90-bd8a-a6d83edfcecf",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "google_maps.places.nearby.search",
    "result_status": "empty",
    "fetched_at": "2026-12-02T07:01:11.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "hours": "capability",
      "permanently_closed": "capability"
    },
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "756618c8-4810-450c-bbd0-528917cb3d94",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["query is required", "coordinates is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "de6cfeaf-6231-4592-bb9a-a98ffd71ce50",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.002",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.002). Top up at top_up_url: $10 at least, about 5,000 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.002）。到 top_up_url 充值：最低 $10，按这次的价格约够 5,000 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "d2ab00ae-43f7-4ede-bb6e-4aff00285e14",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/google_maps/places/nearby/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `google_maps.places.nearby.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/google_maps/places/nearby/search.md and help me use the DataXAPI endpoint google_maps.places.nearby.search (Google Maps nearby search).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_maps%2Fplaces%2Fnearby%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_maps.places.nearby.search%20%28Google%20Maps%20nearby%20search%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fgoogle_maps%2Fplaces%2Fnearby%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20google_maps.places.nearby.search%20%28Google%20Maps%20nearby%20search%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More E-commerce data on other platforms: [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list/), [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/), [Xiaohongshu product reviews](https://dataxapi.com/apis/xiaohongshu/shop/products/reviews/list/), [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/), [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/), [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get/), [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search/), [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list/), [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/), [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get/), [AliExpress product reviews](https://dataxapi.com/apis/aliexpress/products/reviews/list/), [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search/), [Amazon product details](https://dataxapi.com/apis/amazon/products/get/), [Amazon seller offers](https://dataxapi.com/apis/amazon/products/offers/list/), [Amazon product reviews](https://dataxapi.com/apis/amazon/products/reviews/list/), [Amazon product search](https://dataxapi.com/apis/amazon/products/search/), [Amazon stock level](https://dataxapi.com/apis/amazon/products/stock/get/), [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending/), [eBay product search](https://dataxapi.com/apis/ebay/products/search/), [eBay sold listings](https://dataxapi.com/apis/ebay/sold/list/)

Google Maps endpoints: [Google Maps place search](https://dataxapi.com/apis/google_maps/places/search/), [Google Maps place details](https://dataxapi.com/apis/google_maps/places/get/), [Google Maps place reviews](https://dataxapi.com/apis/google_maps/places/reviews/list/), [Google Maps nearby search](https://dataxapi.com/apis/google_maps/places/nearby/search/), [Google Maps business contacts](https://dataxapi.com/apis/google_maps/contacts/search/)

Related: [E-commerce data](https://dataxapi.com/categories/commerce/), [The place object's fields](https://dataxapi.com/docs/objects/place/)

## Questions

### How much does the Google Maps nearby search API cost?

$0.0020 per call. The most one call (one page) can cost is $0.0020. With limit, one request is at most 5 pages, $0.0100.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

20 items a page. The page size is the platform's; with limit one request gets several pages, at most 5, each charged as one call ($0.002), so at most $0.01. For the next page pass page.next_cursor as cursor; a cursor is valid for 1 hour. page.has_more is false on the last page.

---

Last checked 2026-12-28 06:19 UTC. Catalog revision 1c94505808e40aac. [HTML version](https://dataxapi.com/apis/google_maps/places/nearby/search/)
