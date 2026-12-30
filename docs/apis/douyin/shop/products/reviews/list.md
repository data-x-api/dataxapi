# Douyin product reviews API

Page through the buyers' reviews of a product of Douyin's shop by its ID or link, in the platform's order or newest first, all or only the good, middling, bad, with pictures or video, or followed up: text, time, variant bought, pictures, good or bad, helpful votes, views, follow-ups and the shop's reply. Up to 20 items a call; $0.0250 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/douyin/shop/products/reviews/list`
- ID: `douyin.shop.products.reviews.list`
- Also known as: douyin shop reviews, douyin product comments, douyin ecommerce reviews, douyin mall reviews
- Price: $0.0250 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 20 a page, a page, with a cursor for the next
- Returns review, a preview structure that may still change
- Need the product ID? [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/) → `id` · $0.0500 for one call each
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=douyin.shop.products.reviews.list&params=%7B%22id%22%3A%223846910479511454147%22%7D)
- In Chinese: [抖音商品评价 API](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list/)

## What you get

Figures, prices and dates recorded 2026-12-09 13:09 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Text of the review | 物流很快，尺寸刚好 |
| Reviewer's display name | 橘子汽水不加冰 |
| When it was written | 2024-10-03 03:24 UTC |
| Which variant was bought | 规格：单杯装 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | give exactly one of `id`, `url` | Product ID, a string of about 19 digits: the id a product search gives, or the digits after id= in the product's link. With only a link, give it as url. Example: `3846910479511454147`. |
| `url` | text | give exactly one of `id`, `url` | Link to the product, pasted as it is: the product page's web link https://haohuo.jinritemai.com/…?id=…, or a whole share text with that link in it. Example: `https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=3846910479511454147`. Full link: `https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=3844860747389731062`. Share text with a link inside: `【抖音商城】示例商品 https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=3844860747389731062 复制链接打开抖音`. |
| `sort` | text |  | relevance: the platform's own order (the default); latest: newest first. Values: `relevance` (default), `latest`. Example: `latest`. |
| `filter` | text |  | Only one kind: positive, neutral or negative reviews, with_media (with pictures or video), with_followups (followed up later); all when left out. Values: `positive`, `neutral`, `negative`, `with_media`, `with_followups`. Example: `negative`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 20) pages, at most 5, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of review objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID. | `compact` | Yes |
| `product_id` | text | ID of the product it reviews. | `compact` | Yes |
| `text` | text | Text of the review; null when the buyer gave a rating and wrote nothing. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `rating` | number | The buyer's rating of the product, out of 5. | `compact` | Depends on the request |
| `published_at` | time | When it was written. | `compact` | Yes |
| `author` | object | Reviewer. | `compact` | Yes |
| `author.id` | text | Reviewer's account ID. | `compact` | Not provided here |
| `author.name` | text | Reviewer's display name, as the platform shows it (it may be masked). | `compact` | Yes |
| `author.avatar_url` | link | Reviewer's avatar. | `standard` | Yes |
| `images` | list of link | Addresses of the pictures the buyer attached. | `standard` | Yes |
| `variant` | text | Which variant was bought, as the platform words it. | `standard` | Yes |
| `ext.sentiment` | text | How the platform files the review: positive (好评), neutral (中评) or negative (差评). Values: `positive`, `neutral`, `negative`. | `full` | Yes |
| `ext.helpful` | integer | People who marked the review helpful. | `full` | Yes |
| `ext.views` | integer | Times the review was viewed, as the platform shows it. | `full` | Yes |
| `ext.shop_reply` | text | The shop's reply to the review; null where it has none. | `full` | Yes |
| `ext.anonymous` | yes/no | Whether the review was posted anonymously (the name is then masked). | `full` | Yes |
| `ext.video_urls` | list of link | Addresses of the videos the buyer attached; an empty list where there are none. | `full` | Yes |
| `ext.followups` | list of object | What the buyer added to the review later (follow-ups), in order of time; an empty list where there are none. | `full` | Yes |
| `ext.followups[].published_at` | time | When it was added. | `full` | Yes |
| `ext.followups[].text` | text | Its text; null where the buyer added only pictures. | `full` | Yes |
| `ext.followups[].images` | list of link | Addresses of the pictures it attached. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

With `id`, `sort=relevance`, `filter=positive`: `rating` not returned.

With `id`, `sort=relevance`, `filter=neutral`: `rating` not returned.

With `id`, `sort=relevance`, `filter=negative`: `rating` not returned.

With `id`, `sort=relevance`, `filter=with_media`: `rating` not returned.

With `id`, `sort=relevance`, `filter=with_followups`: `rating` not returned.

With `id`, `sort=latest`, `filter=positive`: `rating` not returned.

With `id`, `sort=latest`, `filter=neutral`: `rating` not returned.

With `id`, `sort=latest`, `filter=negative`: `rating` not returned.

With `id`, `sort=latest`, `filter=with_media`: `rating` not returned.

With `id`, `sort=latest`, `filter=with_followups`: `rating` not returned.

With `url`, `sort=relevance`, `filter=positive`: `rating` not returned.

With `url`, `sort=relevance`, `filter=neutral`: `rating` not returned.

With `url`, `sort=relevance`, `filter=negative`: `rating` not returned.

With `url`, `sort=relevance`, `filter=with_media`: `rating` not returned.

With `url`, `sort=relevance`, `filter=with_followups`: `rating` not returned.

With `url`, `sort=latest`, `filter=positive`: `rating` not returned.

With `url`, `sort=latest`, `filter=neutral`: `rating` not returned.

With `url`, `sort=latest`, `filter=negative`: `rating` not returned.

With `url`, `sort=latest`, `filter=with_media`: `rating` not returned.

With `url`, `sort=latest`, `filter=with_followups`: `rating` not returned.

Typical size of one item: `compact` 304 B, `standard` 1.2 KB, `full` 1.5 KB (measured on the response recorded 2026-12-09 13:09 UTC).

## Paging

20 items a page. The page size is the platform's; with `limit` one request gets several pages, at most 5, each charged as one call ($0.025), so at most $0.125.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 1 hour. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0250, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0250 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 5 pages: $0.125 at most; with `X-Max-Price`, only the pages it covers |

Prices as read 2026-12-30 06:16 UTC, under price book 196, in effect since 2026-12-29 21:33 UTC; the Playground reads the price in force before a run.

## If the object does not exist

A product that does not exist cannot be told from a product without reviews: both return an empty result, not a 404.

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
curl -G "https://api.dataxapi.com/v1/douyin/shop/products/reviews/list" \
  --data-urlencode "id=3846910479511454147" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.shop.products.reviews.list(id="3846910479511454147")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.douyin.shop.products.reviews.list({ id: "3846910479511454147" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call douyin.shop.products.reviews.list id=3846910479511454147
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

Add this to your MCP client, then ask your agent to call `douyin.shop.products.reviews.list`.

## Responses

### 200

From a response recorded 2026-12-09 13:09 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 23.8 KB in the standard view (6.4 KB compact, 30.2 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "876f7a5c-5d45-44b1-845c-e76755da146c",
  "data": {
    "items": [
      {
        "id": "7066087815661345046",
        "product_id": "7490407948292819820",
        "text": "物流很快，尺寸刚好",
        "published_at": "2024-10-03T03:24:18.000Z",
        "author": {
          "name": "橘子汽水不加冰",
          "avatar_url": "https://p3-pc.douyinpic.com/aweme/100x100/aweme-avatar/tos-cn-avt-0015_b62006250baa9de6569d.jpeg"
        },
        "images": [
          "https://p3-pc-sign.douyinpic.com/tos-cn-i-0813/189332814696dfc71857~tplv-dy-resize.jpeg",
          "https://p3-pc-sign.douyinpic.com/tos-cn-i-0813/0c0c08169bab791dbe80~tplv-dy-resize.jpeg",
          // … 3 more
        ],
        "variant": "规格：单杯装"
      },
      // … 19 more
    ]
  },
  "page": {
    "next_cursor": "c1.ZPhnxLDqqsXAr__AwwrgGRhd0gyJSaVkT346LCul",
    "cursor_expires_at": "2026-12-09T14:09:51.000Z",
    "has_more": true,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.shop.products.reviews.list",
    "result_status": "complete",
    "fetched_at": "2026-12-09T13:09:51.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "author.id": "capability", "rating": "capability" },
    "billing": {
      "amount": "0.025",
      "currency": "USD",
      "balance_after": "9.975"
    }
  }
}
```

### Empty

From a response recorded 2026-12-09 13:07 UTC. The request ID and balance are made up.

Size as sent: 462 B in the standard view (462 B compact, 462 B full).

```jsonc
{
  "code": "ok",
  "request_id": "886c879b-996b-4052-8c1c-d915907d6cd1",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.shop.products.reviews.list",
    "result_status": "empty",
    "fetched_at": "2026-12-09T13:07:08.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "author.id": "capability", "rating": "capability" },
    "billing": {
      "amount": "0.025",
      "currency": "USD",
      "balance_after": "9.975"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "ae0a2d22-74c3-4e8a-b555-cf8a870cb678",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["give exactly one of id, url"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "14eff92b-6cf0-4399-97e2-20176b64da8b",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.025",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.025). Top up at top_up_url: $10 at least, about 400 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.025）。到 top_up_url 充值：最低 $10，按这次的价格约够 400 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "41ce4dd3-0269-4351-b56c-3d95b231f495",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/douyin/shop/products/reviews/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `douyin.shop.products.reviews.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/douyin/shop/products/reviews/list.md and help me use the DataXAPI endpoint douyin.shop.products.reviews.list (Douyin product reviews).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdouyin%2Fshop%2Fproducts%2Freviews%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20douyin.shop.products.reviews.list%20%28Douyin%20product%20reviews%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdouyin%2Fshop%2Fproducts%2Freviews%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20douyin.shop.products.reviews.list%20%28Douyin%20product%20reviews%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

Douyin endpoints: [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/), [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/), [Douyin hot search board](https://dataxapi.com/apis/douyin/trends/list/), [Douyin user profile](https://dataxapi.com/apis/douyin/users/get/), [Douyin creator engagement and follower trends](https://dataxapi.com/apis/douyin/users/history/), [Douyin user search](https://dataxapi.com/apis/douyin/users/search/), [Douyin user videos](https://dataxapi.com/apis/douyin/users/videos/list/), [Douyin video comments](https://dataxapi.com/apis/douyin/videos/comments/list/), [Douyin video detail](https://dataxapi.com/apis/douyin/videos/get/), [Douyin video transcript (video to text)](https://dataxapi.com/apis/douyin/videos/transcript/get/), [Douyin video play count](https://dataxapi.com/apis/douyin/videos/metrics/), [Douyin related videos](https://dataxapi.com/apis/douyin/videos/related/), [Douyin video search](https://dataxapi.com/apis/douyin/videos/search/), [Douyin trending videos](https://dataxapi.com/apis/douyin/videos/trending/), [Douyin search suggestions](https://dataxapi.com/apis/douyin/keywords/related/), [Douyin live search](https://dataxapi.com/apis/douyin/lives/search/), [Douyin hashtag search](https://dataxapi.com/apis/douyin/hashtags/search/), [Douyin music search](https://dataxapi.com/apis/douyin/music/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/), [Douyin video downloader, no watermark](https://dataxapi.com/apis/douyin/videos/media/get/), [Douyin music detail](https://dataxapi.com/apis/douyin/music/get/), [Douyin live room status](https://dataxapi.com/apis/douyin/live/rooms/get/), [Douyin videos using a sound](https://dataxapi.com/apis/douyin/tracks/videos/list/), [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get/), [Douyin trending keyword history](https://dataxapi.com/apis/douyin/trends/history/list/), [Douyin hot video comment keywords](https://dataxapi.com/apis/douyin/videos/comment_keywords/list/), [Douyin hot video likes by province](https://dataxapi.com/apis/douyin/videos/like_provinces/list/), [Douyin posts in bulk](https://dataxapi.com/apis/douyin/videos/batch/get/), [Douyin creator profiles in bulk](https://dataxapi.com/apis/douyin/users/batch/get/), [Douyin user videos (backup)](https://dataxapi.com/apis/douyin/backup/users/videos/list/), [Douyin video search (backup)](https://dataxapi.com/apis/douyin/backup/videos/search/)

Douyin trend-index endpoints: [Douyin trend-index brand trends](https://dataxapi.com/apis/douyin/index/brands/history/), [Douyin trend-index brand comparison](https://dataxapi.com/apis/douyin/index/brands/metrics/), [Douyin trend-index creator top videos](https://dataxapi.com/apis/douyin/index/creators/videos/list/), [Douyin trend-index creator follower profile](https://dataxapi.com/apis/douyin/index/creators/audience/get/), [Douyin trend-index creator core metrics](https://dataxapi.com/apis/douyin/index/creators/metrics/), [Douyin trend-index keyword audience](https://dataxapi.com/apis/douyin/index/keywords/audience/get/), [Douyin trend-index keyword trends](https://dataxapi.com/apis/douyin/index/keywords/history/), [Douyin trend-index related keywords](https://dataxapi.com/apis/douyin/index/keywords/related/), [Douyin trend-index live hot topics](https://dataxapi.com/apis/douyin/index/trends/list/), [Douyin trend-index keyword hot videos](https://dataxapi.com/apis/douyin/index/videos/search/)

Douyin Xingtu endpoints: [Douyin Xingtu creator rate card](https://dataxapi.com/apis/douyin/xingtu/creators/rates/get/), [Douyin Xingtu creator search](https://dataxapi.com/apis/douyin/xingtu/creators/search/), [Douyin Xingtu creator profile](https://dataxapi.com/apis/douyin/xingtu/creators/get/), [Douyin Xingtu creator audience](https://dataxapi.com/apis/douyin/xingtu/creators/audience/get/), [Douyin Xingtu creator metrics](https://dataxapi.com/apis/douyin/xingtu/creators/metrics/), [Douyin Xingtu creator video performance](https://dataxapi.com/apis/douyin/xingtu/creators/videos/list/), [Douyin Xingtu creator content keywords](https://dataxapi.com/apis/douyin/xingtu/creators/keywords/get/), [Douyin Xingtu creator index scores](https://dataxapi.com/apis/douyin/xingtu/creators/scores/get/), [Douyin Xingtu creator content mix](https://dataxapi.com/apis/douyin/xingtu/creators/content_mix/get/), [Douyin Xingtu creator conversion](https://dataxapi.com/apis/douyin/xingtu/creators/conversion/get/), [Douyin Xingtu marketing calendar](https://dataxapi.com/apis/douyin/xingtu/campaigns/list/), [Douyin Xingtu video report: plays and completion rate](https://dataxapi.com/apis/douyin/xingtu/videos/get/), [Douyin Xingtu creator audience (backup)](https://dataxapi.com/apis/douyin/xingtu/backup/creators/audience/get/)

Related: [All Douyin endpoints](https://dataxapi.com/apis/douyin/), [E-commerce data](https://dataxapi.com/categories/commerce/), [The review object's fields](https://dataxapi.com/docs/objects/review/)

## Questions

### How much does the Douyin product reviews API cost?

$0.0250 per call. The most one call (one page) can cost is $0.0250. With limit, one request is at most 5 pages, $0.125.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

20 items a page. The page size is the platform's; with limit one request gets several pages, at most 5, each charged as one call ($0.025), so at most $0.125. For the next page pass page.next_cursor as cursor; a cursor is valid for 1 hour. page.has_more is false on the last page.

### What happens if the object does not exist?

A product that does not exist cannot be told from a product without reviews: both return an empty result, not a 404.

### How do I get only the bad reviews, or the latest?

filter=negative gives only the bad reviews; positive, neutral, with_media (with pictures or video) and with_followups (followed up later) likewise; sort=latest puts the newest first. They go together: filter=negative&sort=latest is the latest bad reviews, for watching for quality problems.

### Are there star ratings, follow-ups and the shop's replies?

In the full view (view=full), ext.sentiment is the platform's good, middling or bad, ext.followups what the buyer added later (with its time and pictures), ext.shop_reply the shop's reply and ext.helpful how many found it helpful. rating (1 to 5 stars) comes in some answers and not others; where it does not, meta.unavailable says so.

### How do I use it in ChatGPT or Claude?

Connect DataXAPI in your client settings, then ask in plain words, pasting the product's link: "Get the latest 60 bad reviews of this Douyin product with DataXAPI and sum up the three things buyers complain about most." The agent calls douyin.shop.products.reviews.list, $0.0250 a page.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/douyin/shop/products/reviews/list/)
