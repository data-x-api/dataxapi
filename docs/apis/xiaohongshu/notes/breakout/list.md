# Xiaohongshu (RedNote) breakout notes by small creators API

Get up to 50 breakout notes by smaller creators with follower counts, engagement, likes and saves. Yesterday’s chart updates daily at 18:00 UTC+8. Covers the past 30 days, from $0.0150 per call with no charge for failures.

- Endpoint: `GET https://api.dataxapi.com/v1/xiaohongshu/notes/breakout/list`
- ID: `xiaohongshu.notes.breakout.list`
- Also known as: Xiaohongshu breakout notes by small creators API
- Price: $0.0150 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 50 a page, everything in one answer, no paging
- Returns breakout note, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=xiaohongshu.notes.breakout.list&params=%7B%22date%22%3A%222026-12-28%22%2C%22category%22%3A%22%E6%97%B6%E5%B0%9A%E7%A9%BF%E6%90%AD%22%7D)
- In Chinese: [小红书低粉黑马爆文榜 API](https://dataxapi.com/zh/apis/xiaohongshu/notes/breakout/list/)

## What you get

The first 8 rows of a response recorded 2026-12-29 18:49 UTC.

| Field | Value |
| --- | --- |
| rank | 1 |
| published_at | 2026-12-27 17:01 UTC |
| likes | 1w+ |
| shares | 134 |
| comments | 83 |
| followers | 1,910 |
| interactions | 1w+ |
| saves | 601 |

## Retain the original count labels

The leading creator in the December 28 fashion chart had 1,910 followers. Likes and total engagement both displayed 1w+. Keep the two labels separate even when they look identical.

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `date` | text | Yes | An archived chart date through yesterday in China, YYYY-MM-DD. Example: `2026-12-28`. |
| `category` | text | Yes | Use one exact chart category: 综合全部、出行代步、医疗保健、休闲爱好、综合杂项、婚庆婚礼、居家装修、影视娱乐、星座情感、拍摄记录、学习教育、旅行度假、亲子育儿、日常生活、科学探索、数码科技、时尚穿搭、化妆美容、个人护理、美味佳肴、职业发展、宠物天地、新闻资讯、体育锻炼、潮流鞋包. Example: `时尚穿搭`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

From yesterday’s chart to posts and comments

Yesterday’s breakout chart updates at 18:00 UTC+8. Use yesterday’s date and category=时尚穿搭. Pass the note id to details and comments. Keep the author ID and raw engagement labels. Compare IDs in the same category tomorrow.

Rolling content discovery · https://github.com/data-x-api/viral-video-finder/blob/main/viral_video_finder.py

Xiaohongshu breakout notes by small creators (xiaohongshu.notes.breakout.list) · Categories per day × Days · $0.015/call · empty result budget $0 · cap $0.015 per call

Xiaohongshu note detail (xiaohongshu.notes.get) · Posts per day × Days · $0.02/call · not-found budget $0.02 · cap $0.02 per call

Xiaohongshu note comments (xiaohongshu.notes.comments.list) · Posts per day × Comment pages per post × Days · $0.02/page · empty result budget $0.02 · No not-found price listed. Reserve the cap and check the receipt. · cap $0.02 per call

Default estimate $0.055. Upper bound $0.055. Fetch one page per call until the cursor ends. Only the listed empty and not-found outcomes replace regular charges. Check receipts for actual charges. Local estimate only, no requests or scheduling.

## Returned fields

`data.items` is a list of breakout note objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `date` | text | Ranking day in China. | `compact` | Yes |
| `category` | text | Chart category. | `compact` | Yes |
| `rank` | integer | Rank, starting at one. | `compact` | Yes |
| `title` | text | Title. | `compact` | Yes |
| `author` | text | Author or account name. | `compact` | Yes |
| `published_at` | time | Publication time. | `compact` | Yes |
| `cover` | link | Cover. | `compact` | Yes |
| `likes` | text | Likes as displayed. | `compact` | Yes |
| `shares` | text | Shares as displayed. | `compact` | Yes |
| `comments` | text | Comments as displayed. | `compact` | Yes |
| `id` | text | Note ID. | `compact` | Yes |
| `author_id` | text | Author ID. | `compact` | Yes |
| `followers` | integer | Author followers. | `compact` | Yes |
| `interactions` | text | Total engagement label. | `compact` | Yes |
| `saves` | text | Saves as displayed. | `compact` | Yes |
| `description` | text | Note excerpt. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `standard` | Yes |
| `estimated_reads` | text | Estimated reads label. | `standard` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 453 B, `standard` 597 B, `full` 597 B (measured on the response recorded 2026-12-29 18:49 UTC).

## Paging

50 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0150, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0150 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2027-01-01 06:16 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/xiaohongshu/notes/breakout/list" \
  --data-urlencode "date=2026-12-28" \
  --data-urlencode "category=时尚穿搭" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.xiaohongshu.notes.breakout.list(date="2026-12-28", category="时尚穿搭")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.xiaohongshu.notes.breakout.list({ date: "2026-12-28", category: "时尚穿搭" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call xiaohongshu.notes.breakout.list date=2026-12-28 'category=时尚穿搭'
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

Add this to your MCP client, then ask your agent to call `xiaohongshu.notes.breakout.list`.

## Responses

### 200

From a response recorded 2026-12-29 18:49 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 29.6 KB in the standard view (22.5 KB compact, 29.6 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "534537f7-e7e8-4d3e-a776-967f5d96f277",
  "data": {
    "items": [
      {
        "date": "2026-12-28",
        "category": "时尚穿搭",
        "rank": 1,
        "title": null,
        "author": "一颗柠檬糖",
        "published_at": "2026-12-27T17:01:46.000Z",
        "cover": "https://www.xiaohongshu.com/explore/69958028000000001e96333f",
        "likes": "1w+",
        "shares": "134",
        "comments": "83",
        "id": "69958028000000001e96333f",
        "author_id": "62d085140000000004c46d2c",
        "followers": 1910,
        "interactions": "1w+",
        "saves": "601",
        "description": null,
        "estimated_reads": null
      },
      // … 49 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 50
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.notes.breakout.list",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:34.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.015",
      "currency": "USD",
      "balance_after": "9.985"
    }
  }
}
```

### 200 · Another example

From a recording of 2026-12-29 18:49 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 414 B in the standard view (414 B compact, 414 B full).

```jsonc
{
  "code": "ok",
  "request_id": "19d35ee7-a470-4004-a678-760b7b0f823e",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "xiaohongshu.notes.breakout.list",
    "result_status": "empty",
    "fetched_at": "2026-12-29T18:49:34.000Z",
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
  "request_id": "e4d605f4-4b44-49ef-9b83-83943ad1809a",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["date is required", "category is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "ff5a0c58-b249-49dd-b5bc-e65958d5b29a",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.015",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.015). Top up at top_up_url: $10 at least, about 666 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.015）。到 top_up_url 充值：最低 $10，按这次的价格约够 666 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "e9d456f2-80be-4e2c-9e05-716e243496ba",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/xiaohongshu/notes/breakout/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `xiaohongshu.notes.breakout.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/xiaohongshu/notes/breakout/list.md and help me use the DataXAPI endpoint xiaohongshu.notes.breakout.list (Xiaohongshu (RedNote) breakout notes by small creators).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fxiaohongshu%2Fnotes%2Fbreakout%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20xiaohongshu.notes.breakout.list%20%28Xiaohongshu%20%28RedNote%29%20breakout%20notes%20by%20small%20creators%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fxiaohongshu%2Fnotes%2Fbreakout%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20xiaohongshu.notes.breakout.list%20%28Xiaohongshu%20%28RedNote%29%20breakout%20notes%20by%20small%20creators%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

Xiaohongshu (RedNote) endpoints: [Xiaohongshu image search](https://dataxapi.com/apis/xiaohongshu/images/search/), [Xiaohongshu note detail](https://dataxapi.com/apis/xiaohongshu/notes/get/), [Xiaohongshu comment replies](https://dataxapi.com/apis/xiaohongshu/comments/replies/list/), [Xiaohongshu note comments](https://dataxapi.com/apis/xiaohongshu/notes/comments/list/), [Xiaohongshu note search](https://dataxapi.com/apis/xiaohongshu/notes/search/), [Xiaohongshu topic notes](https://dataxapi.com/apis/xiaohongshu/topics/notes/list/), [Xiaohongshu topic detail](https://dataxapi.com/apis/xiaohongshu/topics/get/), [Xiaohongshu trends](https://dataxapi.com/apis/xiaohongshu/trends/list/), [Xiaohongshu user profile](https://dataxapi.com/apis/xiaohongshu/users/get/), [Xiaohongshu user notes](https://dataxapi.com/apis/xiaohongshu/users/notes/list/), [Xiaohongshu user search](https://dataxapi.com/apis/xiaohongshu/users/search/), [Xiaohongshu search suggestions](https://dataxapi.com/apis/xiaohongshu/keywords/related/), [Xiaohongshu video note with its video and subtitles](https://dataxapi.com/apis/xiaohongshu/videos/get/), [Xiaohongshu video transcript (video to text)](https://dataxapi.com/apis/xiaohongshu/videos/transcript/get/), [RedNote (Xiaohongshu) image downloader, originals and live photos](https://dataxapi.com/apis/xiaohongshu/notes/media/get/), [RedNote (Xiaohongshu) video downloader](https://dataxapi.com/apis/xiaohongshu/videos/media/get/), [Xiaohongshu Diandian answers](https://dataxapi.com/apis/xiaohongshu/diandian/get/), [Xiaohongshu Diandian app answers](https://dataxapi.com/apis/xiaohongshu/app/diandian/get/), [Xiaohongshu Diandian web answers with screenshots](https://dataxapi.com/apis/xiaohongshu/web/diandian/get/), [Xiaohongshu breakout notes by small creators](https://dataxapi.com/apis/xiaohongshu/notes/breakout/list/)

Xiaohongshu PGY endpoints: [Xiaohongshu PGY keyword search index](https://dataxapi.com/apis/xiaohongshu/pgy/keywords/history/), [Xiaohongshu PGY related keywords](https://dataxapi.com/apis/xiaohongshu/pgy/keywords/related/), [Xiaohongshu PGY creator search](https://dataxapi.com/apis/xiaohongshu/pgy/creators/search/), [Xiaohongshu PGY creator detail](https://dataxapi.com/apis/xiaohongshu/pgy/creators/get/), [Xiaohongshu PGY creator audience profile](https://dataxapi.com/apis/xiaohongshu/pgy/creators/audience/get/), [Xiaohongshu PGY creator metrics](https://dataxapi.com/apis/xiaohongshu/pgy/creators/metrics/), [Xiaohongshu PGY creator notes](https://dataxapi.com/apis/xiaohongshu/pgy/creators/notes/list/), [Xiaohongshu PGY creator follower history](https://dataxapi.com/apis/xiaohongshu/pgy/creators/followers/history/), [Xiaohongshu PGY similar creators](https://dataxapi.com/apis/xiaohongshu/pgy/creators/related/), [Xiaohongshu PGY trending notes](https://dataxapi.com/apis/xiaohongshu/pgy/notes/trending/), [Xiaohongshu PGY creator costs and data summary](https://dataxapi.com/apis/xiaohongshu/pgy/creators/costs/metrics/), [Xiaohongshu PGY creator follower summary](https://dataxapi.com/apis/xiaohongshu/pgy/creators/followers/metrics/), [Xiaohongshu PGY creator core figures history](https://dataxapi.com/apis/xiaohongshu/pgy/creators/costs/history/), [Xiaohongshu PGY note metrics](https://dataxapi.com/apis/xiaohongshu/pgy/notes/get/), [Xiaohongshu PGY content search](https://dataxapi.com/apis/xiaohongshu/pgy/posts/search/), [Xiaohongshu PGY keyword overview](https://dataxapi.com/apis/xiaohongshu/pgy/keywords/metrics/), [Xiaohongshu livestream buyer search](https://dataxapi.com/apis/xiaohongshu/pgy/live_creators/search/)

Xiaohongshu Shop endpoints: [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/), [Xiaohongshu product reviews](https://dataxapi.com/apis/xiaohongshu/shop/products/reviews/list/), [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/), [Xiaohongshu storefront profile](https://dataxapi.com/apis/xiaohongshu/shop/sellers/get/), [Xiaohongshu shop inventory](https://dataxapi.com/apis/xiaohongshu/shop/sellers/products/list/)

Related: [All Xiaohongshu (RedNote) endpoints](https://dataxapi.com/apis/xiaohongshu/), [Social media data](https://dataxapi.com/categories/social/), [The breakout note object's fields](https://dataxapi.com/docs/objects/breakout_note/)

## Questions

### How much does the Xiaohongshu (RedNote) breakout notes by small creators API cost?

$0.0150 per call. The most one call can cost is $0.0150.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

50 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

---

Last checked 2027-01-01 06:16 UTC. Catalog revision 7dca118fb25c8e0c. [HTML version](https://dataxapi.com/apis/xiaohongshu/notes/breakout/list/)
