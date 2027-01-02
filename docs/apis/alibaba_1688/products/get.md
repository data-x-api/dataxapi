# 1688 product details API

Look up a 1688 offer by ID or link: price, images, seller and units sold, and with view=full the minimum order, each variant's price and stock, ship-from and shipping fee. One object a call; $0.0050 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/alibaba_1688/products/get`
- ID: `alibaba_1688.products.get`
- Also known as: 1688 offer detail, 1688 product ID, 1688 price
- Price: $0.0050 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one product object
- Returns product, a preview structure that may still change
- Need the product ID? [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/) → `id` · $0.0070 for one call each
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=alibaba_1688.products.get&params=%7B%22id%22%3A%22802770001495%22%2C%22view%22%3A%22full%22%7D)
- In Chinese: [1688 商品详情 API](https://dataxapi.com/zh/apis/alibaba_1688/products/get/)

## What you get

The first 8 rows of a response recorded 2026-12-17 21:30 UTC.

| Field | Value |
| --- | --- |
| price | 0.55 |
| images | 9 |
| metrics.sold | 72,971 |
| ext.minimum_order | 1 |
| ext.price_max | 10 |
| ext.shipping_fee | 1 |
| ext.variants | 13 |
| ext.variants[].price | 1.05 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | give exactly one of `id`, `url` | 1688 offer ID. Example: `802770001495`. |
| `url` | text | give exactly one of `id`, `url` | Link to the object, instead of its ID. Example: `https://detail.1688.com/offer/802770001495.html`. Full link: `https://detail.1688.com/offer/802770001495.html`. |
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
| `price` | amount | Current price; the lowest one when its variants are priced differently. | `compact` | Yes |
| `original_price` | amount | The price before the discount; null when there is none. | `standard` | Not provided here |
| `currency` | text | Currency of the prices, an ISO 4217 code. | `compact` | Yes |
| `images` | list of link | Addresses of the product's pictures. | `standard` | Yes |
| `rating` | number | Buyers' rating, out of 5. | `compact` | Not provided here |
| `metrics` | object | Product counts. | `compact` | Yes |
| `metrics.sold` | integer | Units sold. | `compact` | Yes |
| `metrics.reviews` | integer | Reviews. | `compact` | Not provided here |
| `shop` | object | The shop that sells it. | `compact` | Yes |
| `shop.id` | text | Shop ID. | `compact` | Not provided here |
| `shop.name` | text | Name of the shop. | `compact` | Yes |
| `ext.minimum_order` | integer | Minimum order quantity. | `full` | Yes |
| `ext.order_unit` | text | Unit of the order quantity. | `full` | Yes |
| `ext.price_max` | amount | Highest listed price in CNY. | `full` | Yes |
| `ext.shipping_fee` | amount | Shipping shown on the product page, in CNY. | `full` | Yes |
| `ext.ship_from` | text | Shipping origin. | `full` | Yes |
| `ext.variants` | list of object | Variants. | `full` | Yes |
| `ext.variants[].id` | text | Variant ID. | `full` | Yes |
| `ext.variants[].name` | text | Variant name. | `full` | Yes |
| `ext.variants[].price` | amount | Unit price in CNY. | `full` | Yes |
| `ext.variants[].stock` | integer | Stock. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 285 B, `standard` 1.1 KB, `full` 2.3 KB (measured on the response recorded 2026-12-17 21:30 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0050, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0050 (send `X-Max-Price` to refuse anything above your own limit) |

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
curl -G "https://api.dataxapi.com/v1/alibaba_1688/products/get" \
  --data-urlencode "id=802770001495" \
  --data-urlencode "view=full" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.alibaba_1688.products.get(id="802770001495", view="full")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.alibaba_1688.products.get({ id: "802770001495", view: "full" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call alibaba_1688.products.get id=802770001495 view=full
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

Add this to your MCP client, then ask your agent to call `alibaba_1688.products.get`.

## Responses

### 200

From a response recorded 2026-12-17 21:30 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 1.5 KB in the standard view (740 B compact, 2.8 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "57534512-eba5-4b70-b695-5158b8ff5278",
  "data": {
    "item": {
      "id": "1272411125464423",
      "url": "https://www.dataxapi.com/examples/1272411125464423",
      "title": "轻量双人露营帐篷",
      "price": "0.55",
      "currency": "CNY",
      "images": [
        "https://images.dataxapi.com/examples/a1c36fddeca37426.jpg",
        "https://images.dataxapi.com/examples/1d77a2908f064fd9.jpg",
        // … 7 more
      ],
      "metrics": { "sold": 72971 },
      "shop": { "name": "轻山户外旗舰店" },
      "ext": {
        "minimum_order": 1,
        "order_unit": "件",
        "price_max": "10",
        "ship_from": "浙江省金华市",
        "shipping_fee": "1",
        "variants": [
          {
            "id": "1120863296220734",
            "name": "小号",
            "price": "1.05",
            "stock": 962137
          },
          {
            "id": "1576098928094846",
            "name": "大号",
            "price": "2.05",
            "stock": 977277
          },
          // … 11 more
        ]
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.products.get",
    "result_status": "complete",
    "fetched_at": "2026-12-17T21:30:48.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop.id": "capability",
      "metrics.reviews": "capability"
    },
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
  "request_id": "6fb4798a-4d51-4e01-a193-3fa159397c06",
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
  "request_id": "b8722280-0100-4c76-a82a-da90160377a0",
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

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "fafa6ee4-b611-4c6f-9c6b-684827e74d9a",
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
  "request_id": "2b9e9200-ff57-4b10-bfff-477d1f68804a",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/alibaba_1688/products/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `alibaba_1688.products.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/alibaba_1688/products/get.md and help me use the DataXAPI endpoint alibaba_1688.products.get (1688 product details).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Falibaba_1688%2Fproducts%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20alibaba_1688.products.get%20%281688%20product%20details%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Falibaba_1688%2Fproducts%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20alibaba_1688.products.get%20%281688%20product%20details%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

The same thing on other platforms: [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/), [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get/), [Amazon product details](https://dataxapi.com/apis/amazon/products/get/), [Dewu (POIZON) product price](https://dataxapi.com/apis/dewu/products/get/), [Xianyu listing details](https://dataxapi.com/apis/xianyu/products/get/), [Etsy listing details](https://dataxapi.com/apis/etsy/products/get/), [JD.com product details](https://dataxapi.com/apis/jd/products/get/), [Temu product details](https://dataxapi.com/apis/temu/products/get/)

More E-commerce data on other platforms: [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/), [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search/), [Amazon product search](https://dataxapi.com/apis/amazon/products/search/), [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending/), [eBay product search](https://dataxapi.com/apis/ebay/products/search/), [eBay sold listings](https://dataxapi.com/apis/ebay/sold/list/), [Etsy product search](https://dataxapi.com/apis/etsy/products/search/), [JD.com product search](https://dataxapi.com/apis/jd/products/search/), [Kuaishou shop best sellers](https://dataxapi.com/apis/kuaishou/shop/products/trending/), [Shopee product search](https://dataxapi.com/apis/shopee/products/search/)

1688 endpoints: [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get/), [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search/), [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list/), [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/), [1688 source factory search](https://dataxapi.com/apis/alibaba_1688/factories/search/), [1688 factory profile](https://dataxapi.com/apis/alibaba_1688/factories/get/), [1688 factory product list](https://dataxapi.com/apis/alibaba_1688/factories/products/list/)

How-to guides and answers: [How to source on 1688 and check what it sells for on Amazon](https://dataxapi.com/guides/source-on-1688-and-check-amazon-prices/), [Turn a product link into a listing image and a 9:16 video](https://dataxapi.com/guides/product-link-to-vertical-video/), [Competitor price monitoring API: what a month costs](https://dataxapi.com/answers/competitor-price-monitoring-api/), [1688 image search API: find a seller from a photo](https://dataxapi.com/answers/1688-image-search-api/), [Taobao, JD.com, 1688, Xianyu data API for non-sellers](https://dataxapi.com/answers/taobao-jd-1688-xianyu-product-data-api/), [How do I match a 1688 factory profile to its live product catalog?](https://dataxapi.com/answers/1688-factory-profile-catalog-match/)

Related: [All 1688 endpoints](https://dataxapi.com/apis/alibaba_1688/), [E-commerce data](https://dataxapi.com/categories/commerce/), [The same thing on 2 platforms, side by side](https://dataxapi.com/roles/products-get/), [The product object's fields](https://dataxapi.com/docs/objects/product/)

## Questions

### How much does the 1688 product details API cost?

$0.0050 per call. The most one call can cost is $0.0050.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/alibaba_1688/products/get/)
