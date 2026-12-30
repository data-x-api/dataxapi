# Facebook page profile API

Get a public Facebook page by handle, ID or link: name, intro, follower count, likes, category, website, creation date. It also gives the page's ID in Meta's ad library, what getting its ads takes. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/facebook/pages/get`
- ID: `facebook.pages.get`
- Also known as: facebook page info, facebook page details, fb page followers and likes
- Price: $0.0020 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one account object
- Returns the standard account object, the same on every platform
- Need the page ID? [Facebook page search](https://dataxapi.com/apis/facebook/pages/search/) → `id` · $0.0055 for one call each
- `username` is in the link: `facebook.com/<username>`. Or pass the whole link as `url`.
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=facebook.pages.get&params=%7B%22id%22%3A%22100044561550831%22%7D)
- In Chinese: [Facebook 主页资料 API](https://dataxapi.com/zh/apis/facebook/pages/get/)

## What you get

Figures, prices and dates recorded 2026-10-12 18:50 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Display name | Northside Coffee Roasters |
| Followers | 28,000,000 |
| Bio | Specialty coffee, roasted in small batches since 2014. |
| When the account was created | 2009-03-04 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | give exactly one of `id`, `username`, `url` | Page ID, a string of digits. Example: `100044561550831`. |
| `username` | text | give exactly one of `id`, `username`, `url` | Page handle: the segment after facebook.com/ in the page's link. Example: `NASA`. |
| `url` | text | give exactly one of `id`, `username`, `url` | Link to the page, written facebook.com/handle. Example: `https://www.facebook.com/NASA`. Full link: `https://www.facebook.com/NASA`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one account object. Stable: fields are only ever added.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID. | `compact` | Yes |
| `username` | text | Handle. | `compact` | Yes |
| `name` | text | Display name. | `compact` | Yes |
| `url` | link | Link to the profile. | `compact` | Yes |
| `bio` | text | Bio. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `avatar_url` | link | Avatar. | `standard` | Yes |
| `verified` | yes/no | Whether the account is verified. | `standard` | Not provided here |
| `created_at` | time | When the account was created. On this platform: The day the page was created; no time of day. | `standard` | Yes |
| `metrics` | object | Account counts. | `compact` | Yes |
| `metrics.followers` | integer | Followers. On this platform: People who follow the page; from a thousand up the platform gives a rounded figure. | `compact` | Yes |
| `metrics.following` | integer | Following. | `compact` | The platform has none |
| `metrics.posts` | integer | Posts published. | `compact` | Not provided here |
| `ext.likes` | integer | People who like the page. | `full` | Yes |
| `ext.talking_about` | integer | People talking about the page. | `full` | Yes |
| `ext.category` | text | The page's category, as the platform words it. | `full` | Yes |
| `ext.website` | link | The website the page gives. | `full` | Yes |
| `ext.ad_library_id` | text | The page's ID in Meta's ad library, which is not the page's id; it is the ID that gets the page's ads (meta.advertisers.ads.list). | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 339 B, `standard` 822 B, `full` 980 B (measured on the response recorded 2026-10-12 18:50 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0020, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0020 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-30 06:16 UTC, under price book 196, in effect since 2026-12-29 21:33 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/facebook/pages/get" \
  --data-urlencode "id=100044561550831" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.facebook.pages.get(id="100044561550831")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.facebook.pages.get({ id: "100044561550831" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call facebook.pages.get id=100044561550831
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

Add this to your MCP client, then ask your agent to call `facebook.pages.get`.

## Responses

### 200

From a response recorded 2026-10-12 18:50 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 1.2 KB in the standard view (738 B compact, 1.3 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "6950f75d-04b4-41c8-ba84-f6d57a7affbe",
  "data": {
    "item": {
      "id": "100056712144135",
      "username": "northside-coffee",
      "name": "Northside Coffee Roasters",
      "url": "https://www.facebook.com/northside-coffee",
      "bio": "Specialty coffee, roasted in small batches since 2014.",
      "avatar_url": "https://scontent.xx.fbcdn.net/v/t39.30808-1/400185596_164569509601315_n.jpg",
      "created_at": "2009-03-04T00:00:00.000Z",
      "metrics": { "followers": 28000000 },
      "approximate": [
        { "field": "metrics.followers", "kind": "approximate" }
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "facebook.pages.get",
    "result_status": "complete",
    "fetched_at": "2026-10-12T18:50:56.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "verified": "capability",
      "metrics.following": "platform",
      "metrics.posts": "capability"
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
  "request_id": "a3d5ba30-012e-44c0-b776-87597b4dac01",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["give exactly one of id, username, url"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "896dccbd-d9af-44f6-9bc8-2d6b40383c85",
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
  "request_id": "8996b843-ba73-4684-aed0-5c03cd300597",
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
  "request_id": "9c9531d2-6c4b-4021-99f4-39f2000d7510",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

This recorded response is 1,552 tokens as the platform's own JSON, 463 as DataXAPI's JSON, and 140 as an AI reads it through DataXAPI's MCP server: 91% fewer (counted 2026-11-06).

[This example as a JSON file](https://dataxapi.com/apis/facebook/pages/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `facebook.pages.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/facebook/pages/get.md and help me use the DataXAPI endpoint facebook.pages.get (Facebook page profile).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Ffacebook%2Fpages%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20facebook.pages.get%20%28Facebook%20page%20profile%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Ffacebook%2Fpages%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20facebook.pages.get%20%28Facebook%20page%20profile%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

The same thing on other platforms: [Bilibili user profile](https://dataxapi.com/apis/bilibili/users/get/), [Douyin user profile](https://dataxapi.com/apis/douyin/users/get/), [Kuaishou user profile](https://dataxapi.com/apis/kuaishou/users/get/), [Telegram channel profile](https://dataxapi.com/apis/telegram/channels/get/), [LinkedIn company page](https://dataxapi.com/apis/linkedin/companies/get/), [Threads user profile](https://dataxapi.com/apis/threads/users/get/), [Instagram user profile](https://dataxapi.com/apis/instagram/users/get/), [TikTok user profile](https://dataxapi.com/apis/tiktok/users/get/), [Weibo user profile](https://dataxapi.com/apis/weibo/users/get/), [X user profile](https://dataxapi.com/apis/x/users/get/), [Xiaohongshu user profile](https://dataxapi.com/apis/xiaohongshu/users/get/), [YouTube channel profile](https://dataxapi.com/apis/youtube/channels/get/), [WeChat Channels account profile](https://dataxapi.com/apis/wechat_channels/users/get/), [WeChat Official Account profile](https://dataxapi.com/apis/wechat_mp/accounts/get/), [WeChat Channels account profile (backup)](https://dataxapi.com/apis/wechat_channels/backup/users/get/), [Reddit user profile](https://dataxapi.com/apis/reddit/users/get/), [Zhihu user profile](https://dataxapi.com/apis/zhihu/users/get/), [LinkedIn profile](https://dataxapi.com/apis/linkedin/users/get/)

More Social media data on other platforms: [Douyin user search](https://dataxapi.com/apis/douyin/users/search/)

Facebook endpoints: [Facebook page profile](https://dataxapi.com/apis/facebook/pages/get/), [Facebook page posts](https://dataxapi.com/apis/facebook/pages/posts/list/), [Facebook post comments](https://dataxapi.com/apis/facebook/posts/comments/list/), [Facebook post detail](https://dataxapi.com/apis/facebook/posts/get/), [Facebook page reels](https://dataxapi.com/apis/facebook/pages/reels/list/), [Facebook group posts](https://dataxapi.com/apis/facebook/groups/posts/list/), [Facebook event search](https://dataxapi.com/apis/facebook/events/search/), [Facebook event detail](https://dataxapi.com/apis/facebook/events/get/), [Facebook post search](https://dataxapi.com/apis/facebook/posts/search/), [Facebook video transcript](https://dataxapi.com/apis/facebook/posts/transcript/get/), [Facebook page search](https://dataxapi.com/apis/facebook/pages/search/), [Facebook Marketplace listing details](https://dataxapi.com/apis/facebook/marketplace/products/get/)

How-to guides and answers: [Meta Ad Library API: search ads and get every ad a Facebook page runs (2026)](https://dataxapi.com/answers/meta-ad-library-api/)

Skills that use this endpoint: [Account check-up](https://dataxapi.com/skills/account-audit/)

Related: [All Facebook endpoints](https://dataxapi.com/apis/facebook/), [Social media data](https://dataxapi.com/categories/social/), [The same thing on 17 platforms, side by side](https://dataxapi.com/roles/accounts-get/), [The account object's fields](https://dataxapi.com/docs/objects/account/)

## Questions

### How much does the Facebook page profile API cost?

$0.0020 per call. The most one call can cost is $0.0020.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/facebook/pages/get/)
