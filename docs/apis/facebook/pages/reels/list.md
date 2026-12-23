# Facebook page reels API

Get a page of the reels a Facebook page published, by handle or link: caption, time, play count, length, still and video address. Ten a page, with older pages behind a cursor. Up to 10 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/facebook/pages/reels/list`
- ID: `facebook.pages.reels.list`
- Also known as: facebook reels of a page, fb page reels, facebook page short videos
- Price: $0.0020 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 10 a page, a page, with a cursor for the next
- Returns the standard post object, the same on every platform
- `username` is in the link: `facebook.com/<username>`. Or pass the whole link as `url`.
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=facebook.pages.reels.list&params=%7B%22username%22%3A%22NASA%22%7D)
- In Chinese: [Facebook 主页 Reels API](https://dataxapi.com/zh/apis/facebook/pages/reels/list/)

## What you get

Recorded 2026-12-02 04:11 UTC. Editing inputs does not change this sample. Names are masked. A dash means no value in the sample.

| Title or text | Author | Views | Posted (UTC) |
| --- | --- | --- | --- |
| Presented by the ROLEX and Natio… | N… | 27,000 | 2026-12-01 20:05 |
| Is 1,600 pounds (725 kg) of equi… | N… | 133,000 | 2026-11-30 23:00 |
| Scroll into something a little m… | N… | 1,100,000 | 2026-11-30 20:00 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `username` | text | give exactly one of `username`, `url` | Page handle: the segment after facebook.com/ in the page's link. Example: `NASA`. |
| `url` | text | give exactly one of `username`, `url` | Link to the page, written facebook.com/handle. Example: `https://www.facebook.com/NASA`. Full link: `https://www.facebook.com/NASA`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 10) pages, at most 10, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of post objects. Stable: fields are only ever added.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID; pass it unchanged to the get endpoint. | `compact` | Yes |
| `url` | link | Link that opens the post. | `compact` | Yes |
| `type` | text | Content format. Values: `video`, `image`, `text`, `article`. | `compact` | Yes |
| `title` | text | Title. | `compact` | The platform has none |
| `text` | text | Body text. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `lang` | text | Language of the text. | `standard` | Not provided here |
| `published_at` | time | When it was published. | `compact` | Yes |
| `author` | object | Author. | `compact` | Yes |
| `author.id` | text | Author's account ID. | `compact` | Yes |
| `author.username` | text | Author's handle. | `compact` | Not provided here |
| `author.name` | text | Author's display name. | `compact` | Yes |
| `author.avatar_url` | link | Author's avatar. | `standard` | Yes |
| `author.verified` | yes/no | Whether the author is verified. | `standard` | Yes |
| `author.followers` | integer | Author's follower count. | `standard` | Not provided here |
| `metrics` | object | Engagement counts. | `compact` | Yes |
| `metrics.likes` | integer | Likes. | `compact` | Not provided here |
| `metrics.comments` | integer | Comments. | `compact` | Not provided here |
| `metrics.shares` | integer | Shares. | `compact` | Not provided here |
| `metrics.favorites` | integer | Saves. | `compact` | The platform has none |
| `metrics.views` | integer | Views. | `compact` | Yes |
| `metrics.reposts` | integer | Reposts. | `compact` | The platform has none |
| `images` | list of link | Image addresses. | `standard` | Yes |
| `hashtags` | list of text | Hashtags, without the #. | `standard` | Not provided here |
| `mentions` | list of object | Accounts mentioned in the text. | `standard` | Not provided here |
| `mentions[].id` | text | Account ID. | `standard` | Not provided here |
| `mentions[].username` | text | Handle. | `standard` | Not provided here |
| `mentions[].name` | text | Display name. | `standard` | Not provided here |
| `is_pinned` | yes/no | Whether the author pinned it. | `standard` | Not provided here |
| `post_id` | text | ID of the thread's root post when this is a reply; otherwise null. | `compact` | The platform has none |
| `parent_id` | text | ID of the item it replies to directly; otherwise null. | `compact` | The platform has none |
| `root_id` | text | ID of the first-level reply its thread hangs under. | `compact` | The platform has none |
| `ext.duration` | number | Length of the video, in seconds. | `full` | Yes |
| `ext.video_url` | link | Address of the video file: a signed address of the platform's that expires, so use it soon. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 576 B, `standard` 1.5 KB, `full` 2.8 KB (measured on the response recorded 2026-12-02 04:11 UTC).

## Paging

10 items a page. The page size is the platform's; with `limit` one request gets several pages, at most 10, each charged as one call ($0.002), so at most $0.02.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 1 hour. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0020, once per call |
| Each further page | charged as a call of its own |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0020 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 10 pages: $0.0200 at most; with `X-Max-Price`, only the pages it covers |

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
| 400 | `cursor_invalid` | The cursor does not exist | No | No |
| 400 | `cursor_mismatch` | The cursor was issued for another endpoint or other parameters | No | After a fix |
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
curl -G "https://api.dataxapi.com/v1/facebook/pages/reels/list" \
  --data-urlencode "username=NASA" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.facebook.pages.reels.list(username="NASA")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.facebook.pages.reels.list({ username: "NASA" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call facebook.pages.reels.list username=NASA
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

Add this to your MCP client, then ask your agent to call `facebook.pages.reels.list`.

## Responses

### 200

From a response recorded 2026-12-02 04:11 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 16.1 KB in the standard view (6.5 KB compact, 28.6 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "4fc7740a-5bee-4ea8-8d55-a4de7a975bf8",
  "data": {
    "items": [
      {
        "id": "1823165841092387",
        "url": "https://www.facebook.com/reel/1823165841092387/",
        "type": "video",
        "text": "A look back at this year's highlights, in one short video.",
        "published_at": "2026-12-01T20:05:43.000Z",
        "author": {
          "id": "100014477515498",
          "name": "Northside Coffee Roasters",
          "avatar_url": "https://scontent.xx.fbcdn.net/v/t39.30808-1/448361981_109393570195110_n.jpg",
          "verified": true
        },
        "metrics": { "views": 27000 },
        "images": [
          "https://scontent.xx.fbcdn.net/v/t39.35426-6/492864498_147054823487843_n.jpg"
        ]
      },
      // … 9 more
    ]
  },
  "page": {
    "next_cursor": "c1.KhEUFJrpeoTcj5zpt7MkteeJ2luO6Q_T8ZF8q2bx",
    "cursor_expires_at": "2026-12-02T05:11:53.000Z",
    "has_more": true,
    "returned": 10
  },
  "warnings": [],
  "meta": {
    "capability": "facebook.pages.reels.list",
    "result_status": "complete",
    "fetched_at": "2026-12-02T04:11:53.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "title": "platform",
      "lang": "capability",
      "author.username": "capability",
      "author.followers": "capability",
      "metrics.likes": "capability",
      "metrics.comments": "capability",
      "metrics.shares": "capability",
      "metrics.favorites": "platform",
      "metrics.reposts": "platform",
      "hashtags": "capability",
      "mentions": "capability",
      "is_pinned": "capability",
      "post_id": "platform",
      "parent_id": "platform",
      "root_id": "platform"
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

From a recording of 2026-12-02 04:11 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 798 B in the standard view (798 B compact, 798 B full).

```jsonc
{
  "code": "ok",
  "request_id": "1a7e9645-41d6-4c65-89d9-fe4bec55ad12",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "facebook.pages.reels.list",
    "result_status": "empty",
    "fetched_at": "2026-12-02T04:11:53.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "title": "platform",
      "lang": "capability",
      "author.username": "capability",
      "author.followers": "capability",
      "metrics.likes": "capability",
      "metrics.comments": "capability",
      "metrics.shares": "capability",
      "metrics.favorites": "platform",
      "metrics.reposts": "platform",
      "hashtags": "capability",
      "mentions": "capability",
      "is_pinned": "capability",
      "post_id": "platform",
      "parent_id": "platform",
      "root_id": "platform"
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
  "request_id": "fe0f74f4-34a8-487e-91ed-36691e951276",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["give exactly one of username, url"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "d93f0cee-9b33-4a06-980b-eb6e825e2e74",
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
  "request_id": "5e8a923b-78e7-4944-aabe-bd5497adc01d",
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
  "request_id": "91372658-020e-482f-aec8-96582392b8eb",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/facebook/pages/reels/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `facebook.pages.reels.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/facebook/pages/reels/list.md and help me use the DataXAPI endpoint facebook.pages.reels.list (Facebook page reels).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Ffacebook%2Fpages%2Freels%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20facebook.pages.reels.list%20%28Facebook%20page%20reels%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Ffacebook%2Fpages%2Freels%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20facebook.pages.reels.list%20%28Facebook%20page%20reels%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Search and SEO, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Social media data on other platforms: [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/), [Bilibili user videos](https://dataxapi.com/apis/bilibili/users/videos/list/), [Bilibili video detail](https://dataxapi.com/apis/bilibili/videos/get/), [Bilibili video search](https://dataxapi.com/apis/bilibili/videos/search/), [Bilibili popular videos](https://dataxapi.com/apis/bilibili/videos/trending/), [Douyin trend-index creator top videos](https://dataxapi.com/apis/douyin/index/creators/videos/list/), [Douyin trend-index keyword hot videos](https://dataxapi.com/apis/douyin/index/videos/search/), [Douyin user videos](https://dataxapi.com/apis/douyin/users/videos/list/), [Douyin video detail](https://dataxapi.com/apis/douyin/videos/get/), [Douyin video play count](https://dataxapi.com/apis/douyin/videos/metrics/), [Douyin related videos](https://dataxapi.com/apis/douyin/videos/related/), [Douyin video search](https://dataxapi.com/apis/douyin/videos/search/), [Douyin trending videos](https://dataxapi.com/apis/douyin/videos/trending/), [Kuaishou user videos](https://dataxapi.com/apis/kuaishou/users/videos/list/), [Kuaishou video detail](https://dataxapi.com/apis/kuaishou/videos/get/), [Kuaishou video search](https://dataxapi.com/apis/kuaishou/videos/search/), [Telegram channel messages](https://dataxapi.com/apis/telegram/channels/messages/list/), [Telegram message detail](https://dataxapi.com/apis/telegram/messages/get/), [X community posts](https://dataxapi.com/apis/x/communities/posts/list/)

Facebook endpoints: [Facebook page profile](https://dataxapi.com/apis/facebook/pages/get/), [Facebook page posts](https://dataxapi.com/apis/facebook/pages/posts/list/), [Facebook post comments](https://dataxapi.com/apis/facebook/posts/comments/list/), [Facebook post detail](https://dataxapi.com/apis/facebook/posts/get/), [Facebook page reels](https://dataxapi.com/apis/facebook/pages/reels/list/), [Facebook group posts](https://dataxapi.com/apis/facebook/groups/posts/list/), [Facebook event search](https://dataxapi.com/apis/facebook/events/search/), [Facebook event detail](https://dataxapi.com/apis/facebook/events/get/), [Facebook post search](https://dataxapi.com/apis/facebook/posts/search/), [Facebook video transcript](https://dataxapi.com/apis/facebook/posts/transcript/get/), [Facebook page search](https://dataxapi.com/apis/facebook/pages/search/), [Facebook Marketplace listing details](https://dataxapi.com/apis/facebook/marketplace/products/get/)

Related: [All Facebook endpoints](https://dataxapi.com/apis/facebook/), [Social media data](https://dataxapi.com/categories/social/), [The post object's fields](https://dataxapi.com/docs/objects/post/)

## Questions

### How much does the Facebook page reels API cost?

$0.0020 per call. The most one call (one page) can cost is $0.0020. With limit, one request is at most 10 pages, $0.0200.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### How many items does one call return, and how do I get the next page?

10 items a page. The page size is the platform's; with limit one request gets several pages, at most 10, each charged as one call ($0.002), so at most $0.02. For the next page pass page.next_cursor as cursor; a cursor is valid for 1 hour. page.has_more is false on the last page.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2026-12-23 01:25 UTC. Catalog revision 973ccc0e2a65106f. [HTML version](https://dataxapi.com/apis/facebook/pages/reels/list/)
