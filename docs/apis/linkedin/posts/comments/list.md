# LinkedIn post comments API

Use a LinkedIn post link to get up to 10 comments on that post in a single page. The returned comments are sorted from newest to oldest. Fields include text, time, likes, replies, whether pinned or edited, and the commenter's name, handle, picture and profile headline. $0.0050 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/linkedin/posts/comments/list`
- ID: `linkedin.posts.comments.list`
- Also known as: linkedin comments, comments on a linkedin post, linkedin post replies
- Price: $0.0050 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: up to 10 a page, one page only
- Returns the standard comment object, the same on every platform
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=linkedin.posts.comments.list&params=%7B%22url%22%3A%22https%3A%2F%2Fwww.linkedin.com%2Fposts%2Fsatyanadella_climbing-from-a-base-model-to-the-frontier-activity-7530839822152708096-r9PH%22%7D)
- In Chinese: [LinkedIn 帖子评论 API](https://dataxapi.com/zh/apis/linkedin/posts/comments/list/)

## What you get

Recorded 2026-12-02 08:22 UTC. Editing inputs does not change this sample. Names are masked. A dash means no value in the sample.

| Comment | Author | Likes | Replies | Posted (UTC) |
| --- | --- | --- | --- | --- |
| Rip Oracle of Oha… | C… | 0 | 0 | 2026-12-02 08:22 |
| The legend never dies they just… | K… | 0 | 0 | 2026-12-02 08:22 |
| A legend for sure… compounding i… | V… | 1 | 0 | 2026-12-02 07:47 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `url` | text | Yes | Link to the post, the kind that starts linkedin.com/posts/ and carries its activity number. Example: `https://www.linkedin.com/posts/satyanadella_climbing-from-a-base-model-to-the-frontier-activity-7530839822152708096-r9PH`. Full link: `https://www.linkedin.com/posts/satyanadella_climbing-from-a-base-model-to-the-frontier-activity-7530839822152708096-r9PH`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of comment objects. Stable: fields are only ever added.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID. | `compact` | Yes |
| `url` | link | Link that opens the comment. | `compact` | Yes |
| `text` | text | Text. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `published_at` | time | When it was posted. | `compact` | Yes |
| `author` | object | Commenter. | `compact` | Yes |
| `author.id` | text | Commenter's account ID. On this platform: The commenter's member ID on LinkedIn (starting ACoAA); a company's number for a company. | `compact` | Yes |
| `author.username` | text | Commenter's handle. | `compact` | Yes |
| `author.name` | text | Commenter's display name. | `compact` | Yes |
| `author.avatar_url` | link | Commenter's avatar. | `standard` | Yes |
| `metrics` | object | Engagement counts. | `compact` | Yes |
| `metrics.likes` | integer | Likes. | `compact` | Yes |
| `metrics.comments` | integer | Replies. | `compact` | Yes |
| `post_id` | text | ID of the post it is under. On this platform: The post's activity number. | `compact` | Yes |
| `parent_id` | text | ID of the comment it replies to directly; null for a top-level comment. | `compact` | Not provided here |
| `root_id` | text | ID of the top-level comment of its thread; null for a top-level comment. | `compact` | Not provided here |
| `ext.author_headline` | text | The line under the commenter's name on their profile (a role or a description), as written; null for a company. | `full` | Yes |
| `ext.pinned` | yes/no | Whether it is pinned. | `full` | Yes |
| `ext.edited` | yes/no | Whether it was edited. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 493 B, `standard` 649 B, `full` 832 B (measured on the response recorded 2026-12-02 08:22 UTC).

## Paging

Only the returned comments are sorted by publication time, newest first. There is no next page and no `limit` parameter.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0050, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0050 (send `X-Max-Price` to refuse anything above your own limit) |

About $0.5000 per 1,000 comments if every call returns the full 10 comments.

Prices as read 2026-12-30 06:16 UTC, under price book 196, in effect since 2026-12-29 21:33 UTC; the Playground reads the price in force before a run.

## If the object does not exist

A post that does not exist is not answered with a 404: it returns an empty result, which cannot be told from a post without comments.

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
curl -G "https://api.dataxapi.com/v1/linkedin/posts/comments/list" \
  --data-urlencode "url=https://www.linkedin.com/posts/satyanadella_climbing-from-a-base-model-to-the-frontier-activity-7530839822152708096-r9PH" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.linkedin.posts.comments.list(url="https://www.linkedin.com/posts/satyanadella_climbing-from-a-base-model-to-the-frontier-activity-7530839822152708096-r9PH")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.linkedin.posts.comments.list({ url: "https://www.linkedin.com/posts/satyanadella_climbing-from-a-base-model-to-the-frontier-activity-7530839822152708096-r9PH" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call linkedin.posts.comments.list url=https://www.linkedin.com/posts/satyanadella_climbing-from-a-base-model-to-the-frontier-activity-7530839822152708096-r9PH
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

Add this to your MCP client, then ask your agent to call `linkedin.posts.comments.list`.

## Responses

### 200

From a response recorded 2026-12-02 08:22 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 2.4 KB in the standard view (1.9 KB compact, 2.9 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "b934334a-d641-4ace-b761-e8b48d995850",
  "data": {
    "items": [
      {
        "id": "7054631916621257061",
        "url": "https://www.linkedin.com/feed/update/urn:li:activity:7054631916621257061",
        "text": "What lens did you use for this?",
        "published_at": "2026-12-02T08:22:52.000Z",
        "author": {
          "id": "13777641",
          "username": "hannah.w.photo",
          "name": "Hannah Weiss",
          "avatar_url": "https://media.licdn.com/dms/image/v2/n3HX28Zm_U4NvHJr/profile-displayphoto-shrink_100_100/0/"
        },
        "metrics": { "likes": 0, "comments": 0 },
        "post_id": "7050529358070812472"
      },
      // … 2 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 3
  },
  "warnings": [],
  "meta": {
    "capability": "linkedin.posts.comments.list",
    "result_status": "complete",
    "fetched_at": "2026-12-02T08:22:59.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "parent_id": "capability", "root_id": "capability" },
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "a97e5d81-fdc9-45ae-becf-b8305fc0d043",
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
  "request_id": "bb8cebdf-93de-4785-967b-b9fc62120672",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.005",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.005). Top up at top_up_url: $10 at least, about 2,000 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.005）。到 top_up_url 充值：最低 $10，按这次的价格约够 2,000 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "53a5c9d0-6c68-4458-b27b-80079ed7116a",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/linkedin/posts/comments/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `linkedin.posts.comments.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/linkedin/posts/comments/list.md and help me use the DataXAPI endpoint linkedin.posts.comments.list (LinkedIn post comments).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Flinkedin%2Fposts%2Fcomments%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20linkedin.posts.comments.list%20%28LinkedIn%20post%20comments%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Flinkedin%2Fposts%2Fcomments%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20linkedin.posts.comments.list%20%28LinkedIn%20post%20comments%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Social media data on other platforms: [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/), [Bilibili comment replies](https://dataxapi.com/apis/bilibili/comments/replies/list/), [Bilibili video comments](https://dataxapi.com/apis/bilibili/videos/comments/list/), [Douyin video comments](https://dataxapi.com/apis/douyin/videos/comments/list/), [Kuaishou comment replies](https://dataxapi.com/apis/kuaishou/comments/replies/list/), [Kuaishou video comments](https://dataxapi.com/apis/kuaishou/videos/comments/list/), [Facebook post comments](https://dataxapi.com/apis/facebook/posts/comments/list/), [Instagram comment replies](https://dataxapi.com/apis/instagram/comments/replies/list/), [Instagram post comments](https://dataxapi.com/apis/instagram/posts/comments/list/), [TikTok comment replies](https://dataxapi.com/apis/tiktok/comments/replies/list/), [TikTok video comments](https://dataxapi.com/apis/tiktok/videos/comments/list/), [Weibo comment replies](https://dataxapi.com/apis/weibo/comments/replies/list/), [Weibo post comments](https://dataxapi.com/apis/weibo/posts/comments/list/), [Xiaohongshu comment replies](https://dataxapi.com/apis/xiaohongshu/comments/replies/list/), [Xiaohongshu note comments](https://dataxapi.com/apis/xiaohongshu/notes/comments/list/), [YouTube comment replies](https://dataxapi.com/apis/youtube/comments/replies/list/), [YouTube video comments](https://dataxapi.com/apis/youtube/videos/comments/list/), [WeChat Channels video comments](https://dataxapi.com/apis/wechat_channels/videos/comments/list/)

LinkedIn endpoints: [LinkedIn ad detail](https://dataxapi.com/apis/linkedin/ads/get/), [LinkedIn Ad Library search](https://dataxapi.com/apis/linkedin/ads/search/), [LinkedIn company page](https://dataxapi.com/apis/linkedin/companies/get/), [LinkedIn company posts](https://dataxapi.com/apis/linkedin/companies/posts/list/), [LinkedIn post detail](https://dataxapi.com/apis/linkedin/posts/get/), [LinkedIn post search](https://dataxapi.com/apis/linkedin/posts/search/), [LinkedIn video transcript](https://dataxapi.com/apis/linkedin/posts/transcript/get/), [LinkedIn profile](https://dataxapi.com/apis/linkedin/users/get/), [LinkedIn profile posts](https://dataxapi.com/apis/linkedin/users/posts/list/), [LinkedIn job search](https://dataxapi.com/apis/linkedin/jobs/search/), [LinkedIn company search](https://dataxapi.com/apis/linkedin/companies/search/), [LinkedIn post comments](https://dataxapi.com/apis/linkedin/posts/comments/list/), [LinkedIn job details](https://dataxapi.com/apis/linkedin/jobs/get/)

Related: [All LinkedIn endpoints](https://dataxapi.com/apis/linkedin/), [Social media data](https://dataxapi.com/categories/social/), [The comment object's fields](https://dataxapi.com/docs/objects/comment/)

## Questions

### How much does the LinkedIn post comments API cost?

$0.0050 per call. The most one call can cost is $0.0050.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

Only the returned comments are sorted by publication time, newest first. There is no next page and no limit parameter.

### What happens if the object does not exist?

A post that does not exist is not answered with a 404: it returns an empty result, which cannot be told from a post without comments.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/linkedin/posts/comments/list/)
