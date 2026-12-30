# Douyin hashtag search API

Search Douyin hashtags (challenges) by terms, a page at a time: the hashtag's ID, name, description, views and people taking part. With the ID, list the videos under it. About 19 items a call, 20 at most; $0.0200 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/douyin/hashtags/search`
- ID: `douyin.hashtags.search`
- Also known as: douyin challenge search, douyin topic search, douyin hashtags
- Price: $0.0200 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: up to 20 a page, a page, with a cursor for the next
- Returns topic, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=douyin.hashtags.search&params=%7B%22query%22%3A%22%E9%9C%B2%E8%90%A5%22%7D)
- In Chinese: [抖音话题搜索 API](https://dataxapi.com/zh/apis/douyin/hashtags/search/)

## What you get

Figures, prices and dates recorded 2026-11-28 07:55 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Name of the topic | 露营装备推荐 |
| Views of the topic | 74,348,769,301 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | Search terms. Example: `露营`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 19) pages, at most 6, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of topic objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID; pass it unchanged to the endpoints that get the topic and list the posts under it. On this platform: The hashtag's ID, a string of digits, to pass unchanged to douyin.hashtags.videos.list for the videos under it. | `compact` | Yes |
| `name` | text | Name of the topic. | `compact` | Yes |
| `url` | link | Link that opens the topic. | `compact` | Yes |
| `description` | text | What the topic says it is about; null when it says nothing. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `metrics` | object | Topic counts. | `compact` | Yes |
| `metrics.views` | integer | Views of the topic. On this platform: Plays of the videos under the hashtag, in all. | `compact` | Yes |
| `metrics.posts` | integer | Posts under the topic. | `compact` | The platform has none |
| `ext.participants` | integer | People who took part in the hashtag (accounts that posted with it). | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 180 B, `standard` 180 B, `full` 210 B (measured on the response recorded 2026-11-28 07:55 UTC).

## Paging

About 19 items a page, 20 at most. The page size is the platform's; with `limit` one request gets several pages, at most 6, each charged as one call ($0.02), so at most $0.12.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 1 hour. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0200, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0200 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 6 pages: $0.12 at most; with `X-Max-Price`, only the pages it covers |

Prices as read 2026-12-30 06:16 UTC, under price book 196, in effect since 2026-12-29 21:33 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/douyin/hashtags/search" \
  --data-urlencode "query=露营" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.hashtags.search(query="露营")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.douyin.hashtags.search({ query: "露营" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call douyin.hashtags.search 'query=露营'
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

Add this to your MCP client, then ask your agent to call `douyin.hashtags.search`.

## Responses

### 200

From a response recorded 2026-11-28 07:55 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 3.8 KB in the standard view (3.8 KB compact, 4.4 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "28a2597e-40ee-4e89-9f2a-7de4ae1a5cc9",
  "data": {
    "items": [
      {
        "id": "7646594423484454350",
        "name": "露营装备推荐",
        "url": "https://www.douyin.com/video/7646594423484454350",
        "description": null,
        "metrics": { "views": 74348769301 }
      },
      // … 18 more
    ]
  },
  "page": {
    "next_cursor": "c1.Pq7I_2Ucq4LCKZDlVvJcsoK5EiY0gpdKVNHuX5fF",
    "cursor_expires_at": "2026-11-28T08:55:10.000Z",
    "has_more": true,
    "returned": 19
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.hashtags.search",
    "result_status": "complete",
    "fetched_at": "2026-11-28T07:55:10.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "metrics.posts": "platform" },
    "billing": {
      "amount": "0.02",
      "currency": "USD",
      "balance_after": "9.98"
    }
  }
}
```

### Empty

From a recording of 2026-11-28 07:55 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 431 B in the standard view (431 B compact, 431 B full).

```jsonc
{
  "code": "ok",
  "request_id": "42369d4d-8560-4781-931c-fe3e6cb7d1af",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.hashtags.search",
    "result_status": "empty",
    "fetched_at": "2026-11-28T07:55:10.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "metrics.posts": "platform" },
    "billing": {
      "amount": "0.02",
      "currency": "USD",
      "balance_after": "9.98"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "b7f4d371-7e75-47f6-aa30-1a30ff7b6bf8",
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
  "request_id": "0eb01b21-79e1-42d4-b436-3a4f28a856e0",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.02",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.02). Top up at top_up_url: $10 at least, about 500 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.02）。到 top_up_url 充值：最低 $10，按这次的价格约够 500 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "442e066a-6b7f-4e71-adea-1903c69fa653",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/douyin/hashtags/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `douyin.hashtags.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/douyin/hashtags/search.md and help me use the DataXAPI endpoint douyin.hashtags.search (Douyin hashtag search).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdouyin%2Fhashtags%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20douyin.hashtags.search%20%28Douyin%20hashtag%20search%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdouyin%2Fhashtags%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20douyin.hashtags.search%20%28Douyin%20hashtag%20search%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

Douyin endpoints: [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/), [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/), [Douyin hot search board](https://dataxapi.com/apis/douyin/trends/list/), [Douyin user profile](https://dataxapi.com/apis/douyin/users/get/), [Douyin creator engagement and follower trends](https://dataxapi.com/apis/douyin/users/history/), [Douyin user search](https://dataxapi.com/apis/douyin/users/search/), [Douyin user videos](https://dataxapi.com/apis/douyin/users/videos/list/), [Douyin video comments](https://dataxapi.com/apis/douyin/videos/comments/list/), [Douyin video detail](https://dataxapi.com/apis/douyin/videos/get/), [Douyin video transcript (video to text)](https://dataxapi.com/apis/douyin/videos/transcript/get/), [Douyin video play count](https://dataxapi.com/apis/douyin/videos/metrics/), [Douyin related videos](https://dataxapi.com/apis/douyin/videos/related/), [Douyin video search](https://dataxapi.com/apis/douyin/videos/search/), [Douyin trending videos](https://dataxapi.com/apis/douyin/videos/trending/), [Douyin search suggestions](https://dataxapi.com/apis/douyin/keywords/related/), [Douyin live search](https://dataxapi.com/apis/douyin/lives/search/), [Douyin hashtag search](https://dataxapi.com/apis/douyin/hashtags/search/), [Douyin music search](https://dataxapi.com/apis/douyin/music/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/), [Douyin video downloader, no watermark](https://dataxapi.com/apis/douyin/videos/media/get/), [Douyin music detail](https://dataxapi.com/apis/douyin/music/get/), [Douyin live room status](https://dataxapi.com/apis/douyin/live/rooms/get/), [Douyin videos using a sound](https://dataxapi.com/apis/douyin/tracks/videos/list/), [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get/), [Douyin trending keyword history](https://dataxapi.com/apis/douyin/trends/history/list/), [Douyin hot video comment keywords](https://dataxapi.com/apis/douyin/videos/comment_keywords/list/), [Douyin hot video likes by province](https://dataxapi.com/apis/douyin/videos/like_provinces/list/), [Douyin posts in bulk](https://dataxapi.com/apis/douyin/videos/batch/get/), [Douyin creator profiles in bulk](https://dataxapi.com/apis/douyin/users/batch/get/), [Douyin user videos (backup)](https://dataxapi.com/apis/douyin/backup/users/videos/list/), [Douyin video search (backup)](https://dataxapi.com/apis/douyin/backup/videos/search/)

Douyin trend-index endpoints: [Douyin trend-index brand trends](https://dataxapi.com/apis/douyin/index/brands/history/), [Douyin trend-index brand comparison](https://dataxapi.com/apis/douyin/index/brands/metrics/), [Douyin trend-index creator top videos](https://dataxapi.com/apis/douyin/index/creators/videos/list/), [Douyin trend-index creator follower profile](https://dataxapi.com/apis/douyin/index/creators/audience/get/), [Douyin trend-index creator core metrics](https://dataxapi.com/apis/douyin/index/creators/metrics/), [Douyin trend-index keyword audience](https://dataxapi.com/apis/douyin/index/keywords/audience/get/), [Douyin trend-index keyword trends](https://dataxapi.com/apis/douyin/index/keywords/history/), [Douyin trend-index related keywords](https://dataxapi.com/apis/douyin/index/keywords/related/), [Douyin trend-index live hot topics](https://dataxapi.com/apis/douyin/index/trends/list/), [Douyin trend-index keyword hot videos](https://dataxapi.com/apis/douyin/index/videos/search/)

Douyin Xingtu endpoints: [Douyin Xingtu creator rate card](https://dataxapi.com/apis/douyin/xingtu/creators/rates/get/), [Douyin Xingtu creator search](https://dataxapi.com/apis/douyin/xingtu/creators/search/), [Douyin Xingtu creator profile](https://dataxapi.com/apis/douyin/xingtu/creators/get/), [Douyin Xingtu creator audience](https://dataxapi.com/apis/douyin/xingtu/creators/audience/get/), [Douyin Xingtu creator metrics](https://dataxapi.com/apis/douyin/xingtu/creators/metrics/), [Douyin Xingtu creator video performance](https://dataxapi.com/apis/douyin/xingtu/creators/videos/list/), [Douyin Xingtu creator content keywords](https://dataxapi.com/apis/douyin/xingtu/creators/keywords/get/), [Douyin Xingtu creator index scores](https://dataxapi.com/apis/douyin/xingtu/creators/scores/get/), [Douyin Xingtu creator content mix](https://dataxapi.com/apis/douyin/xingtu/creators/content_mix/get/), [Douyin Xingtu creator conversion](https://dataxapi.com/apis/douyin/xingtu/creators/conversion/get/), [Douyin Xingtu marketing calendar](https://dataxapi.com/apis/douyin/xingtu/campaigns/list/), [Douyin Xingtu video report: plays and completion rate](https://dataxapi.com/apis/douyin/xingtu/videos/get/), [Douyin Xingtu creator audience (backup)](https://dataxapi.com/apis/douyin/xingtu/backup/creators/audience/get/)

Related: [All Douyin endpoints](https://dataxapi.com/apis/douyin/), [Social media data](https://dataxapi.com/categories/social/), [The topic object's fields](https://dataxapi.com/docs/objects/topic/)

## Questions

### How much does the Douyin hashtag search API cost?

$0.0200 per call. The most one call (one page) can cost is $0.0200. With limit, one request is at most 6 pages, $0.12.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

About 19 items a page, 20 at most. The page size is the platform's; with limit one request gets several pages, at most 6, each charged as one call ($0.02), so at most $0.12. For the next page pass page.next_cursor as cursor; a cursor is valid for 1 hour. page.has_more is false on the last page.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/douyin/hashtags/search/)
