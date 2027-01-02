# Douyin product detail API

Get a product of Douyin's shop by its ID or link: title, current and original price in yuan, units sold, review count, main and detail pictures, shop, variant options, product properties, buyer protections, shipping and where it ships from. One object a call; $0.0250 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/douyin/shop/products/get`
- ID: `douyin.shop.products.get`
- Also known as: douyin shop product detail, douyin ecommerce product, douyin product price, douyin mall product
- Price: $0.0250 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one product object
- Returns product, a preview structure that may still change
- Need the product ID? [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/) → `id` · $0.0500 for one call each
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=douyin.shop.products.get&params=%7B%22id%22%3A%223844860747389731062%22%7D)
- In Chinese: [抖音商品详情 API](https://dataxapi.com/zh/apis/douyin/shop/products/get/)

## What you get

The first 4 rows of a response recorded 2026-12-09 13:06 UTC.

| Field | Value |
| --- | --- |
| price | 14.9 |
| original_price | 19.9 |
| metrics.sold | 697,000 |
| metrics.reviews | 60,000 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | give exactly one of `id`, `url` | Product ID, a string of about 19 digits: the id a product search gives, or the digits after id= in the product's link. With only a link, give it as url. Example: `3844860747389731062`. |
| `url` | text | give exactly one of `id`, `url` | Link to the product, pasted as it is: the product page's web link https://haohuo.jinritemai.com/…?id=…, or a whole share text with that link in it. Example: `https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=3844860747389731062`. Full link: `https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=3844860747389731062`. Share text with a link inside: `【抖音商城】示例商品 https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=3844860747389731062 复制链接打开抖音`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one product object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | ID; pass it unchanged to the endpoints that get the product and list its reviews. | `compact` | Yes |
| `url` | link | Link that opens the product. | `compact` | Yes |
| `title` | text | Title of the product. | `compact` | Yes |
| `description` | text | The text of the product's description. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `standard` | Not provided here |
| `price` | amount | Current price; the lowest one when its variants are priced differently. On this platform: The price after discount the product's page shows, the lowest variant's; not necessarily what a buyer pays at checkout. | `compact` | Yes |
| `original_price` | amount | The price before the discount; null when there is none. On this platform: The price before the discount; null where the page shows none. | `standard` | Yes |
| `currency` | text | Currency of the prices, an ISO 4217 code. | `compact` | Yes |
| `images` | list of link | Addresses of the product's pictures. On this platform: The main pictures at the top of the product's page. | `standard` | Yes |
| `rating` | number | Buyers' rating, out of 5. | `compact` | Not provided here |
| `metrics` | object | Product counts. | `compact` | Yes |
| `metrics.sold` | integer | Units sold. On this platform: Units sold as the product's page shows them; a figure in 万 (ten thousands) is approximate (see approximate). | `compact` | Yes |
| `metrics.reviews` | integer | Reviews. On this platform: Reviews as the product's page counts them; one shown with + is a lower bound (see approximate). | `compact` | Yes |
| `shop` | object | The shop that sells it. | `compact` | Yes |
| `shop.id` | text | Shop ID. | `compact` | Yes |
| `shop.name` | text | Name of the shop. | `compact` | Yes |
| `ext.detail_images` | list of link | The long pictures of the product's description (the seller's description is all pictures). | `full` | Yes |
| `ext.assurances` | list of text | The buyer protections the product's page lists, in the platform's words (return-shipping insurance, seven-day returns and the like); an empty list says none came back, not that there are none. | `full` | Yes |
| `ext.shipping_shown` | text | The shipping charge as the product's page shows it, in the platform's words (免运费, free shipping); null where none is shown. | `full` | Yes |
| `ext.dispatch_shown` | text | When it ships or arrives, as the product's page says, in the platform's words: some say within how many days it ships, some the day it is expected to arrive; read the words to tell which; null where none is shown. | `full` | Yes |
| `ext.ships_from` | text | Where it ships from, as the product's page says, usually a province and city, not an exact address; null where none is shown. | `full` | Yes |
| `ext.variants` | list of object | The variant groups and the options of each, in the order of the product's page, such as colour and size. | `full` | Yes |
| `ext.variants[].name` | text | Name of the group, such as 颜色 (colour). | `full` | Yes |
| `ext.variants[].options` | list of text | The group's options, in the platform's words. | `full` | Yes |
| `ext.properties` | list of object | The product's properties (its specification table), such as brand and material; a value may be cut short by the platform. | `full` | Yes |
| `ext.properties[].name` | text | Name of the property. | `full` | Yes |
| `ext.properties[].value` | text | Its value, in the platform's words. | `full` | Yes |
| `ext.positive_rate` | number | Share of good reviews, 0 to 1 (0.904 is 90.4%); null where the platform shows none, which is not 0. | `full` | Yes |
| `ext.on_sale` | yes/no | Whether it was on sale when fetched; not that every variant is in stock. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 454 B, `standard` 1.4 KB, `full` 5.1 KB (measured on the response recorded 2026-12-09 13:06 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0250, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0250 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2027-01-02 06:34 UTC, under price book 202, in effect since 2027-01-01 17:10 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/douyin/shop/products/get" \
  --data-urlencode "id=3844860747389731062" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.shop.products.get(id="3844860747389731062")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.douyin.shop.products.get({ id: "3844860747389731062" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call douyin.shop.products.get id=3844860747389731062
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

Add this to your MCP client, then ask your agent to call `douyin.shop.products.get`.

## Responses

### 200

From a response recorded 2026-12-09 13:06 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 1.8 KB in the standard view (824 B compact, 5.5 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "f2757cd8-5ba0-4dfe-bb70-fd55c15e4408",
  "data": {
    "item": {
      "id": "7726083910328699526",
      "url": "https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=7726083910328699526",
      "title": "折叠露营椅",
      "price": "14.9",
      "original_price": "19.9",
      "currency": "CNY",
      "images": [
        "https://p3-pc-sign.douyinpic.com/tos-cn-i-0813/b8c9e98aec9dd25c99ab~tplv-dy-resize.jpeg",
        "https://p3-pc-sign.douyinpic.com/tos-cn-i-0813/69bace47c8b4dbd5a9bf~tplv-dy-resize.jpeg",
        // … 4 more
      ],
      "metrics": { "sold": 697000, "reviews": 60000 },
      "shop": { "id": "7678660659850524409", "name": "轻山户外旗舰店" },
      "approximate": [
        { "field": "metrics.sold", "kind": "approximate" },
        { "field": "metrics.reviews", "kind": "lower_bound" }
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "douyin.shop.products.get",
    "result_status": "complete",
    "fetched_at": "2026-12-09T13:06:23.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "description": "capability", "rating": "capability" },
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
  "request_id": "dbd959f1-03ba-4c5f-a9ca-3397df2b461f",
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
  "request_id": "4ecd9f86-ad59-4b52-8071-4d665b8d1d8c",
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

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "733bc0d8-8e33-44c7-a71f-b533d950338d",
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
  "request_id": "0b247195-0a0c-4340-b5e6-e1db080b9ed9",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/douyin/shop/products/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `douyin.shop.products.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/douyin/shop/products/get.md and help me use the DataXAPI endpoint douyin.shop.products.get (Douyin product detail).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdouyin%2Fshop%2Fproducts%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20douyin.shop.products.get%20%28Douyin%20product%20detail%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fdouyin%2Fshop%2Fproducts%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20douyin.shop.products.get%20%28Douyin%20product%20detail%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

Douyin endpoints: [Douyin comment replies](https://dataxapi.com/apis/douyin/comments/replies/list/), [Douyin hashtag videos](https://dataxapi.com/apis/douyin/hashtags/videos/list/), [Douyin hot search board](https://dataxapi.com/apis/douyin/trends/list/), [Douyin user profile](https://dataxapi.com/apis/douyin/users/get/), [Douyin creator engagement and follower trends](https://dataxapi.com/apis/douyin/users/history/), [Douyin user search](https://dataxapi.com/apis/douyin/users/search/), [Douyin user videos](https://dataxapi.com/apis/douyin/users/videos/list/), [Douyin video comments](https://dataxapi.com/apis/douyin/videos/comments/list/), [Douyin video detail](https://dataxapi.com/apis/douyin/videos/get/), [Douyin video transcript (video to text)](https://dataxapi.com/apis/douyin/videos/transcript/get/), [Douyin video play count](https://dataxapi.com/apis/douyin/videos/metrics/), [Douyin related videos](https://dataxapi.com/apis/douyin/videos/related/), [Douyin video search](https://dataxapi.com/apis/douyin/videos/search/), [Douyin trending videos](https://dataxapi.com/apis/douyin/videos/trending/), [Douyin search suggestions](https://dataxapi.com/apis/douyin/keywords/related/), [Douyin live search](https://dataxapi.com/apis/douyin/lives/search/), [Douyin hashtag search](https://dataxapi.com/apis/douyin/hashtags/search/), [Douyin music search](https://dataxapi.com/apis/douyin/music/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/), [Douyin video downloader, no watermark](https://dataxapi.com/apis/douyin/videos/media/get/), [Douyin music detail](https://dataxapi.com/apis/douyin/music/get/), [Douyin live room status](https://dataxapi.com/apis/douyin/live/rooms/get/), [Douyin videos using a sound](https://dataxapi.com/apis/douyin/tracks/videos/list/), [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get/), [Douyin trending keyword history](https://dataxapi.com/apis/douyin/trends/history/list/), [Douyin hot video comment keywords](https://dataxapi.com/apis/douyin/videos/comment_keywords/list/), [Douyin hot video likes by province](https://dataxapi.com/apis/douyin/videos/like_provinces/list/), [Douyin posts in bulk](https://dataxapi.com/apis/douyin/videos/batch/get/), [Douyin creator profiles in bulk](https://dataxapi.com/apis/douyin/users/batch/get/), [Douyin user videos (backup)](https://dataxapi.com/apis/douyin/backup/users/videos/list/), [Douyin video search (backup)](https://dataxapi.com/apis/douyin/backup/videos/search/)

Douyin trend-index endpoints: [Douyin trend-index brand trends](https://dataxapi.com/apis/douyin/index/brands/history/), [Douyin trend-index brand comparison](https://dataxapi.com/apis/douyin/index/brands/metrics/), [Douyin trend-index creator top videos](https://dataxapi.com/apis/douyin/index/creators/videos/list/), [Douyin trend-index creator follower profile](https://dataxapi.com/apis/douyin/index/creators/audience/get/), [Douyin trend-index creator core metrics](https://dataxapi.com/apis/douyin/index/creators/metrics/), [Douyin trend-index keyword audience](https://dataxapi.com/apis/douyin/index/keywords/audience/get/), [Douyin trend-index keyword trends](https://dataxapi.com/apis/douyin/index/keywords/history/), [Douyin trend-index related keywords](https://dataxapi.com/apis/douyin/index/keywords/related/), [Douyin trend-index live hot topics](https://dataxapi.com/apis/douyin/index/trends/list/), [Douyin trend-index keyword hot videos](https://dataxapi.com/apis/douyin/index/videos/search/)

Douyin Xingtu endpoints: [Douyin Xingtu creator rate card](https://dataxapi.com/apis/douyin/xingtu/creators/rates/get/), [Douyin Xingtu creator search](https://dataxapi.com/apis/douyin/xingtu/creators/search/), [Douyin Xingtu creator profile](https://dataxapi.com/apis/douyin/xingtu/creators/get/), [Douyin Xingtu creator audience](https://dataxapi.com/apis/douyin/xingtu/creators/audience/get/), [Douyin Xingtu creator metrics](https://dataxapi.com/apis/douyin/xingtu/creators/metrics/), [Douyin Xingtu creator video performance](https://dataxapi.com/apis/douyin/xingtu/creators/videos/list/), [Douyin Xingtu creator content keywords](https://dataxapi.com/apis/douyin/xingtu/creators/keywords/get/), [Douyin Xingtu creator index scores](https://dataxapi.com/apis/douyin/xingtu/creators/scores/get/), [Douyin Xingtu creator content mix](https://dataxapi.com/apis/douyin/xingtu/creators/content_mix/get/), [Douyin Xingtu creator conversion](https://dataxapi.com/apis/douyin/xingtu/creators/conversion/get/), [Douyin Xingtu marketing calendar](https://dataxapi.com/apis/douyin/xingtu/campaigns/list/), [Douyin Xingtu video report: plays and completion rate](https://dataxapi.com/apis/douyin/xingtu/videos/get/), [Douyin Xingtu creator audience (backup)](https://dataxapi.com/apis/douyin/xingtu/backup/creators/audience/get/)

Related: [All Douyin endpoints](https://dataxapi.com/apis/douyin/), [E-commerce data](https://dataxapi.com/categories/commerce/), [The product object's fields](https://dataxapi.com/docs/objects/product/)

## Questions

### How much does the Douyin product detail API cost?

$0.0250 per call. The most one call can cost is $0.0250.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

### Is price what a buyer pays?

Not necessarily. price is the price after discount the product's page shows, the lowest variant's; original_price is the price before it, null where the page shows no discount. Coupons stacked at checkout and shipping are not in it; for shipping see ext.shipping_shown in the full view (the platform's words, such as 免运费, free shipping).

### Is the count of units sold exact?

It is the figure the product's page shows. Where the page words it in ten thousands (已售 91.7万, 917,000 sold), metrics.sold is 917000 and the item's approximate marks metrics.sold as approximate; a review count shown as 7.8万+ is a lower bound, marked lower_bound. A figure the page shows exactly is not in approximate.

### I only have the product's link. What do I pass?

Pass it as url, as it is: the product page's web link (haohuo.jinritemai.com, with id= in it) or a whole share text with that link in it. The digits after id= are the product's ID, which id takes as well.

### Where are the variants, the specification table and the description pictures?

In ext, in the full view (view=full): ext.variants gives the variant groups and their options (colour, capacity), ext.properties the specification table (names and values), ext.detail_images the long pictures of the description, ext.assurances the buyer protections (return-shipping insurance, seven-day returns and the like). All three views cost the same.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/douyin/shop/products/get/)
