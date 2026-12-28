# TikTok Top Ads search by keyword and country API

Up to 20 TikTok Top Ads a call that ran in one country, by keyword; view=full adds any videos, engagement and markets. $0.12 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/tiktok/creative_center/ads/top/search`
- ID: `tiktok.creative_center.ads.top.search`
- Also known as: TikTok top ads by keyword in a country, TikTok Creative Center keyword country search
- Price: $0.12 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 0–20 items a call, no pagination
- Returns ad, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=tiktok.creative_center.ads.top.search&params=%7B%22query%22%3A%22pr%C3%A9stamo%22%2C%22region%22%3A%22MX%22%7D)
- In Chinese: [TikTok 热门广告搜索（关键词与投放国家）API](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/search/)

## What you get

To find creatives that ran in Mexico, send `query=préstamo&region=MX&view=full`. In the response recorded 2026-12-08 16:08 UTC, the first ad qualified because `MX` was one of its markets: an ad that ran in several countries matches too. The Creative Center matches the search term its own way, so an ad's caption may use other wording. The same request from the command line: `dataxapi call tiktok.creative_center.ads.top.search 'query=préstamo' region=MX view=full`.

| Field | Value |
| --- | --- |
| ext.regions | BR, GT, PT, MX, CL |
| ext.likes | 214534 |
| ext.comments | 2193 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | Search terms, such as préstamo. Example: `préstamo`. |
| `region` | text | Yes | Keep only ads shown in this country or region, by its two-letter code, such as MX or CO. Example: `MX`. |
| `window` | text |  | Top Ads of the last 7, 30 or 180 days; 180 days by default. Values: `7d`, `30d`, `180d` (default). Example: `30d`. |
| `sort` | text |  | In the Creative Center's own recommended order, or by likes, highest first. Values: `relevance` (default), `popular`. Example: `popular`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of ad objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID; pass it unchanged to the ad's get endpoint. | `compact` | Yes |
| `url` | link | The ad's page in the Creative Center's Top Ads. | `compact` | Yes |
| `format` | text | Format of the creative; other is a format of the platform's own. Values: `video`, `image`, `carousel`, `text`, `other`. | `compact` | Yes |
| `title` | text | Headline. | `compact` | The platform has none |
| `text` | text | Body text. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `landing_url` | link | Where a click on the ad leads. | `standard` | Yes |
| `advertiser` | object | Advertiser. | `compact` | Yes |
| `advertiser.id` | text | Advertiser ID. | `compact` | The platform has none |
| `advertiser.name` | text | Advertiser's name. | `compact` | Yes |
| `advertiser.url` | link | The advertiser's page on the platform. | `standard` | The platform has none |
| `advertiser.avatar_url` | link | The advertiser's picture or logo. | `standard` | The platform has none |
| `images` | list of link | Addresses of the ad's images. | `standard` | The platform has none |
| `videos` | list of link | Addresses of the ad's videos; they expire. | `full` | Yes |
| `first_shown_at` | time | When the ad was first shown. | `compact` | The platform has none |
| `last_shown_at` | time | When the ad was last shown; for an ad still running, when the platform last saw it. | `compact` | The platform has none |
| `ext.likes` | integer | Likes on the ad's video. | `full` | Yes |
| `ext.duration` | number | Length of the video, in seconds. | `full` | Yes |
| `ext.cover_url` | link | Cover of the video. | `full` | Yes |
| `ext.objective` | text | Campaign objective, as the platform's own code. | `full` | Yes |
| `ext.industry` | text | The industry the Creative Center files the material under, as the platform's own code (label_ and a string of digits); null where there is none. | `full` | Yes |
| `ext.ctr_rank` | number | Click-through rate rank in Creative Center, for example 0.87 means CTR Top 87%. | `full` | Yes |
| `ext.budget` | text | The Creative Center's budget tier, low, medium or high. Values: `low`, `medium`, `high`. | `full` | Yes |
| `ext.comments` | integer | Comments on the ad's video. | `full` | Yes |
| `ext.shares` | integer | Shares of the ad's video. | `full` | Yes |
| `ext.regions` | list of text | Codes of the countries or regions it was shown in. | `full` | Yes |
| `ext.objectives` | list of text | Codes for all campaign objectives associated with the material. Values: `traffic`, `app_install`, `conversion`, `video_view`, `reach`, `lead_generation`, `product_sales`, `app_promotion`. | `full` | Yes |
| `ext.keywords` | list of text | Material keywords shown by the Creative Center. | `full` | Yes |
| `ext.pattern_labels` | list of text | Creative pattern labels shown by the Creative Center. | `full` | Yes |
| `ext.source` | text | Origin label the Creative Center displays for the material. | `full` | Yes |
| `ext.voice_over` | yes/no | Whether the Creative Center marks the material as having a voice-over. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 244 B, `standard` 424 B, `full` 1.0 KB (measured on the response recorded 2026-12-08 16:08 UTC).

## Paging

0–20 ads a call, with no pagination: `page.has_more` is `false` and `page.next_cursor` is `null`. Send no page number and no `limit`.

The API starts with up to 80 worldwide keyword matches, checks up to 70 distinct creatives for the requested market, and returns up to 20 confirmed matches. Results cover only the candidates checked in that call: where few of them ran in that market, fewer than 20 come back, or none.

## When you are charged

| Case | Charged |
| --- | --- |
| Successful search (`code=ok`) | $0.12, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.12 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-28 06:19 UTC, under price book 190, in effect since 2026-12-28 04:57 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/tiktok/creative_center/ads/top/search" \
  --data-urlencode "query=préstamo" \
  --data-urlencode "region=MX" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.tiktok.creative_center.ads.top.search(query="préstamo", region="MX")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.tiktok.creative_center.ads.top.search({ query: "préstamo", region: "MX" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call tiktok.creative_center.ads.top.search 'query=préstamo' region=MX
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

Add this to your MCP client, then ask your agent to call `tiktok.creative_center.ads.top.search`.

## Responses

### 200

From a response recorded 2026-12-08 16:08 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 2.7 KB in the standard view (1.8 KB compact, 5.7 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "2e43bdda-a740-401c-9cdc-07e2d8612eaa",
  "data": {
    "items": [
      {
        "id": "7235198859484319927",
        "url": "https://ads.tiktok.com/business/creativecenter/topads/7235198859484319927/pc/en",
        "format": "video",
        "text": "Préstamo essentials, 20% off this week only",
        "landing_url": "https://www.pineandoak-home.com/new?utm_source=tiktok",
        "advertiser": { "name": "Pine & Oak Home" }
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
    "capability": "tiktok.creative_center.ads.top.search",
    "result_status": "complete",
    "fetched_at": "2026-12-08T16:08:54.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "title": "platform",
      "advertiser.id": "platform",
      "advertiser.url": "platform",
      "advertiser.avatar_url": "platform",
      "images": "platform",
      "first_shown_at": "platform",
      "last_shown_at": "platform"
    },
    "billing": {
      "amount": "0.12",
      "currency": "USD",
      "balance_after": "9.88"
    }
  }
}
```

### Empty

From a response recorded 2026-12-08 16:09 UTC. The request ID and balance are made up.

Size as sent: 603 B in the standard view (603 B compact, 603 B full).

`meta.result_status=empty` means the search completed and `data.items` is an empty array. On a failure, read the error code and the `charged` field.

```jsonc
{
  "code": "ok",
  "request_id": "7af0907b-bff1-409e-92d5-b7a30f9cd76e",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "tiktok.creative_center.ads.top.search",
    "result_status": "empty",
    "fetched_at": "2026-12-08T16:09:35.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "title": "platform",
      "advertiser.id": "platform",
      "advertiser.url": "platform",
      "advertiser.avatar_url": "platform",
      "images": "platform",
      "first_shown_at": "platform",
      "last_shown_at": "platform"
    },
    "billing": {
      "amount": "0.12",
      "currency": "USD",
      "balance_after": "9.88"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "c153da39-3251-430d-aa8a-bd3ca17dbaee",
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
  "request_id": "658d4f9f-4689-4866-a3d6-2ccc07e84465",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.12",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.12). Top up at top_up_url: $10 at least, about 83 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.12）。到 top_up_url 充值：最低 $10，按这次的价格约够 83 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "89352fd8-10f8-440b-b3db-a3fc8909339c",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/tiktok/creative_center/ads/top/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `tiktok.creative_center.ads.top.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/tiktok/creative_center/ads/top/search.md and help me use the DataXAPI endpoint tiktok.creative_center.ads.top.search (TikTok Top Ads search by keyword and country).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Ftiktok%2Fcreative_center%2Fads%2Ftop%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20tiktok.creative_center.ads.top.search%20%28TikTok%20Top%20Ads%20search%20by%20keyword%20and%20country%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Ftiktok%2Fcreative_center%2Fads%2Ftop%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20tiktok.creative_center.ads.top.search%20%28TikTok%20Top%20Ads%20search%20by%20keyword%20and%20country%29.)

## Related

Part of DataXAPI's Ads data. The same key also works for: Social media, Creators, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

TikTok Creative Center endpoints: [TikTok Creative Center Top Ad detail](https://dataxapi.com/apis/tiktok/creative_center/ads/get/), [TikTok Creative Center Top Ad second by second](https://dataxapi.com/apis/tiktok/creative_center/ads/metrics/), [TikTok Creative Center Top Ads material detail](https://dataxapi.com/apis/tiktok/creative_center/ads/top/get/), [TikTok Creative Center Top Ads by country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/list/), [TikTok Top Ads search by keyword and country](https://dataxapi.com/apis/tiktok/creative_center/ads/top/search/), [TikTok Creative Center Top Ads search](https://dataxapi.com/apis/tiktok/creative_center/ads/search/)

TikTok endpoints: [TikTok Ads Library search](https://dataxapi.com/apis/tiktok/ads/search/), [TikTok Ads Library search by country](https://dataxapi.com/apis/tiktok/ads/region/search/), [TikTok Ads Library ad detail](https://dataxapi.com/apis/tiktok/ads/get/), [TikTok comment replies](https://dataxapi.com/apis/tiktok/comments/replies/list/), [TikTok hashtag videos](https://dataxapi.com/apis/tiktok/hashtags/videos/list/), [TikTok user profile](https://dataxapi.com/apis/tiktok/users/get/), [TikTok user search](https://dataxapi.com/apis/tiktok/users/search/), [TikTok user videos](https://dataxapi.com/apis/tiktok/users/videos/list/), [TikTok video comments](https://dataxapi.com/apis/tiktok/videos/comments/list/), [TikTok video detail](https://dataxapi.com/apis/tiktok/videos/get/), [TikTok video search](https://dataxapi.com/apis/tiktok/videos/search/), [TikTok video transcript](https://dataxapi.com/apis/tiktok/videos/transcript/get/), [TikTok user followers](https://dataxapi.com/apis/tiktok/users/followers/list/), [TikTok trending hashtags](https://dataxapi.com/apis/tiktok/trends/list/), [TikTok user following](https://dataxapi.com/apis/tiktok/users/following/list/), [TikTok For You feed sample](https://dataxapi.com/apis/tiktok/videos/trending/), [TikTok sound detail](https://dataxapi.com/apis/tiktok/music/get/), [TikTok sound videos](https://dataxapi.com/apis/tiktok/music/videos/list/), [TikTok video downloader, no watermark](https://dataxapi.com/apis/tiktok/videos/media/get/), [TikTok audience by country](https://dataxapi.com/apis/tiktok/users/audience/metrics/), [TikTok account region](https://dataxapi.com/apis/tiktok/users/region/get/), [TikTok hashtag ranking snapshots](https://dataxapi.com/apis/tiktok/trends/history/list/)

TikTok Shop endpoints: [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list/), [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [TikTok Shop categories](https://dataxapi.com/apis/tiktok/shop/categories/list/), [TikTok Shop category products](https://dataxapi.com/apis/tiktok/shop/categories/products/list/), [TikTok Shop creator sales](https://dataxapi.com/apis/tiktok/shop/creators/get/), [TikTok Shop creator showcase](https://dataxapi.com/apis/tiktok/shop/creators/products/list/), [TikTok Shop keyword suggestions](https://dataxapi.com/apis/tiktok/shop/keywords/related/), [TikTok Shop variant prices](https://dataxapi.com/apis/tiktok/shop/products/skus/list/), [TikTok Shop best sellers](https://dataxapi.com/apis/tiktok/shop/products/trending/)

Related: [All TikTok Creative Center endpoints](https://dataxapi.com/apis/tiktok/creative_center/), [All TikTok endpoints](https://dataxapi.com/apis/tiktok/), [Ads data](https://dataxapi.com/categories/ads/), [The ad object's fields](https://dataxapi.com/docs/objects/ad/)

## Questions

### How much does the TikTok Top Ads search by keyword and country API cost?

$0.12 per call. The most one call can cost is $0.12.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

0–20 ads a call, with no pagination: page.has_more is false and page.next_cursor is null. Send no page number and no limit. The API starts with up to 80 worldwide keyword matches, checks up to 70 distinct creatives for the requested market, and returns up to 20 confirmed matches. Results cover only the candidates checked in that call: where few of them ran in that market, fewer than 20 come back, or none.

### How long does a call take?

Response time varies with the number of creatives checked. One Mexico keyword search recorded on 2026-12-08 took about 30 seconds. Set a 65-second client timeout if you call the API directly over HTTP; the SDKs default to 65 seconds.

---

Last checked 2026-12-28 06:19 UTC. Catalog revision 1c94505808e40aac. [HTML version](https://dataxapi.com/apis/tiktok/creative_center/ads/top/search/)
