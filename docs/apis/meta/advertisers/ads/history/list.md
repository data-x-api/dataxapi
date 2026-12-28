# Meta advertiser ad history API

Find an advertiser's running and stopped ads in the Meta Ad Library by its page ID. Filter by campaign status, dates shown, country and creative type. Up to 30 ads per page. Up to 30 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/meta/advertisers/ads/history/list`
- ID: `meta.advertisers.ads.history.list`
- Also known as: Facebook page inactive ads, Meta advertiser ads by date range
- Price: $0.0020 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 30 a page, a page, with a cursor for the next
- Returns ad, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=meta.advertisers.ads.history.list&params=%7B%22id%22%3A%22182162001806727%22%7D)
- In Chinese: [Meta 广告主历史广告 API](https://dataxapi.com/zh/apis/meta/advertisers/ads/history/list/)

## What you get

The first 3 rows of a response recorded 2026-12-03 16:57 UTC.

| Field | Value |
| --- | --- |
| format | image |
| first_shown_at | 2023-08-15 07:00 UTC |
| last_shown_at | 2026-03-30 07:00 UTC |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | Yes | The advertiser's page ID in the Meta Ad Library. Meta advertiser search finds it by name. Example: `182162001806727`. |
| `region` | text |  | Only ads delivered in this country or region, by its two-letter code; all of them when left out. Example: `US`. |
| `sort` | text |  | By impressions, highest first, or newest first. Values: `popular` (default), `latest`. Example: `popular`. |
| `type` | text |  | Only image ads or only video ads; all of them when left out. Values: `image`, `video`. Example: `video`. |
| `status` | text |  | all includes running and stopped ads (default). inactive returns only stopped ads, with ext.active false and last_shown_at set to the day they stopped. Values: `all` (default), `inactive`. Example: `inactive`. |
| `since` | time |  | Only ads shown on or after this date, in YYYY-MM-DD. Example: `2026-11-01`. |
| `until` | time |  | Only ads shown on or before this date, in YYYY-MM-DD, at or after since. Example: `2026-12-03`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 30) pages, at most 4, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of ad objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID; pass it unchanged to the ad's get endpoint. | `compact` | Yes |
| `url` | link | The ad's page in the platform's ad library. | `compact` | Yes |
| `format` | text | Format of the creative; other is a format of the platform's own. Values: `video`, `image`, `carousel`, `text`, `other`. | `compact` | Yes |
| `title` | text | Headline. | `compact` | Yes |
| `text` | text | Body text. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `landing_url` | link | Where a click on the ad leads. | `standard` | Yes |
| `advertiser` | object | Advertiser. | `compact` | Yes |
| `advertiser.id` | text | Advertiser ID. | `compact` | Yes |
| `advertiser.name` | text | Advertiser's name. | `compact` | Yes |
| `advertiser.url` | link | The advertiser's page on the platform. | `standard` | Yes |
| `advertiser.avatar_url` | link | The advertiser's picture or logo. | `standard` | Yes |
| `images` | list of link | Addresses of the ad's images. | `standard` | Yes |
| `videos` | list of link | Addresses of the ad's videos; they expire. | `full` | Yes |
| `first_shown_at` | time | When the ad was first shown. | `compact` | Yes |
| `last_shown_at` | time | When the ad was last shown; for an ad still running, when the platform last saw it. | `compact` | Yes |
| `ext.format_label` | text | What the platform itself calls this ad format, as it words it (VIDEO, DPA, DCO, say). | `full` | Yes |
| `ext.active` | yes/no | Whether the ad is running now. | `full` | Yes |
| `ext.platforms` | object | Where it is delivered: a yes or no for each platform. | `full` | Yes |
| `ext.platforms.facebook` | yes/no | Whether it is delivered on Facebook. | `full` | Yes |
| `ext.platforms.instagram` | yes/no | Whether it is delivered on Instagram. | `full` | Yes |
| `ext.platforms.messenger` | yes/no | Whether it is delivered on Messenger. | `full` | Yes |
| `ext.platforms.audience_network` | yes/no | Whether it is delivered on the Audience Network (third-party apps and sites). | `full` | Yes |
| `ext.platforms.threads` | yes/no | Whether it is delivered on Threads. | `full` | Yes |
| `ext.platforms.whatsapp` | yes/no | Whether it is delivered on WhatsApp. | `full` | Yes |
| `ext.cta` | text | Text of the call-to-action button. | `full` | Yes |
| `ext.cards` | list of object | Each card of a carousel or of an ad with several versions; empty for an ad of one image or one video. | `full` | Yes |
| `ext.cards[].title` | text | The card's headline. | `full` | Yes |
| `ext.cards[].text` | text | The card's body text. | `full` | Yes |
| `ext.cards[].landing_url` | link | Where a click on the card leads. | `full` | Yes |
| `ext.cards[].image_url` | link | The card's image. | `full` | Yes |
| `ext.cards[].video_url` | link | The card's video; it expires. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 368 B, `standard` 2.6 KB, `full` 5.3 KB (measured on the response recorded 2026-12-03 16:57 UTC).

## Paging

30 items a page. The page size is the platform's; with `limit` one request gets several pages, at most 4, each charged as one call ($0.002), so at most $0.008.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 1 hour. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0020, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0020 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 4 pages: $0.0080 at most; with `X-Max-Price`, only the pages it covers |

Prices as read 2026-12-28 06:19 UTC, under price book 190, in effect since 2026-12-28 04:57 UTC; the Playground reads the price in force before a run.

## If the object does not exist

An unknown advertiser or an advertiser with no matching ads returns an empty list.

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
curl -G "https://api.dataxapi.com/v1/meta/advertisers/ads/history/list" \
  --data-urlencode "id=182162001806727" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.meta.advertisers.ads.history.list(id="182162001806727")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.meta.advertisers.ads.history.list({ id: "182162001806727" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call meta.advertisers.ads.history.list id=182162001806727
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

Add this to your MCP client, then ask your agent to call `meta.advertisers.ads.history.list`.

## Responses

### 200

From a response recorded 2026-12-03 16:57 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 13.5 KB in the standard view (2.2 KB compact, 27.1 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "36d6de6d-9e88-489c-a6af-6960e206a86a",
  "data": {
    "items": [
      {
        "id": "1480967053710364",
        "url": "https://www.facebook.com/ads/library/?id=1480967053710364",
        "format": "image",
        "title": "Weekend hiking essentials, 20% off this week only",
        "text": "Start weekend hiking with the kit made for beginners",
        "landing_url": "https://www.pineandoak-home.com/new?utm_source=meta",
        "advertiser": {
          "id": "193342684438884",
          "name": "Lumen Outdoor",
          "url": "https://www.facebook.com/profile.php?id=193342684438884",
          "avatar_url": "https://scontent.xx.fbcdn.net/v/t39.30808-1/424042529_115237624500150_n.jpg"
        },
        "images": [
          "https://scontent.xx.fbcdn.net/v/t39.35426-6/490552794_107080615463621_n.jpg",
          "https://scontent.xx.fbcdn.net/v/t39.35426-6/496546184_109357481602896_n.jpg",
          // … 4 more
        ],
        "first_shown_at": "2023-08-15T07:00:00.000Z",
        "last_shown_at": "2026-03-30T07:00:00.000Z"
      },
      // … 4 more
    ]
  },
  "page": {
    "next_cursor": "c1.BEuzTrHawNmDmInfggy4ngt_LgMuBnEG6CQvD_Ne",
    "cursor_expires_at": "2026-12-03T17:57:00.000Z",
    "has_more": true,
    "returned": 5
  },
  "warnings": [],
  "meta": {
    "capability": "meta.advertisers.ads.history.list",
    "result_status": "complete",
    "fetched_at": "2026-12-03T16:57:00.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

### Empty

From a response recorded 2026-12-03 16:57 UTC. The request ID and balance are made up.

Size as sent: 416 B in the standard view (416 B compact, 416 B full).

```jsonc
{
  "code": "ok",
  "request_id": "8d8e16bc-434c-4802-b3ed-f08be8930136",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "meta.advertisers.ads.history.list",
    "result_status": "empty",
    "fetched_at": "2026-12-03T16:57:00.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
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
  "request_id": "2e8c528b-7589-41fb-883a-b527ee50064d",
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
  "request_id": "8d023826-64e6-4884-8a62-013b6cb206fc",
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
  "request_id": "af53b816-475b-4bb1-b437-1cc86b805b6d",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/meta/advertisers/ads/history/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `meta.advertisers.ads.history.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/meta/advertisers/ads/history/list.md and help me use the DataXAPI endpoint meta.advertisers.ads.history.list (Meta advertiser ad history).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fmeta%2Fadvertisers%2Fads%2Fhistory%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20meta.advertisers.ads.history.list%20%28Meta%20advertiser%20ad%20history%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fmeta%2Fadvertisers%2Fads%2Fhistory%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20meta.advertisers.ads.history.list%20%28Meta%20advertiser%20ad%20history%29.)

## Related

Part of DataXAPI's Ads data. The same key also works for: Social media, Creators, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Ads data on other platforms: [Google ad detail](https://dataxapi.com/apis/google/ads/get/), [Google Ads Transparency Center video links](https://dataxapi.com/apis/google/ads/media/get/), [Google advertiser's ads](https://dataxapi.com/apis/google/advertisers/ads/list/), [Google ads by website domain](https://dataxapi.com/apis/google/domains/ads/list/), [LinkedIn ad detail](https://dataxapi.com/apis/linkedin/ads/get/), [LinkedIn Ad Library search](https://dataxapi.com/apis/linkedin/ads/search/), [TikTok Ads Library search](https://dataxapi.com/apis/tiktok/ads/search/), [TikTok Ads Library search by country](https://dataxapi.com/apis/tiktok/ads/region/search/), [TikTok Ads Library ad detail](https://dataxapi.com/apis/tiktok/ads/get/), [TikTok Creative Center Top Ad detail](https://dataxapi.com/apis/tiktok/creative_center/ads/get/), [TikTok Creative Center Top Ads material detail](https://dataxapi.com/apis/tiktok/creative_center/ads/top/get/), [TikTok Creative Center Top Ads by country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/list/), [TikTok Top Ads search by keyword and country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/search/), [TikTok Creative Center Top Ads search](https://dataxapi.com/apis/tiktok/creative_center/ads/search/), [Google advertiser search](https://dataxapi.com/apis/google/advertisers/search/), [TikTok Creative Center Top Ad second by second](https://dataxapi.com/apis/tiktok/creative_center/ads/metrics/)

Meta Ad Library endpoints: [Meta ad detail](https://dataxapi.com/apis/meta/ads/get/), [Meta Ad Library search](https://dataxapi.com/apis/meta/ads/search/), [Meta Ad Library history search](https://dataxapi.com/apis/meta/ads/history/search/), [Meta ad video transcript](https://dataxapi.com/apis/meta/ads/transcript/get/), [Meta advertiser's ads](https://dataxapi.com/apis/meta/advertisers/ads/list/), [Meta advertiser ad history](https://dataxapi.com/apis/meta/advertisers/ads/history/list/), [Meta advertiser search](https://dataxapi.com/apis/meta/advertisers/search/)

Related: [All Meta Ad Library endpoints](https://dataxapi.com/apis/meta/), [Ads data](https://dataxapi.com/categories/ads/), [The ad object's fields](https://dataxapi.com/docs/objects/ad/)

## Questions

### How much does the Meta advertiser ad history API cost?

$0.0020 per call. The most one call (one page) can cost is $0.0020. With limit, one request is at most 4 pages, $0.0080.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

30 items a page. The page size is the platform's; with limit one request gets several pages, at most 4, each charged as one call ($0.002), so at most $0.008. For the next page pass page.next_cursor as cursor; a cursor is valid for 1 hour. page.has_more is false on the last page.

### What happens if the object does not exist?

An unknown advertiser or an advertiser with no matching ads returns an empty list.

---

Last checked 2026-12-28 06:19 UTC. Catalog revision 1c94505808e40aac. [HTML version](https://dataxapi.com/apis/meta/advertisers/ads/history/list/)
