# Bilibili video danmaku API

Get the danmaku (bullet comments) of a Bilibili video, one part by its cid, all at once in the order they appear: text, the second it appears at, when it was sent, how it is shown, colour. The video detail endpoint gives the cid. About 1000 items a call, 10000 at most; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/bilibili/videos/danmaku/list`
- ID: `bilibili.videos.danmaku.list`
- Also known as: bilibili danmaku, bilibili bullet comments, bilibili danmu, bilibili barrage
- Price: $0.0020 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: up to 10000 a page, everything in one answer, no paging
- Returns danmaku, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=bilibili.videos.danmaku.list&params=%7B%22cid%22%3A%2241919578150%22%7D)
- In Chinese: [B站视频弹幕 API](https://dataxapi.com/zh/apis/bilibili/videos/danmaku/list/)

## What you get

The first 4 rows of a response recorded 2026-11-29 03:15 UTC.

| Field | Value |
| --- | --- |
| start | 11.07 |
| published_at | 2025-09-05 08:51 UTC |
| mode | scroll |
| color | #FFFFFF |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `cid` | text | Yes | Number of a part of the video (cid), a string of digits; not the BV number and not the av number. Get the video from bilibili.videos.get with view=full: its ext.cid is the first part's. Example: `41919578150`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of danmaku objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID of the danmaku. | `compact` | Yes |
| `text` | text | Text of the danmaku. | `compact` | Yes |
| `start` | number | When it appears in the video, in seconds from its start. | `compact` | Yes |
| `published_at` | time | When it was sent. | `compact` | Yes |
| `mode` | text | How it is shown: scroll across, fixed at the bottom, fixed at the top, or advanced (placed and animated by its sender). Values: `scroll`, `bottom`, `top`, `advanced`. | `standard` | Yes |
| `color` | text | Colour of the text: # and six hexadecimal digits, two each for red, green and blue. | `standard` | Yes |
| `cid` | text | Number of the part of the video it is on (cid). | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 109 B, `standard` 143 B, `full` 163 B (measured on the response recorded 2026-11-29 03:15 UTC).

## Paging

About 1000 items a page, 10000 at most. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

These are the danmaku the platform has on show: all of them on a video with few, and on one with many as many as the platform keeps for its length, more on a longer one.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0020, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0020 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-23 01:25 UTC, under price book 120, in effect since 2026-12-22 23:23 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/bilibili/videos/danmaku/list" \
  --data-urlencode "cid=41919578150" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.bilibili.videos.danmaku.list(cid="41919578150")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.bilibili.videos.danmaku.list({ cid: "41919578150" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call bilibili.videos.danmaku.list cid=41919578150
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

Add this to your MCP client, then ask your agent to call `bilibili.videos.danmaku.list`.

## Responses

### 200

From a response recorded 2026-11-29 03:15 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 3.2 KB in the standard view (2.5 KB compact, 3.6 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "d36f4a99-94eb-4cad-94ad-6a3e18d028ef",
  "data": {
    "items": [
      {
        "id": "228455086017",
        "text": "把周末露营从头到尾讲清楚，看完少走弯路",
        "start": 11.073,
        "published_at": "2025-09-05T08:51:45.000Z",
        "mode": "scroll",
        "color": "#FFFFFF"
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
    "capability": "bilibili.videos.danmaku.list",
    "result_status": "complete",
    "fetched_at": "2026-11-29T03:15:13.000Z",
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

From a recording of 2026-11-29 03:15 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 411 B in the standard view (411 B compact, 411 B full).

```jsonc
{
  "code": "ok",
  "request_id": "445baeae-8ec0-4001-b2b3-5214321c865f",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "bilibili.videos.danmaku.list",
    "result_status": "empty",
    "fetched_at": "2026-11-29T03:15:13.000Z",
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
  "request_id": "db52e220-813a-4218-83e9-79bb7cff63d9",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["cid is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "5e38f4f3-9615-433d-b79e-db73790e359a",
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
  "request_id": "6a9d1fa8-73e4-480e-a752-4b2f5ffea433",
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
  "request_id": "5b5edbdc-691c-4407-9956-8835ab44878e",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/bilibili/videos/danmaku/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `bilibili.videos.danmaku.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/bilibili/videos/danmaku/list.md and help me use the DataXAPI endpoint bilibili.videos.danmaku.list (Bilibili video danmaku).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fbilibili%2Fvideos%2Fdanmaku%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20bilibili.videos.danmaku.list%20%28Bilibili%20video%20danmaku%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fbilibili%2Fvideos%2Fdanmaku%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20bilibili.videos.danmaku.list%20%28Bilibili%20video%20danmaku%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Search and SEO, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Social media data on other platforms: [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/), [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/), [Douyin trend-index brand trends](https://dataxapi.com/apis/douyin/index/brands/history/), [Douyin trend-index brand comparison](https://dataxapi.com/apis/douyin/index/brands/metrics/), [Douyin trend-index creator top videos](https://dataxapi.com/apis/douyin/index/creators/videos/list/), [Douyin trend-index keyword audience](https://dataxapi.com/apis/douyin/index/keywords/audience/get/), [Douyin trend-index keyword trends](https://dataxapi.com/apis/douyin/index/keywords/history/), [Douyin trend-index related keywords](https://dataxapi.com/apis/douyin/index/keywords/related/), [Douyin trend-index live hot topics](https://dataxapi.com/apis/douyin/index/trends/list/), [Douyin trend-index keyword hot videos](https://dataxapi.com/apis/douyin/index/videos/search/), [Douyin hot search board](https://dataxapi.com/apis/douyin/trends/list/), [Douyin user profile](https://dataxapi.com/apis/douyin/users/get/), [Douyin creator engagement and follower trends](https://dataxapi.com/apis/douyin/users/history/), [Douyin user search](https://dataxapi.com/apis/douyin/users/search/), [Douyin user videos](https://dataxapi.com/apis/douyin/users/videos/list/), [Douyin video comments](https://dataxapi.com/apis/douyin/videos/comments/list/), [Douyin video detail](https://dataxapi.com/apis/douyin/videos/get/)

Bilibili endpoints: [Bilibili comment replies](https://dataxapi.com/apis/bilibili/comments/replies/list/), [Bilibili hot searches](https://dataxapi.com/apis/bilibili/trends/list/), [Bilibili user profile](https://dataxapi.com/apis/bilibili/users/get/), [Bilibili user videos](https://dataxapi.com/apis/bilibili/users/videos/list/), [Bilibili video comments](https://dataxapi.com/apis/bilibili/videos/comments/list/), [Bilibili video detail](https://dataxapi.com/apis/bilibili/videos/get/), [Bilibili video transcript (video to text)](https://dataxapi.com/apis/bilibili/videos/transcript/get/), [Bilibili video search](https://dataxapi.com/apis/bilibili/videos/search/), [Bilibili popular videos](https://dataxapi.com/apis/bilibili/videos/trending/), [Bilibili user search](https://dataxapi.com/apis/bilibili/users/search/), [Bilibili video danmaku](https://dataxapi.com/apis/bilibili/videos/danmaku/list/), [Bilibili video downloader](https://dataxapi.com/apis/bilibili/videos/media/get/), [Bilibili user posts](https://dataxapi.com/apis/bilibili/users/posts/list/), [Bilibili user videos (backup)](https://dataxapi.com/apis/bilibili/backup/users/videos/list/)

Related: [All Bilibili endpoints](https://dataxapi.com/apis/bilibili/), [Social media data](https://dataxapi.com/categories/social/), [The danmaku object's fields](https://dataxapi.com/docs/objects/danmaku/)

## Questions

### How much does the Bilibili video danmaku API cost?

$0.0020 per call. The most one call can cost is $0.0020.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### How many items does one call return, and how do I get the next page?

About 1000 items a page, 10000 at most. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2026-12-23 01:25 UTC. Catalog revision 973ccc0e2a65106f. [HTML version](https://dataxapi.com/apis/bilibili/videos/danmaku/list/)
