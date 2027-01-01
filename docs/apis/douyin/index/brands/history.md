# Douyin trend-index brand trends API

Get a brand's day-by-day search, content and spread indexes on Douyin over a date range, from the platform's own index tool. An index is the platform's score, not a count; days are calendar days in China time (UTC+8). One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/douyin/index/brands/history`
- ID: `douyin.index.brands.history`
- Also known as: douyin brand trend, douyin brand index, brand popularity on douyin
- Price: $0.0020 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one brand index history object
- Returns brand index history, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=douyin.index.brands.history&params=%7B%22brand%22%3A%22%E6%B3%A1%E6%B3%A1%E7%8E%9B%E7%89%B9%22%2C%22since%22%3A%222026-09-01T00%3A00%3A00Z%22%2C%22until%22%3A%222026-09-30T00%3A00%3A00Z%22%7D)
- In Chinese: [抖音巨量算数品牌指数趋势 API](https://dataxapi.com/zh/apis/douyin/index/brands/history/)

## What you get

The first 7 rows of a response recorded 2026-10-12 21:56 UTC for 泡泡玛特.

| date | search_index | content_index | spread_index |
| --- | --- | --- | --- |
| 2026-09-01 | 121,864 | 41,224 | 75,601 |
| 2026-09-02 | 122,413 | 46,057 | 77,637 |
| 2026-09-03 | 122,213 | 45,504 | 77,642 |
| 2026-09-04 | 122,205 | 54,042 | 78,337 |
| 2026-09-05 | 124,682 | 42,229 | 77,377 |
| 2026-09-06 | 124,155 | 42,738 | 76,569 |
| 2026-09-07 | 121,751 | 41,525 | 76,108 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `brand` | text | Yes | Brand name. Index data is currently available for only some brands. Failed requests are free. Example: `泡泡玛特`. |
| `since` | time |  | The first day wanted: the China-time (UTC+8) calendar day this moment falls on; left out, the 30 days that end on until. Example: `2026-09-01T00:00:00Z`. |
| `until` | time |  | The last day wanted, read the same way. The platform publishes a day or two late: a day it has no figure for yet has a null index; left out, yesterday. Example: `2026-09-30T00:00:00Z`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one brand index history object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `brand` | text | The brand's name. | `compact` | Yes |
| `category` | text | The industry the platform files the brand under, in its words. | `compact` | Yes |
| `points` | list of object | The indexes day by day, one entry a day, oldest first. | `compact` | Yes |
| `points[].date` | time | The day: a calendar day in China time (UTC+8), written as midnight UTC of its date (8 a.m. that day in China); passed back as since or until it asks for that same day. | `compact` | Yes |
| `points[].search_index` | integer | Search index: how much the brand was searched, not a count of searches. | `compact` | Yes |
| `points[].content_index` | integer | Content index: how much content about the brand there was, not a count of posts. | `compact` | Yes |
| `points[].spread_index` | integer | Spread index: how far that content travelled, not a count. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 2.9 KB, `standard` 2.9 KB, `full` 2.9 KB (measured on the response recorded 2026-10-12 21:56 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0020, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0020 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2027-01-01 06:16 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

## If the object does not exist

When no day you asked for has figures yet, the answer is 404 `not_found`, and `charged` and `amount` in the body say what this one cost: the platform publishes a day or two late, so end on an earlier day. A brand name it does not list ends in a failed read instead, so check the name first.

## Errors

Every error has the same structure: `code`, `message`, `charged`, `retry`, `retry_after_seconds`, `param`, `docs_url`.

| HTTP | Code | Meaning | Charged | Retry |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | A parameter is invalid | As the answer's charged field says | After a fix |
| 400 | `request_not_served` | This combination of parameters cannot be served at present | No | After a fix |
| 400 | `max_price_exceeded` | The most this call could cost is above the limit you set | No | After a fix |
| 401 | `unauthorized` | No credential was sent, or it is invalid, disabled or expired | No | No |
| 402 | `insufficient_balance` | The balance is too low | No | After a fix |
| 402 | `key_budget_exceeded` | This key's spending limit does not cover the call | No | After a fix |
| 402 | `run_budget_exceeded` | This run's amount or call limit does not cover the call | No | No |
| 403 | `account_suspended` | The account is suspended | No | No |
| 403 | `forbidden` | This credential may not use that option | No | No |
| 403 | `key_scope_denied` | This key may not call this endpoint | No | No |
| 404 | `not_found` | The object does not exist, is private or was deleted | As the answer's charged field says | No |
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
curl -G "https://api.dataxapi.com/v1/douyin/index/brands/history" \
  --data-urlencode "brand=泡泡玛特" \
  --data-urlencode "since=2026-09-01T00:00:00Z" \
  --data-urlencode "until=2026-09-30T00:00:00Z" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.index.brands.history(brand="泡泡玛特", since="2026-09-01T00:00:00Z", until="2026-09-30T00:00:00Z")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.douyin.index.brands.history({ brand: "泡泡玛特", since: "2026-09-01T00:00:00Z", until: "2026-09-30T00:00:00Z" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call douyin.index.brands.history 'brand=泡泡玛特' since=2026-09-01T00:00:00Z until=2026-09-30T00:00:00Z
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

Add this to your MCP client, then ask your agent to call `douyin.index.brands.history`.

## Responses

### 200

From a response recorded 2026-10-12 21:56 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 3.2 KB in the standard view (3.2 KB compact, 3.2 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "5c4f8386-6175-4b89-8343-d268358f330b",
  "data": {
    "item": {
      "brand": "泡泡玛特",
      "category": "母婴",
      "points": [
        {
          "date": "2026-09-01T00:00:00Z",
          "search_index": 121864,
          "content_index": 41224,
          "spread_index": 75601
        },
        {
          "date": "2026-09-02T00:00:00Z",
          "search_index": 122413,
          "content_index": 46057,
          "spread_index": 77637
        },
        {
          "date": "2026-09-03T00:00:00Z",
          "search_index": 122213,
          "content_index": 45504,
          "spread_index": 77642
        },
        {
          "date": "2026-09-04T00:00:00Z",
          "search_index": 122205,
          "content_index": 54042,
          "spread_index": 78337
        },
        {
          "date": "2026-09-05T00:00:00Z",
          "search_index": 124682,
          "content_index": 42229,
          "spread_index": 77377
        },
        {
          "date": "2026-09-06T00:00:00Z",
          "search_index": 124155,
          "content_index": 42738,
          "spread_index": 76569
        },
        {
          "date": "2026-09-07T00:00:00Z",
          "search_index": 121751,
          "content_index": 41525,
          "spread_index": 76108
        },
        // … 23 more
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.index.brands.history",
    "result_status": "complete",
    "fetched_at": "2026-10-12T21:56:40.000Z",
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
  "request_id": "3bd522f7-1e45-45ac-8da5-ccad20f74316",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["brand is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "744281fb-a482-49af-a4cd-4fe33e7e74cb",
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

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "4addaf56-3a5e-4af2-93e2-7dd5378772d2",
  "message": "The object does not exist, is private or was deleted",
  "message_zh": "对象不存在、私密或已删除",
  "charged": true,
  "amount": "0.002",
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
  "request_id": "9ae36fba-0221-4e91-a4ba-5f7ab51344ae",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

This recorded response is 7,479 tokens as the platform's own JSON, 1,138 as DataXAPI's JSON, and 1,086 as an AI reads it through DataXAPI's MCP server: 85% fewer (counted 2026-11-06).

[This example as a JSON file](https://dataxapi.com/apis/douyin/index/brands/history.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `douyin.index.brands.history`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/douyin/index/brands/history.md and help me use the DataXAPI endpoint douyin.index.brands.history (Douyin trend-index brand trends).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdouyin%2Findex%2Fbrands%2Fhistory.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20douyin.index.brands.history%20%28Douyin%20trend-index%20brand%20trends%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdouyin%2Findex%2Fbrands%2Fhistory.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20douyin.index.brands.history%20%28Douyin%20trend-index%20brand%20trends%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

Douyin trend-index endpoints: [Douyin trend-index brand trends](https://dataxapi.com/apis/douyin/index/brands/history/), [Douyin trend-index brand comparison](https://dataxapi.com/apis/douyin/index/brands/metrics/), [Douyin trend-index creator top videos](https://dataxapi.com/apis/douyin/index/creators/videos/list/), [Douyin trend-index creator follower profile](https://dataxapi.com/apis/douyin/index/creators/audience/get/), [Douyin trend-index creator core metrics](https://dataxapi.com/apis/douyin/index/creators/metrics/), [Douyin trend-index keyword audience](https://dataxapi.com/apis/douyin/index/keywords/audience/get/), [Douyin trend-index keyword trends](https://dataxapi.com/apis/douyin/index/keywords/history/), [Douyin trend-index related keywords](https://dataxapi.com/apis/douyin/index/keywords/related/), [Douyin trend-index live hot topics](https://dataxapi.com/apis/douyin/index/trends/list/), [Douyin trend-index keyword hot videos](https://dataxapi.com/apis/douyin/index/videos/search/)

Douyin endpoints: [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/), [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/), [Douyin hot search board](https://dataxapi.com/apis/douyin/trends/list/), [Douyin user profile](https://dataxapi.com/apis/douyin/users/get/), [Douyin creator engagement and follower trends](https://dataxapi.com/apis/douyin/users/history/), [Douyin user search](https://dataxapi.com/apis/douyin/users/search/), [Douyin user videos](https://dataxapi.com/apis/douyin/users/videos/list/), [Douyin video comments](https://dataxapi.com/apis/douyin/videos/comments/list/), [Douyin video detail](https://dataxapi.com/apis/douyin/videos/get/), [Douyin video transcript (video to text)](https://dataxapi.com/apis/douyin/videos/transcript/get/), [Douyin video play count](https://dataxapi.com/apis/douyin/videos/metrics/), [Douyin related videos](https://dataxapi.com/apis/douyin/videos/related/), [Douyin video search](https://dataxapi.com/apis/douyin/videos/search/), [Douyin trending videos](https://dataxapi.com/apis/douyin/videos/trending/), [Douyin search suggestions](https://dataxapi.com/apis/douyin/keywords/related/), [Douyin live search](https://dataxapi.com/apis/douyin/lives/search/), [Douyin hashtag search](https://dataxapi.com/apis/douyin/hashtags/search/), [Douyin music search](https://dataxapi.com/apis/douyin/music/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/), [Douyin video downloader, no watermark](https://dataxapi.com/apis/douyin/videos/media/get/), [Douyin music detail](https://dataxapi.com/apis/douyin/music/get/), [Douyin live room status](https://dataxapi.com/apis/douyin/live/rooms/get/), [Douyin videos using a sound](https://dataxapi.com/apis/douyin/tracks/videos/list/), [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get/), [Douyin trending keyword history](https://dataxapi.com/apis/douyin/trends/history/list/), [Douyin hot video comment keywords](https://dataxapi.com/apis/douyin/videos/comment_keywords/list/), [Douyin hot video likes by province](https://dataxapi.com/apis/douyin/videos/like_provinces/list/), [Douyin posts in bulk](https://dataxapi.com/apis/douyin/videos/batch/get/), [Douyin creator profiles in bulk](https://dataxapi.com/apis/douyin/users/batch/get/), [Douyin user videos (backup)](https://dataxapi.com/apis/douyin/backup/users/videos/list/), [Douyin video search (backup)](https://dataxapi.com/apis/douyin/backup/videos/search/)

Douyin Xingtu endpoints: [Douyin Xingtu creator rate card](https://dataxapi.com/apis/douyin/xingtu/creators/rates/get/), [Douyin Xingtu creator search](https://dataxapi.com/apis/douyin/xingtu/creators/search/), [Douyin Xingtu creator profile](https://dataxapi.com/apis/douyin/xingtu/creators/get/), [Douyin Xingtu creator audience](https://dataxapi.com/apis/douyin/xingtu/creators/audience/get/), [Douyin Xingtu creator metrics](https://dataxapi.com/apis/douyin/xingtu/creators/metrics/), [Douyin Xingtu creator video performance](https://dataxapi.com/apis/douyin/xingtu/creators/videos/list/), [Douyin Xingtu creator content keywords](https://dataxapi.com/apis/douyin/xingtu/creators/keywords/get/), [Douyin Xingtu creator index scores](https://dataxapi.com/apis/douyin/xingtu/creators/scores/get/), [Douyin Xingtu creator content mix](https://dataxapi.com/apis/douyin/xingtu/creators/content_mix/get/), [Douyin Xingtu creator conversion](https://dataxapi.com/apis/douyin/xingtu/creators/conversion/get/), [Douyin Xingtu marketing calendar](https://dataxapi.com/apis/douyin/xingtu/campaigns/list/), [Douyin Xingtu video report: plays and completion rate](https://dataxapi.com/apis/douyin/xingtu/videos/get/), [Douyin Xingtu creator audience (backup)](https://dataxapi.com/apis/douyin/xingtu/backup/creators/audience/get/)

How-to guides and answers: [What is the Douyin keyword index (Ocean Engine)?](https://dataxapi.com/answers/what-is-douyin-keyword-index-ocean-engine/), [Brand monitoring on Chinese social media: Weibo, Douyin, Xiaohongshu (2026)](https://dataxapi.com/answers/chinese-social-media-brand-monitoring/), [Chinese social media alternative data for investment research (2026)](https://dataxapi.com/answers/chinese-social-media-alternative-data/)

Related: [All Douyin trend-index endpoints](https://dataxapi.com/apis/douyin/index/), [All Douyin endpoints](https://dataxapi.com/apis/douyin/), [Social media data](https://dataxapi.com/categories/social/), [The brand index history object's fields](https://dataxapi.com/docs/objects/brand_history/)

## Questions

### How much does the Douyin trend-index brand trends API cost?

$0.0020 per call. The most one call can cost is $0.0020.

### When am I not charged?

Errors and timeouts are not charged.

### What happens if the object does not exist?

When no day you asked for has figures yet, the answer is 404 not_found, and charged and amount in the body say what this one cost: the platform publishes a day or two late, so end on an earlier day. A brand name it does not list ends in a failed read instead, so check the name first.

### Where do the figures come from?

From 巨量算数 (Juliang Suanshu, the Douyin index): the brand's search, content and spread indexes day by day. The brand has to be spelled the way the index lists it.

---

Last checked 2027-01-01 06:16 UTC. Catalog revision 7dca118fb25c8e0c. [HTML version](https://dataxapi.com/apis/douyin/index/brands/history/)
