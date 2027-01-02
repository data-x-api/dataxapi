# 1688 search by image API

Find similar offers on 1688 from the link of a product photo: the 5 closest, with price, seller and offer ID, and with view=full the minimum order when available. Up to 5 items a call; $0.0150 per call. Errors and timeouts are not charged.

- Endpoint: `POST https://api.dataxapi.com/v1/alibaba_1688/products/image/search`
- ID: `alibaba_1688.products.image.search`
- Also known as: 1688 image URL, 1688 visual product search
- Price: $0.0150 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 5 a page, everything in one answer, no paging
- Returns product, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=alibaba_1688.products.image.search&params=%7B%22image_url%22%3A%22https%3A%2F%2Fcbu01.alicdn.com%2FO1CN01omgviU2NfvzOUp1cM_%21%212212292019991-0-cib.jpg%22%7D)
- In Chinese: [1688 以图搜货 API](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search/)

## What you get

Figures, prices and dates recorded 2026-12-23 08:31 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Title of the product | 速干运动 T 恤 |
| Current price | 12 CNY |
| Name of the shop | 轻山户外旗舰店 |

## Parameters

### POST order parameters (JSON body)

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `image_url` | text | Yes | Public HTTPS URL of one image. Example: `https://cbu01.alicdn.com/O1CN01omgviU2NfvzOUp1cM_!!2212292019991-0-cib.jpg`. |

Every request to this endpoint is a POST, with its parameters in the JSON body.

### GET result parameters (query string)

Use these parameters only when reading the result. Omit them from the POST body.

`GET /v1/calls/{request_id}/result?view=full`

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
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
| `price` | amount | Current price; the lowest one when its variants are priced differently. | `compact` | Yes |
| `original_price` | amount | The price before the discount; null when there is none. | `standard` | Not provided here |
| `currency` | text | Currency of the prices, an ISO 4217 code. | `compact` | Yes |
| `images` | list of link | Addresses of the product's pictures. | `standard` | Yes |
| `rating` | number | Buyers' rating, out of 5. | `compact` | Not provided here |
| `metrics` | object | Product counts. | `compact` | Not provided here |
| `metrics.sold` | integer | Units sold. | `compact` | Not provided here |
| `metrics.reviews` | integer | Reviews. | `compact` | Not provided here |
| `shop` | object | The shop that sells it. | `compact` | Yes |
| `shop.id` | text | Shop ID. | `compact` | Not provided here |
| `shop.name` | text | Name of the shop. | `compact` | Yes |
| `ext.minimum_order` | integer | Minimum order quantity. | `full` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 268 B, `standard` 357 B, `full` 386 B (measured on the response recorded 2026-12-23 08:31 UTC).

## Paging

5 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0150, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0150 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2027-01-02 06:34 UTC, under price book 202, in effect since 2027-01-01 17:10 UTC; the Playground reads the price in force before a run.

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
# Runs as it is in bash or zsh, with jq installed
# 1. Quote it: free, answers with a quote_ref
QUOTE_REF=$(curl -s "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"alibaba_1688.products.image.search","params":{"image_url":"https://cbu01.alicdn.com/O1CN01omgviU2NfvzOUp1cM_!!2212292019991-0-cib.jpg"}}]}' | jq -r .data.quote_ref)

# 2. Submit the quote_ref: answers with a job_id at once
JOB_ID=$(curl -s "https://api.dataxapi.com/v1/alibaba_1688/products/image/search" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "X-Max-Price: 0.015" \
  -d "{\"quote_ref\":\"$QUOTE_REF\"}" | jq -r .data.job_id)

# 3. Read the job every 5 seconds until it is done
while :; do
  JOB=$(curl -s "https://api.dataxapi.com/v1/jobs/$JOB_ID" \
    -H "Authorization: Bearer $DATAXAPI_API_KEY")
  case $(printf '%s' "$JOB" | jq -r .data.status) in queued|running) sleep 5 ;; *) break ;; esac
done

# 4. Read the result by the item's request_id: it is in data.items
REQUEST_ID=$(printf '%s' "$JOB" | jq -r '.data.items[0].request_id')
curl "https://api.dataxapi.com/v1/calls/$REQUEST_ID/result" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
# Quotes, submits and waits. It may take a few minutes.
job = dx.jobs.run([{"capability": "alibaba_1688.products.image.search", "params": {"image_url": "https://cbu01.alicdn.com/O1CN01omgviU2NfvzOUp1cM_!!2212292019991-0-cib.jpg"}}],
                  options={"max_price": "0.015"})
result = dx.calls.result(job["items"][0]["request_id"])
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
// Quotes, submits and waits. It may take a few minutes.
const job = await dx.jobs.run([{ capability: "alibaba_1688.products.image.search", params: { image_url: "https://cbu01.alicdn.com/O1CN01omgviU2NfvzOUp1cM_!!2212292019991-0-cib.jpg" } }], { maxPrice: "0.015" });
const result = await dx.calls.result(job.items[0].request_id);
console.log(result.data);
```

### CLI

```bash
dataxapi call alibaba_1688.products.image.search 'image_url=https://cbu01.alicdn.com/O1CN01omgviU2NfvzOUp1cM_!!2212292019991-0-cib.jpg' --max-price 0.015 --yes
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

Add this to your MCP client, then ask your agent to call `alibaba_1688.products.image.search`.

## Responses

### 200

From a response recorded 2026-12-23 08:31 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 2.3 KB in the standard view (1.8 KB compact, 2.4 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "7ba49801-60cb-4366-9470-75b8079ea430",
  "data": {
    "items": [
      {
        "id": "1668556930026769",
        "url": "https://www.dataxapi.com/examples/1668556930026769",
        "title": "速干运动 T 恤",
        "price": "12",
        "currency": "CNY",
        "images": [
          "https://images.dataxapi.com/examples/9bd60e30e5f0645e.jpg"
        ],
        "shop": { "name": "轻山户外旗舰店" }
      },
      // … 4 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 5
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.products.image.search",
    "result_status": "complete",
    "fetched_at": "2026-12-23T08:31:53.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop.id": "capability",
      "metrics": "capability"
    },
    "billing": {
      "amount": "0.015",
      "currency": "USD",
      "balance_after": "9.985"
    }
  }
}
```

### Empty

From a response recorded 2026-12-22 22:36 UTC. The request ID and balance are made up.

Size as sent: 541 B in the standard view (541 B compact, 541 B full).

```jsonc
{
  "code": "ok",
  "request_id": "7d4bb3ad-5ce0-4e45-90a0-7a73acb4fea2",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.products.image.search",
    "result_status": "empty",
    "fetched_at": "2026-12-22T22:36:31.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "description": "capability",
      "original_price": "capability",
      "rating": "capability",
      "shop.id": "capability",
      "metrics": "capability"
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
  "request_id": "f2ab2ee8-40c1-4786-b1f0-9a00346bad84",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["image_url is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "4612ee55-f4ac-47b7-947a-0c881a01334a",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.015",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.015). Top up at top_up_url: $10 at least, about 666 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.015）。到 top_up_url 充值：最低 $10，按这次的价格约够 666 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "eb886495-5fe8-4445-b85a-63f654c08667",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/alibaba_1688/products/image/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `alibaba_1688.products.image.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/alibaba_1688/products/image/search.md and help me use the DataXAPI endpoint alibaba_1688.products.image.search (1688 search by image).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Falibaba_1688%2Fproducts%2Fimage%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20alibaba_1688.products.image.search%20%281688%20search%20by%20image%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Falibaba_1688%2Fproducts%2Fimage%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20alibaba_1688.products.image.search%20%281688%20search%20by%20image%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More E-commerce data on other platforms: [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/), [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/), [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get/), [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search/), [Amazon product details](https://dataxapi.com/apis/amazon/products/get/), [Amazon product search](https://dataxapi.com/apis/amazon/products/search/), [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending/), [eBay product search](https://dataxapi.com/apis/ebay/products/search/), [eBay sold listings](https://dataxapi.com/apis/ebay/sold/list/), [Dewu (POIZON) product price](https://dataxapi.com/apis/dewu/products/get/), [Xianyu listing details](https://dataxapi.com/apis/xianyu/products/get/), [Etsy listing details](https://dataxapi.com/apis/etsy/products/get/), [Etsy product search](https://dataxapi.com/apis/etsy/products/search/), [JD.com product details](https://dataxapi.com/apis/jd/products/get/), [JD.com product search](https://dataxapi.com/apis/jd/products/search/), [Kuaishou shop best sellers](https://dataxapi.com/apis/kuaishou/shop/products/trending/), [Shopee product search](https://dataxapi.com/apis/shopee/products/search/), [Shopify store products](https://dataxapi.com/apis/shopify/sellers/products/list/)

1688 endpoints: [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get/), [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search/), [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list/), [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/), [1688 source factory search](https://dataxapi.com/apis/alibaba_1688/factories/search/), [1688 factory profile](https://dataxapi.com/apis/alibaba_1688/factories/get/), [1688 factory product list](https://dataxapi.com/apis/alibaba_1688/factories/products/list/)

How-to guides and answers: [1688 image search API: find a seller from a photo](https://dataxapi.com/answers/1688-image-search-api/), [Taobao, JD.com, 1688, Xianyu data API for non-sellers](https://dataxapi.com/answers/taobao-jd-1688-xianyu-product-data-api/), [How do I match a 1688 factory profile to its live product catalog?](https://dataxapi.com/answers/1688-factory-profile-catalog-match/)

Related: [All 1688 endpoints](https://dataxapi.com/apis/alibaba_1688/), [E-commerce data](https://dataxapi.com/categories/commerce/), [The product object's fields](https://dataxapi.com/docs/objects/product/)

## Questions

### How much does the 1688 search by image API cost?

$0.0150 per call. The most one call can cost is $0.0150.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

5 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/alibaba_1688/products/image/search/)
