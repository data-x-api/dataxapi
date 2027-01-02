# Weibo daily hot search history API

Read daily peak heat, best rank and time on the chart for up to ten 50-row pages, from $0.0040 per call with no charge for failures.

- Endpoint: `GET https://api.dataxapi.com/v1/weibo/trends/daily/list`
- ID: `weibo.trends.daily.list`
- Also known as: Weibo daily hot search history API
- Price: $0.0040 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 50 a page, a page, with a cursor for the next
- Returns daily trend, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=weibo.trends.daily.list&params=%7B%22date%22%3A%222026-12-29%22%7D)
- In Chinese: [微博每日热搜明细 API](https://dataxapi.com/zh/apis/weibo/trends/daily/list/)

## What you get

The first 8 rows of a response recorded 2026-12-29 18:50 UTC.

| Field | Value |
| --- | --- |
| rank | 1 |
| label | 爆 |
| hot_value | 15,269,785 |
| hot_at | 2026-12-29 08:55 UTC |
| best_rank | 11 |
| first_seen_at | 2026-12-29 07:05 UTC |
| last_seen_at | 2026-12-29 09:50 UTC |
| duration_minutes | 168 |

## Audit time and row coverage separately

December 29 had 509 terms and zero missing minutes. The first term spent 168 minutes on the chart. Ten pages of 50 still leave nine terms outside the accessible set.

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `date` | text | Yes | The day, such as 2026-12-24. Example: `2026-12-29`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 50) pages, at most 2, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of daily trend objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `title` | text | Search term. | `compact` | Yes |
| `rank` | integer | Position on this chart. | `compact` | Yes |
| `url` | link | Search URL. | `compact` | Yes |
| `label` | text | Chart label. | `compact` | Yes |
| `hot_value` | integer | Peak popularity. | `compact` | Yes |
| `date` | text | Chart date. | `compact` | Yes |
| `hot_at` | time | Peak time. | `compact` | Yes |
| `best_rank` | integer | Best rank. | `compact` | Yes |
| `first_seen_at` | time | First seen. | `compact` | Yes |
| `last_seen_at` | time | Last seen. | `compact` | Yes |
| `duration_minutes` | integer | Minutes on the chart. | `compact` | Yes |
| `total_count` | integer | Terms across all pages. | `compact` | Yes |
| `missing_minutes` | integer | Minutes without observations. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 434 B, `standard` 434 B, `full` 434 B (measured on the response recorded 2026-12-29 18:50 UTC).

## Paging

50 items a page. The page size is the platform's; with `limit` one request gets several pages, at most 2, each charged as one call ($0.004), so at most $0.008.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 30 minutes. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0040, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0040 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 2 pages: $0.0080 at most; with `X-Max-Price`, only the pages it covers |

Prices as read 2027-01-02 06:34 UTC, under price book 202, in effect since 2027-01-01 17:10 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/weibo/trends/daily/list" \
  --data-urlencode "date=2026-12-29" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.weibo.trends.daily.list(date="2026-12-29")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.weibo.trends.daily.list({ date: "2026-12-29" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call weibo.trends.daily.list date=2026-12-29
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

Add this to your MCP client, then ask your agent to call `weibo.trends.daily.list`.

## Responses

### 200

From a response recorded 2026-12-29 18:50 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 21.6 KB in the standard view (21.6 KB compact, 21.6 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "12c79b0d-8375-4ea2-8690-89f21901a4a5",
  "data": {
    "items": [
      {
        "title": "关于周末露营，我踩过的五个坑",
        "rank": 1,
        "url": "https://weibo.com/6280092678/49ItlLUcG",
        "label": "爆",
        "hot_value": 15269785,
        "date": "2026-12-29",
        "hot_at": "2026-12-29T08:55:00.000Z",
        "best_rank": 11,
        "first_seen_at": "2026-12-29T07:05:00.000Z",
        "last_seen_at": "2026-12-29T09:50:58.000Z",
        "duration_minutes": 168,
        "total_count": 509,
        "missing_minutes": 0
      },
      // … 49 more
    ]
  },
  "page": {
    "next_cursor": "c1._0k6r6Oi7Q2JE3PFQQQEjwUYuwLQypSBpcQxbtOI",
    "cursor_expires_at": "2026-12-29T19:20:07.000Z",
    "has_more": true,
    "returned": 50
  },
  "warnings": [],
  "meta": {
    "capability": "weibo.trends.daily.list",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:50:07.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.004",
      "currency": "USD",
      "balance_after": "9.996"
    }
  }
}
```

### 200 · Another example

From a recording of 2026-12-29 18:50 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 406 B in the standard view (406 B compact, 406 B full).

```jsonc
{
  "code": "ok",
  "request_id": "a179798d-f9b9-485e-83c2-2d78513a8ea3",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "weibo.trends.daily.list",
    "result_status": "empty",
    "fetched_at": "2026-12-29T18:50:07.000Z",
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
  "request_id": "3059400f-c21e-4016-9094-2b905a7ba91f",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["date is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "d76cf1cd-6d22-4f27-9254-a0778c6cab0d",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.004",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.004). Top up at top_up_url: $10 at least, about 2,500 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.004）。到 top_up_url 充值：最低 $10，按这次的价格约够 2,500 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "409f103f-110f-40b6-a96c-96085fa1c413",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/weibo/trends/daily/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `weibo.trends.daily.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/weibo/trends/daily/list.md and help me use the DataXAPI endpoint weibo.trends.daily.list (Weibo daily hot search history).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fweibo%2Ftrends%2Fdaily%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20weibo.trends.daily.list%20%28Weibo%20daily%20hot%20search%20history%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fweibo%2Ftrends%2Fdaily%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20weibo.trends.daily.list%20%28Weibo%20daily%20hot%20search%20history%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Social media data on other platforms: [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/), [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/), [Bilibili comment replies](https://dataxapi.com/apis/bilibili/comments/replies/list/), [Bilibili hot searches](https://dataxapi.com/apis/bilibili/trends/list/), [Bilibili user profile](https://dataxapi.com/apis/bilibili/users/get/), [Bilibili user videos](https://dataxapi.com/apis/bilibili/users/videos/list/), [Bilibili video comments](https://dataxapi.com/apis/bilibili/videos/comments/list/), [Bilibili video detail](https://dataxapi.com/apis/bilibili/videos/get/), [Bilibili video transcript (video to text)](https://dataxapi.com/apis/bilibili/videos/transcript/get/), [Bilibili video search](https://dataxapi.com/apis/bilibili/videos/search/), [Bilibili popular videos](https://dataxapi.com/apis/bilibili/videos/trending/), [Douyin trend-index brand trends](https://dataxapi.com/apis/douyin/index/brands/history/)

Weibo endpoints: [Weibo comment replies](https://dataxapi.com/apis/weibo/comments/replies/list/), [Weibo post comments](https://dataxapi.com/apis/weibo/posts/comments/list/), [Weibo post detail](https://dataxapi.com/apis/weibo/posts/get/), [Weibo video transcript (video to text)](https://dataxapi.com/apis/weibo/posts/transcript/get/), [Weibo post likers](https://dataxapi.com/apis/weibo/posts/likers/list/), [Weibo realtime search](https://dataxapi.com/apis/weibo/posts/search/), [Weibo hot search board](https://dataxapi.com/apis/weibo/trends/list/), [Weibo user followers](https://dataxapi.com/apis/weibo/users/followers/list/), [Weibo user profile](https://dataxapi.com/apis/weibo/users/get/), [Weibo user posts](https://dataxapi.com/apis/weibo/users/posts/list/), [Weibo user search](https://dataxapi.com/apis/weibo/users/search/), [Weibo topic search](https://dataxapi.com/apis/weibo/topics/search/), [Weibo post reposts](https://dataxapi.com/apis/weibo/posts/reposts/list/), [Weibo search by date](https://dataxapi.com/apis/weibo/posts/timerange/search/), [Weibo video and image downloader](https://dataxapi.com/apis/weibo/posts/media/get/), [Weibo AI Search answers and videos](https://dataxapi.com/apis/weibo/ai_search/get/), [Weibo historical hot search snapshot](https://dataxapi.com/apis/weibo/trends/snapshot/list/), [Weibo daily hot search history](https://dataxapi.com/apis/weibo/trends/daily/list/), [Weibo hot search board (backup)](https://dataxapi.com/apis/weibo/backup/trends/list/)

Related: [All Weibo endpoints](https://dataxapi.com/apis/weibo/), [Social media data](https://dataxapi.com/categories/social/), [The daily trend object's fields](https://dataxapi.com/docs/objects/daily_trend/)

## Questions

### How much does the Weibo daily hot search history API cost?

$0.0040 per call. The most one call (one page) can cost is $0.0040. With limit, one request is at most 2 pages, $0.0080.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

50 items a page. The page size is the platform's; with limit one request gets several pages, at most 2, each charged as one call ($0.004), so at most $0.008. For the next page pass page.next_cursor as cursor; a cursor is valid for 30 minutes. page.has_more is false on the last page.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/weibo/trends/daily/list/)
