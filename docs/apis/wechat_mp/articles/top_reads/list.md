# WeChat Official Account 100k+ article ranking API

Get up to 50 articles with 100,000+ reads for a category and day with summaries and engagement. Yesterday’s chart updates daily at 18:30 UTC+8, from $0.0120 per call with no charge for failures.

- Endpoint: `GET https://api.dataxapi.com/v1/wechat_mp/articles/top_reads/list`
- ID: `wechat_mp.articles.top_reads.list`
- Also known as: WeChat Official Account 100k+ article ranking API
- Price: $0.0120 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 50 a page, everything in one answer, no paging
- Returns 100k+ article, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=wechat_mp.articles.top_reads.list&params=%7B%22date%22%3A%222026-12-28%22%2C%22category%22%3A%22%E6%80%BB%E6%8E%92%E5%90%8D%22%7D)
- In Chinese: [微信公众号十万加爆款文章榜 API](https://dataxapi.com/zh/apis/wechat_mp/articles/top_reads/list/)

## What you get

The first 8 rows of a response recorded 2026-12-29 18:49 UTC.

| Field | Value |
| --- | --- |
| rank | 1 |
| published_at | 2026-12-28 01:16 UTC |
| likes | 591 |
| shares | 4579 |
| comments | 83 |
| reads | 10w+ |
| watch | 170 |
| original | true |

## How to rank articles above the threshold

A 50-article chart had a first row showing 10w+ reads, 591 likes and 4,579 shares. Treat the read label as a lower bound. Use the original link for editorial review.

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `date` | text | Yes | An archived chart date through yesterday in China, YYYY-MM-DD. Example: `2026-12-28`. |
| `category` | text | Yes | Use one exact chart category: 总排名、人文资讯、知识百科、健康养生、时尚潮流、美食餐饮、乐活生活、旅游出行、搞笑幽默、情感心理、体育娱乐、美容美体、文摘精选、财富理财、科技数码、创投商业、汽车交通、房产楼市、职场发展、教育考试、学术研究、企业品牌. Example: `总排名`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

From yesterday’s chart to posts and comments

Yesterday’s chart updates at 18:30 UTC+8. Use yesterday’s date and category=总排名. Keep article and account IDs. Pass the original url to details and featured comments. Compare article IDs in the same category tomorrow. Treat 10w+ as a lower bound.

Rolling content discovery · https://github.com/data-x-api/viral-video-finder/blob/main/viral_video_finder.py

WeChat Official Account 100k+ article ranking (wechat_mp.articles.top_reads.list) · Categories per day × Days · $0.012/call · empty result budget $0 · cap $0.012 per call

WeChat Official Account article detail (wechat_mp.articles.get) · Posts per day × Days · $0.02/call · not-found budget $0.02 · cap $0.02 per call

WeChat Official Account article comments (wechat_mp.articles.comments.list) · Posts per day × Comment pages per post × Days · $0.02/page · empty result budget $0.02 · not-found budget $0.02 · cap $0.02 per call

Default estimate $0.052. Upper bound $0.052. Fetch one page per call until the cursor ends. Only the listed empty and not-found outcomes replace regular charges. Check receipts for actual charges. Local estimate only, no requests or scheduling.

## Returned fields

`data.items` is a list of 100k+ article objects. Preview: the structure may change, announced beforehand.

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
| `id` | text | Chart article ID. | `compact` | Yes |
| `account_id` | text | Official Account ID. | `compact` | Yes |
| `summary` | text | Article summary. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `reads` | text | Read count lower bound. | `compact` | Yes |
| `watch` | text | Wow count as displayed. | `compact` | Yes |
| `original` | yes/no | Marked original. | `compact` | Yes |
| `url` | link | Original article URL. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 982 B, `standard` 982 B, `full` 982 B (measured on the response recorded 2026-12-29 18:49 UTC).

## Paging

50 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0120, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0120 (send `X-Max-Price` to refuse anything above your own limit) |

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
curl -G "https://api.dataxapi.com/v1/wechat_mp/articles/top_reads/list" \
  --data-urlencode "date=2026-12-28" \
  --data-urlencode "category=总排名" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.wechat_mp.articles.top_reads.list(date="2026-12-28", category="总排名")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.wechat_mp.articles.top_reads.list({ date: "2026-12-28", category: "总排名" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call wechat_mp.articles.top_reads.list date=2026-12-28 'category=总排名'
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

Add this to your MCP client, then ask your agent to call `wechat_mp.articles.top_reads.list`.

## Responses

### 200

From a response recorded 2026-12-29 18:49 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 48.4 KB in the standard view (48.4 KB compact, 48.4 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "77b75c09-3031-4d59-a2db-901a466aaca7",
  "data": {
    "items": [
      {
        "date": "2026-12-28",
        "category": "总排名",
        "rank": 1,
        "title": "周末露营装备清单，新手照着买就行",
        "author": "认真生活的阿雅",
        "published_at": "2026-12-28T01:16:00.000Z",
        "cover": "https://mp.weixin.qq.com/s/Sb4Zi7M9O4hejHjp9YN8z5",
        "likes": "591",
        "shares": "4579",
        "comments": "83",
        "id": "2666382688_1",
        "account_id": "gh_99465ce24fea",
        "summary": "周末露营这件事，越简单越好",
        "reads": "10w+",
        "watch": "170",
        "original": true,
        "url": "https://mp.weixin.qq.com/s/az1GaoJkG6mPqkEbs2rS1m"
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
    "capability": "wechat_mp.articles.top_reads.list",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:29.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.012",
      "currency": "USD",
      "balance_after": "9.988"
    }
  }
}
```

### 200 · Another example

From a recording of 2026-12-29 18:49 UTC, edited by hand to show this case. The request ID and balance are made up.

Size as sent: 416 B in the standard view (416 B compact, 416 B full).

```jsonc
{
  "code": "ok",
  "request_id": "4c2bd709-ee06-474d-b100-f2bfdf13cb0e",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "wechat_mp.articles.top_reads.list",
    "result_status": "empty",
    "fetched_at": "2026-12-29T18:49:29.000Z",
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
  "request_id": "d20a2255-e2f8-446d-85a2-5c57edae5345",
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
  "request_id": "2335bc00-b488-46b5-a396-3601b3e92f6f",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.012",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.012). Top up at top_up_url: $10 at least, about 833 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.012）。到 top_up_url 充值：最低 $10，按这次的价格约够 833 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "f9f6a8a6-1675-4f3e-b0c2-699e4aa96507",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/wechat_mp/articles/top_reads/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `wechat_mp.articles.top_reads.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/wechat_mp/articles/top_reads/list.md and help me use the DataXAPI endpoint wechat_mp.articles.top_reads.list (WeChat Official Account 100k+ article ranking).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fwechat_mp%2Farticles%2Ftop_reads%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20wechat_mp.articles.top_reads.list%20%28WeChat%20Official%20Account%20100k%2B%20article%20ranking%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fwechat_mp%2Farticles%2Ftop_reads%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20wechat_mp.articles.top_reads.list%20%28WeChat%20Official%20Account%20100k%2B%20article%20ranking%29.)

## Related

Part of DataXAPI's Social media data. The same key also works for: Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Social media data on other platforms: [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/), [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/), [Bilibili comment replies](https://dataxapi.com/apis/bilibili/comments/replies/list/), [Bilibili hot searches](https://dataxapi.com/apis/bilibili/trends/list/), [Bilibili user profile](https://dataxapi.com/apis/bilibili/users/get/), [Bilibili user videos](https://dataxapi.com/apis/bilibili/users/videos/list/), [Bilibili video comments](https://dataxapi.com/apis/bilibili/videos/comments/list/), [Bilibili video detail](https://dataxapi.com/apis/bilibili/videos/get/), [Bilibili video transcript (video to text)](https://dataxapi.com/apis/bilibili/videos/transcript/get/), [Bilibili video search](https://dataxapi.com/apis/bilibili/videos/search/), [Bilibili popular videos](https://dataxapi.com/apis/bilibili/videos/trending/), [Douyin trend-index brand trends](https://dataxapi.com/apis/douyin/index/brands/history/), [Douyin trend-index brand comparison](https://dataxapi.com/apis/douyin/index/brands/metrics/), [Douyin trend-index creator top videos](https://dataxapi.com/apis/douyin/index/creators/videos/list/), [Douyin trend-index keyword audience](https://dataxapi.com/apis/douyin/index/keywords/audience/get/), [Douyin trend-index keyword trends](https://dataxapi.com/apis/douyin/index/keywords/history/), [Douyin trend-index related keywords](https://dataxapi.com/apis/douyin/index/keywords/related/), [Douyin trend-index live hot topics](https://dataxapi.com/apis/douyin/index/trends/list/), [Douyin trend-index keyword hot videos](https://dataxapi.com/apis/douyin/index/videos/search/), [Douyin hot search board](https://dataxapi.com/apis/douyin/trends/list/)

WeChat Official Accounts endpoints: [WeChat Official Account articles](https://dataxapi.com/apis/wechat_mp/accounts/articles/list/), [WeChat Official Account profile](https://dataxapi.com/apis/wechat_mp/accounts/get/), [WeChat Official Account article comments](https://dataxapi.com/apis/wechat_mp/articles/comments/list/), [WeChat Official Account article detail](https://dataxapi.com/apis/wechat_mp/articles/get/), [WeChat Official Account article with its stats](https://dataxapi.com/apis/wechat_mp/articles/full/get/), [WeChat Official Account low-follower viral articles](https://dataxapi.com/apis/wechat_mp/articles/trending/), [WeChat Official Account article stats](https://dataxapi.com/apis/wechat_mp/articles/metrics/), [WeChat Official Account comment replies](https://dataxapi.com/apis/wechat_mp/comments/replies/list/), [WeChat Official Account name search](https://dataxapi.com/apis/wechat_mp/accounts/search/), [WeChat Official Account owner](https://dataxapi.com/apis/wechat_mp/accounts/owner/get/), [WeChat Official Account 100k+ article ranking](https://dataxapi.com/apis/wechat_mp/articles/top_reads/list/)

Related: [All WeChat Official Accounts endpoints](https://dataxapi.com/apis/wechat_mp/), [Social media data](https://dataxapi.com/categories/social/), [The 100k+ article object's fields](https://dataxapi.com/docs/objects/popular_article/)

## Questions

### How much does the WeChat Official Account 100k+ article ranking API cost?

$0.0120 per call. The most one call can cost is $0.0120.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

50 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

---

Last checked 2027-01-01 06:16 UTC. Catalog revision 7dca118fb25c8e0c. [HTML version](https://dataxapi.com/apis/wechat_mp/articles/top_reads/list/)
