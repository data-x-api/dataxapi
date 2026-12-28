# TikTok Ads Library search by country API

Search a country's TikTok Ads Library by keyword or advertiser name. Covers the EU, EEA, United Kingdom, Brazil and Turkey, returning ad headlines, advertiser names, dates shown and reach brackets. Up to 12 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/tiktok/ads/region/search`
- ID: `tiktok.ads.region.search`
- Also known as: TikTok Brazil ad library search, TikTok regional ads library
- Price: $0.0020 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 12 a page, a page, with a cursor for the next
- Returns ad, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=tiktok.ads.region.search&params=%7B%22region%22%3A%22BR%22%2C%22query%22%3A%22empr%C3%A9stimo%22%7D)
- In Chinese: [TikTok 广告库按国家搜索 API](https://dataxapi.com/zh/apis/tiktok/ads/region/search/)

## What you get

Figures, prices and dates recorded 2026-12-03 17:26 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Headline | Start empréstimo with the kit made for beginners |
| Advertiser's name | Lumen Outdoor |
| When the ad was first shown | 2026-11-17 |
| When the ad was last shown | 2026-11-18 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `region` | text | Yes | Country or region whose library to search. One of AT, BE, BG, HR, CY, CZ, DK, EE, FI, FR, DE, GR, HU, IE, IT, LV, LT, LU, MT, NL, PL, PT, RO, SK, SI, ES, SE, IS, LI, NO, GB, BR, TR. Results follow the library's order, roughly newest first. Example: `BR`. |
| `query` | text | give exactly one of `query`, `advertiser` | Search terms. Example: `empréstimo`. |
| `advertiser` | text | give exactly one of `query`, `advertiser` | Advertiser name as registered in the library. Supply this or query. Example: `Nike`. |
| `window` | text |  | Limit the search to 7, 30, 90 or 365 recent days of library history. Values: `7d`, `30d`, `90d`, `365d`. Example: `90d`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 12) pages, at most 9, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of ad objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID; pass it unchanged to the ad's get endpoint. | `compact` | Yes |
| `url` | link | The ad's page in the platform's ad library. | `compact` | Yes |
| `format` | text | Format of the creative; other is a format of the platform's own. Values: `video`, `image`, `carousel`, `text`, `other`. | `compact` | Depends on the request |
| `title` | text | Headline. | `compact` | Yes |
| `text` | text | Body text. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Not provided here |
| `landing_url` | link | Where a click on the ad leads. | `standard` | Not provided here |
| `advertiser` | object | Advertiser. | `compact` | Yes |
| `advertiser.id` | text | Advertiser ID. | `compact` | Depends on the request |
| `advertiser.name` | text | Advertiser's name. | `compact` | Yes |
| `advertiser.url` | link | The advertiser's page on the platform. | `standard` | The platform has none |
| `advertiser.avatar_url` | link | The advertiser's picture or logo. | `standard` | The platform has none |
| `images` | list of link | Addresses of the ad's images. | `standard` | Depends on the request |
| `videos` | list of link | Addresses of the ad's videos; they expire. | `full` | Yes |
| `first_shown_at` | time | When the ad was first shown. | `compact` | Yes |
| `last_shown_at` | time | When the ad was last shown; for an ad still running, when the platform last saw it. | `compact` | Yes |
| `ext.audience_range` | text | Bracket of people reached, as the platform words it; null where it gives none. | `full` | Yes |
| `ext.category` | text | What the ads library says the ad is about, as it words it; null where it says nothing. | `full` | Depends on the request |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

With `query`, `region`: `format`, `images`, `advertiser.id`, `ext.category` not returned.

With `query`, `region`, `window=7d`: `format`, `images`, `advertiser.id`, `ext.category` not returned.

With `query`, `region`, `window=30d`: `format`, `images`, `advertiser.id`, `ext.category` not returned.

With `query`, `region`, `window=90d`: `format`, `images`, `advertiser.id`, `ext.category` not returned.

With `query`, `region`, `window=365d`: `format`, `images`, `advertiser.id`, `ext.category` not returned.

With `advertiser`, `region`: `format`, `images`, `advertiser.id`, `ext.category` not returned.

With `advertiser`, `region`, `window=7d`: `format`, `images`, `advertiser.id`, `ext.category` not returned.

With `advertiser`, `region`, `window=30d`: `format`, `images`, `advertiser.id`, `ext.category` not returned.

With `advertiser`, `region`, `window=90d`: `format`, `images`, `advertiser.id`, `ext.category` not returned.

With `advertiser`, `region`, `window=365d`: `format`, `images`, `advertiser.id`, `ext.category` not returned.

Typical size of one item: `compact` 252 B, `standard` 252 B, `full` 852 B (measured on the response recorded 2026-12-03 17:26 UTC).

## Paging

12 items a page. The page size is the platform's; with `limit` one request gets several pages, at most 9, each charged as one call ($0.002), so at most $0.018.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 1 hour. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0020, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0020 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 9 pages: $0.0180 at most; with `X-Max-Price`, only the pages it covers |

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
curl -G "https://api.dataxapi.com/v1/tiktok/ads/region/search" \
  --data-urlencode "region=BR" \
  --data-urlencode "query=empréstimo" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.ads.region.search(region="BR", query="empréstimo")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.tiktok.ads.region.search({ region: "BR", query: "empréstimo" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call tiktok.ads.region.search region=BR 'query=empréstimo'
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

Add this to your MCP client, then ask your agent to call `tiktok.ads.region.search`.

## Responses

### 200

From a response recorded 2026-12-03 17:26 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 1.9 KB in the standard view (1.9 KB compact, 4.8 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "fefce2ac-b094-422e-98e4-aa5af5e9834c",
  "data": {
    "items": [
      {
        "id": "1844871612768845",
        "url": "https://library.tiktok.com/ads/detail/?ad_id=1844871612768845",
        "title": "Start empréstimo with the kit made for beginners",
        "advertiser": { "name": "Lumen Outdoor" },
        "first_shown_at": "2026-11-17T00:00:00.000Z",
        "last_shown_at": "2026-11-18T00:00:00.000Z"
      },
      // … 4 more
    ]
  },
  "page": {
    "next_cursor": "c1.K2oEGlrZkCGo5lFORBBTlEIBCbRzxlnROSv1OJrb",
    "cursor_expires_at": "2026-12-03T18:26:00.000Z",
    "has_more": true,
    "returned": 5
  },
  "warnings": [],
  "meta": {
    "capability": "tiktok.ads.region.search",
    "result_status": "complete",
    "fetched_at": "2026-12-03T17:26:00.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "text": "capability",
      "landing_url": "capability",
      "advertiser.url": "platform",
      "advertiser.avatar_url": "platform",
      "format": "capability",
      "images": "capability",
      "advertiser.id": "capability",
      "ext.category": "capability"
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

From a recording of 2026-12-03 17:26 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 617 B in the standard view (617 B compact, 617 B full).

```jsonc
{
  "code": "ok",
  "request_id": "50097217-8244-4901-8587-98159d804d3b",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "tiktok.ads.region.search",
    "result_status": "empty",
    "fetched_at": "2026-12-03T17:26:00.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "text": "capability",
      "landing_url": "capability",
      "advertiser.url": "platform",
      "advertiser.avatar_url": "platform",
      "format": "capability",
      "images": "capability",
      "advertiser.id": "capability",
      "ext.category": "capability"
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
  "request_id": "3505bbf5-5f08-4e08-b41d-71f9d160d06a",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": [
    "region is required",
    "give exactly one of query, advertiser"
  ],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "07d9d719-8ad4-405c-9a54-db76cf226cd0",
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
  "request_id": "1a5265fc-e7d4-44fa-b8a0-9c570b293096",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/tiktok/ads/region/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `tiktok.ads.region.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/tiktok/ads/region/search.md and help me use the DataXAPI endpoint tiktok.ads.region.search (TikTok Ads Library search by country).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Ftiktok%2Fads%2Fregion%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20tiktok.ads.region.search%20%28TikTok%20Ads%20Library%20search%20by%20country%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Ftiktok%2Fads%2Fregion%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20tiktok.ads.region.search%20%28TikTok%20Ads%20Library%20search%20by%20country%29.)

## Related

Part of DataXAPI's Ads data. The same key also works for: Social media, Creators, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

TikTok endpoints: [TikTok Ads Library search](https://dataxapi.com/apis/tiktok/ads/search/), [TikTok Ads Library search by country](https://dataxapi.com/apis/tiktok/ads/region/search/), [TikTok Ads Library ad detail](https://dataxapi.com/apis/tiktok/ads/get/), [TikTok comment replies](https://dataxapi.com/apis/tiktok/comments/replies/list/), [TikTok hashtag videos](https://dataxapi.com/apis/tiktok/hashtags/videos/list/), [TikTok user profile](https://dataxapi.com/apis/tiktok/users/get/), [TikTok user search](https://dataxapi.com/apis/tiktok/users/search/), [TikTok user videos](https://dataxapi.com/apis/tiktok/users/videos/list/), [TikTok video comments](https://dataxapi.com/apis/tiktok/videos/comments/list/), [TikTok video detail](https://dataxapi.com/apis/tiktok/videos/get/), [TikTok video search](https://dataxapi.com/apis/tiktok/videos/search/), [TikTok video transcript](https://dataxapi.com/apis/tiktok/videos/transcript/get/), [TikTok user followers](https://dataxapi.com/apis/tiktok/users/followers/list/), [TikTok trending hashtags](https://dataxapi.com/apis/tiktok/trends/list/), [TikTok user following](https://dataxapi.com/apis/tiktok/users/following/list/), [TikTok For You feed sample](https://dataxapi.com/apis/tiktok/videos/trending/), [TikTok sound detail](https://dataxapi.com/apis/tiktok/music/get/), [TikTok sound videos](https://dataxapi.com/apis/tiktok/music/videos/list/), [TikTok video downloader, no watermark](https://dataxapi.com/apis/tiktok/videos/media/get/), [TikTok audience by country](https://dataxapi.com/apis/tiktok/users/audience/metrics/), [TikTok account region](https://dataxapi.com/apis/tiktok/users/region/get/), [TikTok hashtag ranking snapshots](https://dataxapi.com/apis/tiktok/trends/history/list/)

TikTok Creative Center endpoints: [TikTok Creative Center Top Ad detail](https://dataxapi.com/apis/tiktok/creative_center/ads/get/), [TikTok Creative Center Top Ad second by second](https://dataxapi.com/apis/tiktok/creative_center/ads/metrics/), [TikTok Creative Center Top Ads material detail](https://dataxapi.com/apis/tiktok/creative_center/ads/top/get/), [TikTok Creative Center Top Ads by country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/list/), [TikTok Top Ads search by keyword and country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/search/), [TikTok Creative Center Top Ads search](https://dataxapi.com/apis/tiktok/creative_center/ads/search/)

TikTok Shop endpoints: [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list/), [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [TikTok Shop categories](https://dataxapi.com/apis/tiktok/shop/categories/list/), [TikTok Shop category products](https://dataxapi.com/apis/tiktok/shop/categories/products/list/), [TikTok Shop creator sales](https://dataxapi.com/apis/tiktok/shop/creators/get/), [TikTok Shop creator showcase](https://dataxapi.com/apis/tiktok/shop/creators/products/list/), [TikTok Shop keyword suggestions](https://dataxapi.com/apis/tiktok/shop/keywords/related/), [TikTok Shop variant prices](https://dataxapi.com/apis/tiktok/shop/products/skus/list/), [TikTok Shop best sellers](https://dataxapi.com/apis/tiktok/shop/products/trending/)

Related: [All TikTok endpoints](https://dataxapi.com/apis/tiktok/), [Ads data](https://dataxapi.com/categories/ads/), [The ad object's fields](https://dataxapi.com/docs/objects/ad/)

## Questions

### How much does the TikTok Ads Library search by country API cost?

$0.0020 per call. The most one call (one page) can cost is $0.0020. With limit, one request is at most 9 pages, $0.0180.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

12 items a page. The page size is the platform's; with limit one request gets several pages, at most 9, each charged as one call ($0.002), so at most $0.018. For the next page pass page.next_cursor as cursor; a cursor is valid for 1 hour. page.has_more is false on the last page.

---

Last checked 2026-12-28 06:19 UTC. Catalog revision 1c94505808e40aac. [HTML version](https://dataxapi.com/apis/tiktok/ads/region/search/)
