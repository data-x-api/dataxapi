# Weibo topic search API

Search Weibo topics by terms, a page at a time: the topic's name, its page, what it is about, reads, discussions and cover. Up to 20 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/weibo/topics/search`
- ID: `weibo.topics.search`
- Also known as: weibo hashtag search, weibo topic reads, weibo topics
- Price: $0.0020 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 20 a page, a page, with a cursor for the next
- Returns topic, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=weibo.topics.search&params=%7B%22query%22%3A%22%E9%9C%B2%E8%90%A5%22%7D)
- In Chinese: [微博话题搜索 API](https://dataxapi.com/zh/apis/weibo/topics/search/)

## What you get

Figures, prices and dates recorded 2026-11-28 07:55 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Name of the topic | 露营怎么玩 |
| Views of the topic | 1,340,000,000 |

## Tested: which topics about camping people really discuss

On November 28, 2026 a search for “露营” (camping) returned 16 topics. A topic with many reads is not always one with much discussion, so divide one by the other:

| Topic | Reads | Discussions | Discussions per 10,000 reads |
| --- | --- | --- | --- |
| 一起露营吧 (let's go camping) | 4.35 billion | 17,525,000 | About 40 |
| 露营 (camping) | 1.34 billion | 1,492,000 | About 11 |
| 户外露营 (outdoor camping) | 93.63 million | 219,000 | About 23 |
| 露营好去处 (good places to camp) | 90.63 million | 101,000 | About 11 |
| 露营装备 (camping gear) | 77.46 million | 74,000 | About 10 |
| 周末露营 (weekend camping) | 17.21 million | 4,591 | About 3 |

Before you advertise in a topic or join it, this ratio is more use than the reads: “户外露营” and “露营好去处” have about the same reads, and one has more than twice the discussion of the other.

The same answer held small topics too, with a little over 100,000 reads. Reads are `metrics.views`; discussions are `ext.discussions`, with `view=full`. Store both once a week to see which topics are growing.

Once you have a topic, search its posts by name with `weibo.posts.search`. Ten terms for a category, each searched once a week, come to $0.0800 a month.

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | Search terms. Example: `露营`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 20) pages, at most 5, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of topic objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID; pass it unchanged to the endpoints that get the topic and list the posts under it. On this platform: The topic's name itself, without the #s; the topic's page is at url. | `compact` | Yes |
| `name` | text | Name of the topic. | `compact` | Yes |
| `url` | link | Link that opens the topic. | `compact` | Yes |
| `description` | text | What the topic says it is about; null when it says nothing. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `metrics` | object | Topic counts. | `compact` | Yes |
| `metrics.views` | integer | Views of the topic. On this platform: The topic's reads; from 10,000 on, the page's figure in 万 or 亿, rounded: an approximation. | `compact` | Yes |
| `metrics.posts` | integer | Posts under the topic. | `compact` | Not provided here |
| `ext.discussions` | integer | The topic's discussion count, as its page shows it; from 10,000 on, the figure in 万 or 亿, rounded: an approximation. | `full` | Yes |
| `ext.cover_url` | link | The topic's cover image. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 339 B, `standard` 339 B, `full` 449 B (measured on the response recorded 2026-11-28 07:55 UTC).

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

Prices as read 2026-12-31 06:19 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/weibo/topics/search" \
  --data-urlencode "query=露营" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.weibo.topics.search(query="露营")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.weibo.topics.search({ query: "露营" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call weibo.topics.search 'query=露营'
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

Add this to your MCP client, then ask your agent to call `weibo.topics.search`.

## Responses

### 200

From a response recorded 2026-11-28 07:55 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 6.1 KB in the standard view (6.1 KB compact, 7.9 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "cf70f448-b7d7-456c-b6ea-02ee5527095f",
  "data": {
    "items": [
      {
        "id": "5243765937548570",
        "name": "露营怎么玩",
        "url": "https://weibo.com/6745863729/HyoDImWEG",
        "description": null,
        "metrics": { "views": 1340000000 },
        "approximate": [
          { "field": "metrics.views", "kind": "approximate" },
          { "field": "ext.discussions", "kind": "approximate" }
        ]
      },
      // … 16 more
    ]
  },
  "page": {
    "next_cursor": "c1.TSmEI_r1KVdKjJiy3fA72sErZfyR8sEd2VxHIlbO",
    "cursor_expires_at": "2026-11-28T08:55:00.000Z",
    "has_more": true,
    "returned": 17
  },
  "warnings": [],
  "meta": {
    "capability": "weibo.topics.search",
    "result_status": "complete",
    "fetched_at": "2026-11-28T07:55:00.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "metrics.posts": "capability" },
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

### Empty

From a response recorded 2026-11-28 07:55 UTC. The request ID and balance are made up.

Size as sent: 430 B in the standard view (430 B compact, 430 B full).

```jsonc
{
  "code": "ok",
  "request_id": "5582ee80-98a5-4f55-a2d1-93be753f1bc5",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "weibo.topics.search",
    "result_status": "empty",
    "fetched_at": "2026-11-28T07:55:07.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "metrics.posts": "capability" },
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
  "request_id": "04cbd907-0ff6-4686-986f-1696bca5c005",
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
  "request_id": "f15cc138-4e45-4c84-8c5c-8593214efceb",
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
  "request_id": "d3db2863-9f54-47b1-a5e1-71ed41115431",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/weibo/topics/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `weibo.topics.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/weibo/topics/search.md and help me use the DataXAPI endpoint weibo.topics.search (Weibo topic search).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fweibo%2Ftopics%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20weibo.topics.search%20%28Weibo%20topic%20search%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fweibo%2Ftopics%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20weibo.topics.search%20%28Weibo%20topic%20search%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Social media data on other platforms: [Xiaohongshu topic detail](https://dataxapi.com/apis/xiaohongshu/topics/get/), [Zhihu topic search](https://dataxapi.com/apis/zhihu/topics/search/), [Douyin hashtag search](https://dataxapi.com/apis/douyin/hashtags/search/), [Instagram location](https://dataxapi.com/apis/instagram/locations/get/), [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/), [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/), [Bilibili comment replies](https://dataxapi.com/apis/bilibili/comments/replies/list/), [Bilibili hot searches](https://dataxapi.com/apis/bilibili/trends/list/), [Bilibili user profile](https://dataxapi.com/apis/bilibili/users/get/), [Bilibili user videos](https://dataxapi.com/apis/bilibili/users/videos/list/), [Bilibili video comments](https://dataxapi.com/apis/bilibili/videos/comments/list/), [Bilibili video detail](https://dataxapi.com/apis/bilibili/videos/get/)

Weibo endpoints: [Weibo comment replies](https://dataxapi.com/apis/weibo/comments/replies/list/), [Weibo post comments](https://dataxapi.com/apis/weibo/posts/comments/list/), [Weibo post detail](https://dataxapi.com/apis/weibo/posts/get/), [Weibo video transcript (video to text)](https://dataxapi.com/apis/weibo/posts/transcript/get/), [Weibo post likers](https://dataxapi.com/apis/weibo/posts/likers/list/), [Weibo realtime search](https://dataxapi.com/apis/weibo/posts/search/), [Weibo hot search board](https://dataxapi.com/apis/weibo/trends/list/), [Weibo user followers](https://dataxapi.com/apis/weibo/users/followers/list/), [Weibo user profile](https://dataxapi.com/apis/weibo/users/get/), [Weibo user posts](https://dataxapi.com/apis/weibo/users/posts/list/), [Weibo user search](https://dataxapi.com/apis/weibo/users/search/), [Weibo topic search](https://dataxapi.com/apis/weibo/topics/search/), [Weibo post reposts](https://dataxapi.com/apis/weibo/posts/reposts/list/), [Weibo search by date](https://dataxapi.com/apis/weibo/posts/timerange/search/), [Weibo video and image downloader](https://dataxapi.com/apis/weibo/posts/media/get/), [Weibo AI Search answers and videos](https://dataxapi.com/apis/weibo/ai_search/get/), [Weibo historical hot search snapshot](https://dataxapi.com/apis/weibo/trends/snapshot/list/), [Weibo daily hot search history](https://dataxapi.com/apis/weibo/trends/daily/list/), [Weibo hot search board (backup)](https://dataxapi.com/apis/weibo/backup/trends/list/)

Related: [All Weibo endpoints](https://dataxapi.com/apis/weibo/), [Social media data](https://dataxapi.com/categories/social/), [The topic object's fields](https://dataxapi.com/docs/objects/topic/)

## Questions

### How much does the Weibo topic search API cost?

$0.0020 per call. The most one call (one page) can cost is $0.0020. With limit, one request is at most 5 pages, $0.0100.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

20 items a page. The page size is the platform's; with limit one request gets several pages, at most 5, each charged as one call ($0.002), so at most $0.01. For the next page pass page.next_cursor as cursor; a cursor is valid for 1 hour. page.has_more is false on the last page.

---

Last checked 2026-12-31 06:19 UTC. Catalog revision d47997e3f68b38b0. [HTML version](https://dataxapi.com/apis/weibo/topics/search/)
