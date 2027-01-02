# Alibaba.com product details API

Get volume pricing or SKU options, MOQ, origin, lead times and media by Alibaba.com ID or URL, from $0.0020 per call with no charge for failures.

- Endpoint: `GET https://api.dataxapi.com/v1/alibaba/products/get`
- ID: `alibaba.products.get`
- Also known as: Alibaba.com product details API
- Price: $0.0020 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one alibaba.com offer object
- Returns alibaba.com offer, a preview structure that may still change
- Need the product ID? [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/) → `id` · $0.0040 for one call each
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=alibaba.products.get&params=%7B%22id%22%3A%221601941396350%22%7D)
- In Chinese: [阿里巴巴国际站商品详情 API](https://dataxapi.com/zh/apis/alibaba/products/get/)

## What you get

The first 8 rows of a response recorded 2026-12-29 18:49 UTC.

| Field | Value |
| --- | --- |
| price | 0.35 |
| currency | USD |
| price_type | tiered |
| price_min | 0.35 |
| price_max | 0.85 |
| minimum_order | 11 |
| unit | piece |
| ship_from | CN |

## Check the pricing model first

An Alibaba.com search ID and its URL both resolved to offer 1601941396350. The 11–49 tier was USD 0.85 per piece. With by_sku, compare options and the displayed price range. Destination shipping is separate.

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | give exactly one of `id`, `url` | Alibaba.com product ID. Example: `1601941396350`. |
| `url` | text | give exactly one of `id`, `url` | Link to the object, instead of its ID. Example: `https://www.alibaba.com/product-detail/Natural-Bamboo-Drinking-Mug-Ecofriendly-Handmade_1601941396350.html`. Full link: `https://www.alibaba.com/product-detail/Natural-Bamboo-Drinking-Mug-Ecofriendly-Handmade_1601941396350.html`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one alibaba.com offer object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | Product ID. | `compact` | Yes |
| `title` | text | Product title. | `compact` | Yes |
| `url` | link | Product URL. | `compact` | Yes |
| `price` | amount | Unit price. | `compact` | Yes |
| `currency` | text | Currency. | `compact` | Yes |
| `images` | list of link | Product images. | `compact` | Yes |
| `price_type` | text | Pricing model, tiered or by_sku. Values: `tiered`, `by_sku`. | `compact` | Yes |
| `price_min` | amount | Lowest unit price. | `compact` | Yes |
| `price_max` | amount | Highest unit price. | `compact` | Yes |
| `price_tiers` | list of object | Volume pricing. | `compact` | Yes |
| `price_tiers[].min_quantity` | integer | Lower quantity. | `compact` | Yes |
| `price_tiers[].max_quantity` | integer | Upper quantity. | `compact` | Yes |
| `price_tiers[].price` | amount | Unit price. | `compact` | Yes |
| `skus` | list of object | SKU options. | `compact` | Yes |
| `skus[].sku_id` | text | SKU ID. | `compact` | Yes |
| `skus[].options` | list of text | Options and values. | `compact` | Yes |
| `minimum_order` | integer | Minimum order quantity. | `compact` | Yes |
| `unit` | text | Unit. | `compact` | Yes |
| `ship_from` | text | Dispatch country code. | `compact` | Yes |
| `lead_times` | list of object | Lead times by quantity. | `compact` | Yes |
| `lead_times[].min_quantity` | integer | Lower quantity. | `compact` | Yes |
| `lead_times[].max_quantity` | integer | Upper quantity. | `compact` | Yes |
| `lead_times[].days` | integer | Days to dispatch. | `compact` | Yes |
| `video` | link | Video URL. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 1.1 KB, `standard` 1.1 KB, `full` 1.1 KB (measured on the response recorded 2026-12-29 18:49 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0020, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0020 (send `X-Max-Price` to refuse anything above your own limit) |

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
curl -G "https://api.dataxapi.com/v1/alibaba/products/get" \
  --data-urlencode "id=1601941396350" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.alibaba.products.get(id="1601941396350")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.alibaba.products.get({ id: "1601941396350" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call alibaba.products.get id=1601941396350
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

Add this to your MCP client, then ask your agent to call `alibaba.products.get`.

## Responses

### 200

From a response recorded 2026-12-29 18:49 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 1.4 KB in the standard view (1.4 KB compact, 1.4 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "7af39fe8-b40d-420f-bfd1-b3f2e7ddb517",
  "data": {
    "item": {
      "id": "1942685320829262",
      "title": "Weekend hiking: a beginner's guide in 8 minutes",
      "url": "https://www.dataxapi.com/examples/1942685320829262",
      "price": "0.35",
      "currency": "USD",
      "images": [
        "https://images.dataxapi.com/examples/7a660389b0e75435.jpg",
        "https://images.dataxapi.com/examples/f7045fa110b5e027.jpg",
        // … 3 more
      ],
      "price_type": "tiered",
      "price_min": "0.35",
      "price_max": "0.85",
      "price_tiers": [
        { "min_quantity": 11, "max_quantity": 49, "price": "0.85" },
        { "min_quantity": 50, "max_quantity": 99, "price": "0.75" },
        // … 2 more
      ],
      "skus": [
        {
          "sku_id": "110776510408",
          "options": ["Color: Brown"]
        }
      ],
      "minimum_order": 11,
      "unit": "piece",
      "ship_from": "CN",
      "lead_times": [
        { "min_quantity": 1, "max_quantity": 1000, "days": 7 }
      ],
      "video": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba.products.get",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:27.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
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
  "request_id": "9f1b0567-d8ec-488b-bdc6-3308edac64d1",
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
  "request_id": "b5bdf7d0-c56c-4d98-abf5-6f64ddfe5916",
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
  "request_id": "3caa3752-3bfa-45ac-bb74-24bc953853ec",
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
  "request_id": "7cea1724-deb8-4375-845a-52d7385112d3",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/alibaba/products/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `alibaba.products.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/alibaba/products/get.md and help me use the DataXAPI endpoint alibaba.products.get (Alibaba.com product details).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Falibaba%2Fproducts%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20alibaba.products.get%20%28Alibaba.com%20product%20details%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Falibaba%2Fproducts%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20alibaba.products.get%20%28Alibaba.com%20product%20details%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More E-commerce data on other platforms: [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list/), [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/), [Xiaohongshu product reviews](https://dataxapi.com/apis/xiaohongshu/shop/products/reviews/list/), [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/), [Google Maps place search](https://dataxapi.com/apis/google_maps/places/search/), [Google Maps place details](https://dataxapi.com/apis/google_maps/places/get/), [Google Maps place reviews](https://dataxapi.com/apis/google_maps/places/reviews/list/), [Google Maps nearby search](https://dataxapi.com/apis/google_maps/places/nearby/search/), [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get/), [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search/), [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list/), [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/), [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get/), [AliExpress product reviews](https://dataxapi.com/apis/aliexpress/products/reviews/list/), [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search/), [Amazon product details](https://dataxapi.com/apis/amazon/products/get/), [Amazon seller offers](https://dataxapi.com/apis/amazon/products/offers/list/), [Amazon product reviews](https://dataxapi.com/apis/amazon/products/reviews/list/), [Amazon product search](https://dataxapi.com/apis/amazon/products/search/), [Amazon stock level](https://dataxapi.com/apis/amazon/products/stock/get/), [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending/), [eBay product search](https://dataxapi.com/apis/ebay/products/search/), [eBay sold listings](https://dataxapi.com/apis/ebay/sold/list/)

Alibaba.com endpoints: [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/), [Alibaba.com product details](https://dataxapi.com/apis/alibaba/products/get/)

How-to guides and answers: [How do I match a 1688 factory profile to its live product catalog?](https://dataxapi.com/answers/1688-factory-profile-catalog-match/)

Related: [E-commerce data](https://dataxapi.com/categories/commerce/), [The alibaba.com offer object's fields](https://dataxapi.com/docs/objects/export_offer/)

## Questions

### How much does the Alibaba.com product details API cost?

$0.0020 per call. The most one call can cost is $0.0020.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/alibaba/products/get/)
