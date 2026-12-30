# Douyin product search API

Search the products of Douyin's shop by keyword, in the platform's order, most sold first, or by price either way: product ID, title, the price the card shows in yuan, main picture, shop ID, and whether the card is a plain product, one sold in a video or one sold in a live stream (with the video's or the room's ID). About 10 items a call, 30 at most; $0.0250 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/douyin/shop/products/search`
- ID: `douyin.shop.products.search`
- Also known as: douyin shop search, douyin ecommerce product search, douyin mall search, search douyin products
- Price: $0.0250 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: up to 30 a page, a page, with a cursor for the next
- Returns product, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=douyin.shop.products.search&params=%7B%22query%22%3A%22%E9%9C%B2%E8%90%A5%E6%A1%8C%22%7D)
- In Chinese: [抖音商品搜索 API](https://dataxapi.com/zh/apis/douyin/shop/products/search/)

## What you get

Figures, prices and dates recorded 2026-12-09 13:05 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Title of the product | 露营桌 便携装 |
| Current price | 5.9 CNY |

## Which video promotes this bag of cat food?

Search `douyin.shop.products.search` with `query=猫粮` (cat food) and `view=full`. List the product ID, title and displayed price of each card on the first page in order. On December 26, 2026, only card 7 of 10 included a video ID. Here are two cards with the creator’s name withheld.

Collect the distinct nonempty `ext.video_id` values. Send the first 20 as `ids` to `douyin.videos.batch.get` in one call. Match each returned video by `id` to its card before adding the creator and engagement. Leave those cells blank for missing or unmatched IDs. Skip the batch if no card has an ID for a video.

| Product card | Price | Video creator | Likes / comments / shares / saves |
| --- | --- | --- | --- |
| 佰萃金标 cat food | ¥29 |  |  |
| 蓝氏 baked cat food, 50 g × 4 | ¥9.90 | Creator A | 112 / 4 / 44 / 48 |

Content ideas only. A keyword match does not establish that a post promotes this product. One page each from `douyin.videos.search` and `xiaohongshu.notes.search` for the same term returned 7 videos and 16 notes. Keep these in a separate list, even when titles match.

DataXAPI charged $0.0665 for this example, with a maximum of $0.088 for one run as described. Product search costs $0.025. Batch details cost $0.00115 per distinct post returned, with a minimum charge of $0.0015 per batch. We paid that minimum for one video. A batch of 20 costs $0.023. Each content search costs $0.02.

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | Search terms, such as 露营桌 (camping table); the product words only, the order is sort's. Example: `露营桌`. |
| `sort` | text |  | relevance: the shop's own order (the default); most_sold: most sold first; lowest_price: cheapest first; highest_price: dearest first. Values: `relevance` (default), `most_sold`, `lowest_price`, `highest_price`. Example: `most_sold`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 10) pages, at most 10, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of product objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID; pass it unchanged to the endpoints that get the product and list its reviews. | `compact` | Yes |
| `url` | link | Link that opens the product. | `compact` | Yes |
| `title` | text | Title of the product. | `compact` | Yes |
| `description` | text | The text of the product's description. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `standard` | Not provided here |
| `price` | amount | Current price; the lowest one when its variants are priced differently. On this platform: The price the result card shows, in yuan: not necessarily the lowest variant's, it may differ from the price the product's page shows, and it is not necessarily what a buyer pays at checkout. | `compact` | Yes |
| `original_price` | amount | The price before the discount; null when there is none. | `standard` | Not provided here |
| `currency` | text | Currency of the prices, an ISO 4217 code. | `compact` | Yes |
| `images` | list of link | Addresses of the product's pictures. On this platform: The one main picture of the result card; the product's details have all of them. | `standard` | Yes |
| `rating` | number | Buyers' rating, out of 5. | `compact` | Not provided here |
| `metrics` | object | Product counts. | `compact` | Not provided here |
| `metrics.sold` | integer | Units sold. | `compact` | Not provided here |
| `metrics.reviews` | integer | Reviews. | `compact` | Not provided here |
| `shop` | object | The shop that sells it. | `compact` | Yes |
| `shop.id` | text | Shop ID. | `compact` | Yes |
| `shop.name` | text | Name of the shop. | `compact` | Not provided here |
| `ext.sku_id` | text | ID of the variant (SKU) the result card shows; not the product's ID, and not what the product endpoints take. | `full` | Yes |
| `ext.card_type` | text | Kind of result card: product, a plain product; video, sold in a video (see video_id); live, sold in a live stream (see live_room_id). Values: `product`, `video`, `live`. | `full` | Yes |
| `ext.video_id` | text | ID of the Douyin video a video card sells it in, as douyin.videos.get takes it; null on other cards. | `full` | Yes |
| `ext.live_room_id` | text | ID of the live room a live card sells it in; null on other cards. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 271 B, `standard` 494 B, `full` 592 B (measured on the response recorded 2026-12-09 13:05 UTC).

## Paging

About 10 items a page, 30 at most. The page size is the platform's; with `limit` one request gets several pages, at most 10, each charged as one call ($0.025), so at most $0.25.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 1 hour. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0250, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0250 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 10 pages: $0.25 at most; with `X-Max-Price`, only the pages it covers |

Prices as read 2026-12-30 06:16 UTC, under price book 196, in effect since 2026-12-29 21:33 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/douyin/shop/products/search" \
  --data-urlencode "query=露营桌" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.shop.products.search(query="露营桌")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.douyin.shop.products.search({ query: "露营桌" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call douyin.shop.products.search 'query=露营桌'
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

Add this to your MCP client, then ask your agent to call `douyin.shop.products.search`.

## Responses

### 200

From a response recorded 2026-12-09 13:05 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 4.4 KB in the standard view (2.7 KB compact, 5.2 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "bad988a0-6063-46f8-a50c-28a422238707",
  "data": {
    "items": [
      {
        "id": "7814198023922486987",
        "url": "https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=7814198023922486987",
        "title": "露营桌 便携装",
        "price": "5.9",
        "currency": "CNY",
        "images": [
          "https://p3-pc-sign.douyinpic.com/tos-cn-i-0813/7fb3d8556459aaca3dd8~tplv-dy-resize.jpeg"
        ],
        "shop": { "id": "7358200162018751693" }
      },
      // … 7 more
    ]
  },
  "page": {
    "next_cursor": "c1.gu4X9gmKn_UKGom2O2hWGOxCihdGgqliVP5vUwvE",
    "cursor_expires_at": "2026-12-09T14:05:27.000Z",
    "has_more": true,
    "returned": 8
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.shop.products.search",
    "result_status": "complete",
    "fetched_at": "2026-12-09T13:05:27.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "metrics": "capability",
      "shop.name": "capability"
    },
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
  "request_id": "71a3aa42-fc0b-4cd1-8fd4-4cccc57589f8",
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
  "request_id": "aceed8a3-1b8e-472f-b824-6632dad8797a",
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
  "request_id": "d9335aff-46f7-4983-b8f4-5057186878cb",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/douyin/shop/products/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `douyin.shop.products.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/douyin/shop/products/search.md and help me use the DataXAPI endpoint douyin.shop.products.search (Douyin product search).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdouyin%2Fshop%2Fproducts%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20douyin.shop.products.search%20%28Douyin%20product%20search%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdouyin%2Fshop%2Fproducts%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20douyin.shop.products.search%20%28Douyin%20product%20search%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

Douyin endpoints: [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/), [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/), [Douyin hot search board](https://dataxapi.com/apis/douyin/trends/list/), [Douyin user profile](https://dataxapi.com/apis/douyin/users/get/), [Douyin creator engagement and follower trends](https://dataxapi.com/apis/douyin/users/history/), [Douyin user search](https://dataxapi.com/apis/douyin/users/search/), [Douyin user videos](https://dataxapi.com/apis/douyin/users/videos/list/), [Douyin video comments](https://dataxapi.com/apis/douyin/videos/comments/list/), [Douyin video detail](https://dataxapi.com/apis/douyin/videos/get/), [Douyin video transcript (video to text)](https://dataxapi.com/apis/douyin/videos/transcript/get/), [Douyin video play count](https://dataxapi.com/apis/douyin/videos/metrics/), [Douyin related videos](https://dataxapi.com/apis/douyin/videos/related/), [Douyin video search](https://dataxapi.com/apis/douyin/videos/search/), [Douyin trending videos](https://dataxapi.com/apis/douyin/videos/trending/), [Douyin search suggestions](https://dataxapi.com/apis/douyin/keywords/related/), [Douyin live search](https://dataxapi.com/apis/douyin/lives/search/), [Douyin hashtag search](https://dataxapi.com/apis/douyin/hashtags/search/), [Douyin music search](https://dataxapi.com/apis/douyin/music/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/), [Douyin video downloader, no watermark](https://dataxapi.com/apis/douyin/videos/media/get/), [Douyin music detail](https://dataxapi.com/apis/douyin/music/get/), [Douyin live room status](https://dataxapi.com/apis/douyin/live/rooms/get/), [Douyin videos using a sound](https://dataxapi.com/apis/douyin/tracks/videos/list/), [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get/), [Douyin trending keyword history](https://dataxapi.com/apis/douyin/trends/history/list/), [Douyin hot video comment keywords](https://dataxapi.com/apis/douyin/videos/comment_keywords/list/), [Douyin hot video likes by province](https://dataxapi.com/apis/douyin/videos/like_provinces/list/), [Douyin posts in bulk](https://dataxapi.com/apis/douyin/videos/batch/get/), [Douyin creator profiles in bulk](https://dataxapi.com/apis/douyin/users/batch/get/), [Douyin user videos (backup)](https://dataxapi.com/apis/douyin/backup/users/videos/list/), [Douyin video search (backup)](https://dataxapi.com/apis/douyin/backup/videos/search/)

Douyin trend-index endpoints: [Douyin trend-index brand trends](https://dataxapi.com/apis/douyin/index/brands/history/), [Douyin trend-index brand comparison](https://dataxapi.com/apis/douyin/index/brands/metrics/), [Douyin trend-index creator top videos](https://dataxapi.com/apis/douyin/index/creators/videos/list/), [Douyin trend-index creator follower profile](https://dataxapi.com/apis/douyin/index/creators/audience/get/), [Douyin trend-index creator core metrics](https://dataxapi.com/apis/douyin/index/creators/metrics/), [Douyin trend-index keyword audience](https://dataxapi.com/apis/douyin/index/keywords/audience/get/), [Douyin trend-index keyword trends](https://dataxapi.com/apis/douyin/index/keywords/history/), [Douyin trend-index related keywords](https://dataxapi.com/apis/douyin/index/keywords/related/), [Douyin trend-index live hot topics](https://dataxapi.com/apis/douyin/index/trends/list/), [Douyin trend-index keyword hot videos](https://dataxapi.com/apis/douyin/index/videos/search/)

Douyin Xingtu endpoints: [Douyin Xingtu creator rate card](https://dataxapi.com/apis/douyin/xingtu/creators/rates/get/), [Douyin Xingtu creator search](https://dataxapi.com/apis/douyin/xingtu/creators/search/), [Douyin Xingtu creator profile](https://dataxapi.com/apis/douyin/xingtu/creators/get/), [Douyin Xingtu creator audience](https://dataxapi.com/apis/douyin/xingtu/creators/audience/get/), [Douyin Xingtu creator metrics](https://dataxapi.com/apis/douyin/xingtu/creators/metrics/), [Douyin Xingtu creator video performance](https://dataxapi.com/apis/douyin/xingtu/creators/videos/list/), [Douyin Xingtu creator content keywords](https://dataxapi.com/apis/douyin/xingtu/creators/keywords/get/), [Douyin Xingtu creator index scores](https://dataxapi.com/apis/douyin/xingtu/creators/scores/get/), [Douyin Xingtu creator content mix](https://dataxapi.com/apis/douyin/xingtu/creators/content_mix/get/), [Douyin Xingtu creator conversion](https://dataxapi.com/apis/douyin/xingtu/creators/conversion/get/), [Douyin Xingtu marketing calendar](https://dataxapi.com/apis/douyin/xingtu/campaigns/list/), [Douyin Xingtu video report: plays and completion rate](https://dataxapi.com/apis/douyin/xingtu/videos/get/), [Douyin Xingtu creator audience (backup)](https://dataxapi.com/apis/douyin/xingtu/backup/creators/audience/get/)

Related: [All Douyin endpoints](https://dataxapi.com/apis/douyin/), [E-commerce data](https://dataxapi.com/categories/commerce/), [The product object's fields](https://dataxapi.com/docs/objects/product/)

## Questions

### How much does the Douyin product search API cost?

$0.0250 per call. The most one call (one page) can cost is $0.0250. With limit, one request is at most 10 pages, $0.25.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

About 10 items a page, 30 at most. The page size is the platform's; with limit one request gets several pages, at most 10, each charged as one call ($0.025), so at most $0.25. For the next page pass page.next_cursor as cursor; a cursor is valid for 1 hour. page.has_more is false on the last page.

### How do I get units sold, review count and the shop's name from a search?

A search card gives the product's ID, title, the card's price, one main picture and the shop's ID; the full view (view=full) adds the variant (SKU) the card shows and the kind of card. Units sold, review count, the shop's name, the price before discount, every picture and the variants come from douyin.shop.products.get with the same id, charged as a call of that endpoint; a field an answer lacks is named in that answer's meta.unavailable.

### Why does the card's price differ from the product page's?

The card shows the card's own price; the product's page shows the page's price after discount, and the two can differ. For one 500 ml insulated cup recorded on 2026-12-09, the card in a most-sold search said ¥8.9 and the product's page ¥14.9 (¥19.9 before discount); for a straw cup both said ¥23.9. To compare prices, keep the card's price and the page's apart; the page's comes from douyin.shop.products.get.

### How do I tell products sold in videos or live streams?

In the full view (view=full), ext.card_type names the card: product, video (sold in a video) or live (sold in a live stream). A video card's ext.video_id is the Douyin video's ID, which douyin.videos.get takes as it is, for its views, likes and author.

### How do I pick products by sales or price?

sort=most_sold puts the most sold first, lowest_price and highest_price sort by price either way, and left out it is the shop's own order. Keep query and sort the same while paging; for another order, search again from the first page.

### How do I use it in ChatGPT or Claude?

Connect DataXAPI in your client settings, then ask in plain words: "Search Douyin's shop for 露营桌 (camping tables) with DataXAPI, most sold first, and list the first 20 products with title, price and whether each is sold in a video." The agent calls douyin.shop.products.search, $0.0250 a page.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/douyin/shop/products/search/)
