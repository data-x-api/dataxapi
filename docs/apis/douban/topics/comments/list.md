# Douban group topic replies API

Get the replies to a Douban group topic from its link: text, author, likes and date, 10 a call. Up to 10 items a call; $0.0030 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/douban/topics/comments/list`
- ID: `douban.topics.comments.list`
- Also known as: Douban topic comments
- Price: $0.0030 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 10 a page, everything in one answer, no paging
- Returns the standard comment object, the same on every platform
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=douban.topics.comments.list&params=%7B%22url%22%3A%22https%3A%2F%2Fwww.douban.com%2Fgroup%2Ftopic%2F495209798%2F%22%7D)
- In Chinese: [豆瓣小组话题回复 API](https://dataxapi.com/zh/apis/douban/topics/comments/list/)

## What you get

Recorded 2026-12-17 23:37 UTC. Editing inputs does not change this sample. Names are masked. A dash means no value in the sample.

| Comment | Author | Likes | Posted (UTC) |
| --- | --- | --- | --- |
| 感觉📕还没抖平和，一张嘴就是… | 苏… | 643 | 2026-07-27 10:02 |
| 可以关了个性化，我每个平台都关，感觉很… | n… | 431 | 2026-07-27 10:10 |
| 我也卸了 弊大于利了 这个设计太强了 忍不住一直刷 一直沉迷于看… | 开… | 385 | 2026-07-27 10:21 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `url` | text | Yes | Link to the object, instead of its ID. Example: `https://www.douban.com/group/topic/495209798/`. Full link: `https://www.douban.com/group/topic/495209798/`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of comment objects. Stable: fields are only ever added.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID. | `compact` | Yes |
| `url` | link | Link that opens the comment. | `compact` | Not provided here |
| `text` | text | Text. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `published_at` | time | When it was posted. | `compact` | Yes |
| `author` | object | Commenter. | `compact` | Yes |
| `author.id` | text | Commenter's account ID. | `compact` | Not provided here |
| `author.username` | text | Commenter's handle. | `compact` | Not provided here |
| `author.name` | text | Commenter's display name. | `compact` | Yes |
| `author.avatar_url` | link | Commenter's avatar. | `standard` | Not provided here |
| `metrics` | object | Engagement counts. | `compact` | Yes |
| `metrics.likes` | integer | Likes. | `compact` | Yes |
| `metrics.comments` | integer | Replies. | `compact` | Not provided here |
| `post_id` | text | ID of the post it is under. | `compact` | Yes |
| `parent_id` | text | ID of the comment it replies to directly; null for a top-level comment. | `compact` | Not provided here |
| `root_id` | text | ID of the top-level comment of its thread; null for a top-level comment. | `compact` | Not provided here |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 208 B, `standard` 208 B, `full` 208 B (measured on the response recorded 2026-12-17 23:37 UTC).

## Paging

10 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0030, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0030 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-27 06:22 UTC, under price book 184, in effect since 2026-12-27 06:20 UTC; the Playground reads the price in force before a run.

## If the object does not exist

A missing target can also give an empty list.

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
curl -G "https://api.dataxapi.com/v1/douban/topics/comments/list" \
  --data-urlencode "url=https://www.douban.com/group/topic/495209798/" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douban.topics.comments.list(url="https://www.douban.com/group/topic/495209798/")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.douban.topics.comments.list({ url: "https://www.douban.com/group/topic/495209798/" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call douban.topics.comments.list url=https://www.douban.com/group/topic/495209798/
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

Add this to your MCP client, then ask your agent to call `douban.topics.comments.list`.

## Responses

### 200

From a response recorded 2026-12-17 23:37 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 2.6 KB in the standard view (2.6 KB compact, 2.6 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "87e30693-c2c1-4999-987b-850824e2e0eb",
  "data": {
    "items": [
      {
        "id": "1932624189117458",
        "text": "求一个同款链接",
        "published_at": "2026-07-27T10:02:25.000Z",
        "author": { "name": "阿杰爱折腾" },
        "metrics": { "likes": 643 },
        "post_id": "1589993117866759"
      },
      // … 9 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 10
  },
  "warnings": [],
  "meta": {
    "capability": "douban.topics.comments.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:37:52.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "url": "capability",
      "author.id": "capability",
      "author.username": "capability",
      "author.avatar_url": "capability",
      "metrics.comments": "capability",
      "parent_id": "capability",
      "root_id": "capability"
    },
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

### Empty

From a response recorded 2026-12-17 23:45 UTC. The request ID and balance are made up.

Size as sent: 597 B in the standard view (597 B compact, 597 B full).

```jsonc
{
  "code": "ok",
  "request_id": "e0137e58-37e7-4abf-9809-150f4c799068",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "douban.topics.comments.list",
    "result_status": "empty",
    "fetched_at": "2026-12-17T23:45:00.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "url": "capability",
      "author.id": "capability",
      "author.username": "capability",
      "author.avatar_url": "capability",
      "metrics.comments": "capability",
      "parent_id": "capability",
      "root_id": "capability"
    },
    "billing": { "amount": "0", "currency": "USD", "balance_after": "10" }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "288ddcef-434b-49f3-870f-acd8f51d539c",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["url is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "cdb2a54b-c454-474a-b7fc-14e1bbd0f2cc",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.003",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.003). Top up at top_up_url: $10 at least, about 3,333 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.003）。到 top_up_url 充值：最低 $10，按这次的价格约够 3,333 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "e63b1f7c-7604-4450-b606-9d4684b2c9bf",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/douban/topics/comments/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `douban.topics.comments.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/douban/topics/comments/list.md and help me use the DataXAPI endpoint douban.topics.comments.list (Douban group topic replies).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdouban%2Ftopics%2Fcomments%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20douban.topics.comments.list%20%28Douban%20group%20topic%20replies%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdouban%2Ftopics%2Fcomments%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20douban.topics.comments.list%20%28Douban%20group%20topic%20replies%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Social media data on other platforms: [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/), [Bilibili comment replies](https://dataxapi.com/apis/bilibili/comments/replies/list/), [Bilibili video comments](https://dataxapi.com/apis/bilibili/videos/comments/list/), [Douyin video comments](https://dataxapi.com/apis/douyin/videos/comments/list/), [Kuaishou comment replies](https://dataxapi.com/apis/kuaishou/comments/replies/list/), [Kuaishou video comments](https://dataxapi.com/apis/kuaishou/videos/comments/list/), [Facebook post comments](https://dataxapi.com/apis/facebook/posts/comments/list/), [Instagram comment replies](https://dataxapi.com/apis/instagram/comments/replies/list/), [Instagram post comments](https://dataxapi.com/apis/instagram/posts/comments/list/), [TikTok comment replies](https://dataxapi.com/apis/tiktok/comments/replies/list/), [TikTok video comments](https://dataxapi.com/apis/tiktok/videos/comments/list/), [Weibo comment replies](https://dataxapi.com/apis/weibo/comments/replies/list/), [Weibo post comments](https://dataxapi.com/apis/weibo/posts/comments/list/), [Xiaohongshu comment replies](https://dataxapi.com/apis/xiaohongshu/comments/replies/list/), [Xiaohongshu note comments](https://dataxapi.com/apis/xiaohongshu/notes/comments/list/), [YouTube comment replies](https://dataxapi.com/apis/youtube/comments/replies/list/), [YouTube video comments](https://dataxapi.com/apis/youtube/videos/comments/list/), [WeChat Channels video comments](https://dataxapi.com/apis/wechat_channels/videos/comments/list/), [WeChat Official Account article comments](https://dataxapi.com/apis/wechat_mp/articles/comments/list/), [WeChat Official Account comment replies](https://dataxapi.com/apis/wechat_mp/comments/replies/list/), [WeChat Channels comment replies](https://dataxapi.com/apis/wechat_channels/comments/replies/list/), [Reddit post comments](https://dataxapi.com/apis/reddit/posts/comments/list/), [Zhihu answer comments](https://dataxapi.com/apis/zhihu/answers/comments/list/), [Zhihu comment replies](https://dataxapi.com/apis/zhihu/comments/replies/list/), [Reddit user comments](https://dataxapi.com/apis/reddit/users/comments/list/), [Toutiao comments](https://dataxapi.com/apis/toutiao/posts/comments/list/), [Toutiao comment replies](https://dataxapi.com/apis/toutiao/comments/replies/list/), [LinkedIn post comments](https://dataxapi.com/apis/linkedin/posts/comments/list/), [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/)

Douban endpoints: [Douban book and music reviews](https://dataxapi.com/apis/douban/subjects/comments/list/), [Douban group topic replies](https://dataxapi.com/apis/douban/topics/comments/list/)

Related: [Social media data](https://dataxapi.com/categories/social/), [The comment object's fields](https://dataxapi.com/docs/objects/comment/)

## Questions

### How much does the Douban group topic replies API cost?

$0.0030 per call. The most one call can cost is $0.0030.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

10 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

### What happens if the object does not exist?

A missing target can also give an empty list.

---

Last checked 2026-12-27 06:22 UTC. Catalog revision 974cce55a7e1570e. [HTML version](https://dataxapi.com/apis/douban/topics/comments/list/)
