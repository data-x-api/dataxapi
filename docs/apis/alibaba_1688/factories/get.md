# 1688 factory profile API

Check a 1688 factory’s status, staff, floor space, equipment, trade history and minimum order, from $0.0030 per call with no charge for failures.

- Endpoint: `GET https://api.dataxapi.com/v1/alibaba_1688/factories/get`
- ID: `alibaba_1688.factories.get`
- Also known as: 1688 factory profile API
- Price: $0.0030 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one factory profile object
- Returns factory profile, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=alibaba_1688.factories.get&params=%7B%22id%22%3A%22b2b-22211672588606e7aa%22%7D)
- In Chinese: [1688 工厂资质档案 API](https://dataxapi.com/zh/apis/alibaba_1688/factories/get/)

## What you get

The first row of a response recorded 2026-12-29 18:49 UTC.

| name | model | count |
| --- | --- | --- |
| 铆钉机 | 大中小 | 50 |

## Verify a workshop before requesting a quote

One profile listed 19 people, 1,500 square metres and one line with 50 riveting machines. Check the minimum order for the exact product before comparing quotes.

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | Yes | The member_id from factory search. Example: `b2b-22211672588606e7aa`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

From factory search to inventory

Search query=露营推车. Pass member_id unchanged as id to the profile and inventory calls. Save sponsorship, product ID and minimum order. Recheck that member tomorrow and match variant and unit before comparing prices.

Recheck prices by product ID · https://github.com/data-x-api/ecommerce-data-api/blob/main/examples/price_watch.py

1688 source factory search (alibaba_1688.factories.search) · Search pages per day × Days · $0.02/page · empty result budget $0 · cap $0.02 per call

1688 factory profile (alibaba_1688.factories.get) · Factories per day × Days · $0.003/call · No not-found price listed. Reserve the cap and check the receipt. · cap $0.003 per call

1688 factory product list (alibaba_1688.factories.products.list) · Factories per day × Pages per catalog × Days · $0.015/page · empty result budget $0 · cap $0.015 per call

Default estimate $0.038. Upper bound $0.038. Fetch one page per call until the cursor ends. Only the listed empty and not-found outcomes replace regular charges. Check receipts for actual charges. Local estimate only, no requests or scheduling.

## Returned fields

`data.item` is one factory profile object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `member_id` | text | Factory member ID. | `compact` | Yes |
| `shop_name` | text | Store name. | `compact` | Yes |
| `location` | text | Location. | `compact` | Yes |
| `main_products` | list of text | Main products. | `compact` | Yes |
| `factory_area_m2` | number | Floor area in square metres. | `compact` | Yes |
| `employee_count` | integer | Employee count. | `compact` | Yes |
| `trust_pass_years` | integer | Years in TrustPass. | `compact` | Yes |
| `url` | link | Storefront. | `compact` | Yes |
| `is_factory` | yes/no | Factory flag. | `compact` | Yes |
| `established_at` | text | Establishment date. | `compact` | Yes |
| `production_line_count` | integer | Production lines. | `compact` | Yes |
| `equipment` | list of object | Equipment. | `compact` | Yes |
| `equipment[].name` | text | Equipment. | `compact` | Yes |
| `equipment[].model` | text | Model. | `compact` | Yes |
| `equipment[].count` | integer | Units. | `compact` | Yes |
| `processing_modes` | list of text | Processing services. | `compact` | Yes |
| `annual_trade_volume_label` | text | Annual trade volume bracket. | `compact` | Yes |
| `minimum_order` | text | Minimum order label. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 621 B, `standard` 621 B, `full` 621 B (measured on the response recorded 2026-12-29 18:49 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0030, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0030 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2027-01-01 06:16 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/alibaba_1688/factories/get" \
  --data-urlencode "id=b2b-22211672588606e7aa" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.alibaba_1688.factories.get(id="b2b-22211672588606e7aa")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.alibaba_1688.factories.get({ id: "b2b-22211672588606e7aa" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call alibaba_1688.factories.get id=b2b-22211672588606e7aa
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

Add this to your MCP client, then ask your agent to call `alibaba_1688.factories.get`.

## Responses

### 200

From a response recorded 2026-12-29 18:49 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 945 B in the standard view (945 B compact, 945 B full).

```jsonc
{
  "code": "ok",
  "request_id": "2d7def15-3efc-4ca1-8288-31b886761d6f",
  "data": {
    "item": {
      "member_id": "b2b-22211672588606e7aa",
      "shop_name": "轻山户外旗舰店",
      "location": "邢台",
      "main_products": [
        "营地推车",
        "野营折叠桌椅",
        // … 1 more
      ],
      "factory_area_m2": 1500,
      "employee_count": 19,
      "trust_pass_years": 2,
      "url": "https://www.dataxapi.com/examples/1674803981092473",
      "is_factory": true,
      "established_at": "2025-11-06",
      "production_line_count": 1,
      "equipment": [
        { "name": "铆钉机", "model": "大中小", "count": 50 }
      ],
      "processing_modes": [
        "清加工",
        "来样加工",
        // … 2 more
      ],
      "annual_trade_volume_label": "2000万以上",
      "minimum_order": "1个"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.factories.get",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:40.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "91e4bdf9-4d9b-4962-82df-0c4280af9b48",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["id is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "92eabd58-7574-46df-bad0-69d9e6e99a14",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.003",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.003). Top up at top_up_url: $10 at least, about 3,333 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.003）。到 top_up_url 充值：最低 $10，按这次的价格约够 3,333 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "61cd48f5-40de-4fef-963a-e7f9a07ec1ea",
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
  "request_id": "85f2adf5-e676-42c2-b2aa-6b306f238ae7",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/alibaba_1688/factories/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `alibaba_1688.factories.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/alibaba_1688/factories/get.md and help me use the DataXAPI endpoint alibaba_1688.factories.get (1688 factory profile).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Falibaba_1688%2Ffactories%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20alibaba_1688.factories.get%20%281688%20factory%20profile%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Falibaba_1688%2Ffactories%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20alibaba_1688.factories.get%20%281688%20factory%20profile%29.)

## Related

Part of DataXAPI's E-commerce data. The same key also works for: Social media, Creators, Ads, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More E-commerce data on other platforms: [TikTok Shop product detail](https://dataxapi.com/apis/tiktok/shop/products/get/), [TikTok Shop product reviews](https://dataxapi.com/apis/tiktok/shop/products/reviews/list/), [TikTok Shop product search](https://dataxapi.com/apis/tiktok/shop/products/search/), [TikTok Shop seller products](https://dataxapi.com/apis/tiktok/shop/sellers/products/list/), [Xiaohongshu product detail](https://dataxapi.com/apis/xiaohongshu/shop/products/get/), [Xiaohongshu product reviews](https://dataxapi.com/apis/xiaohongshu/shop/products/reviews/list/), [Xiaohongshu product search](https://dataxapi.com/apis/xiaohongshu/shop/products/search/), [Douyin product search](https://dataxapi.com/apis/douyin/shop/products/search/), [Douyin product detail](https://dataxapi.com/apis/douyin/shop/products/get/), [Douyin product reviews](https://dataxapi.com/apis/douyin/shop/products/reviews/list/), [Google Maps place search](https://dataxapi.com/apis/google_maps/places/search/), [Google Maps place details](https://dataxapi.com/apis/google_maps/places/get/), [Google Maps place reviews](https://dataxapi.com/apis/google_maps/places/reviews/list/), [Google Maps nearby search](https://dataxapi.com/apis/google_maps/places/nearby/search/), [Alibaba.com product search](https://dataxapi.com/apis/alibaba/products/search/), [AliExpress product details](https://dataxapi.com/apis/aliexpress/products/get/), [AliExpress product reviews](https://dataxapi.com/apis/aliexpress/products/reviews/list/), [AliExpress product search](https://dataxapi.com/apis/aliexpress/products/search/), [Amazon product details](https://dataxapi.com/apis/amazon/products/get/), [Amazon seller offers](https://dataxapi.com/apis/amazon/products/offers/list/), [Amazon product reviews](https://dataxapi.com/apis/amazon/products/reviews/list/), [Amazon product search](https://dataxapi.com/apis/amazon/products/search/), [Amazon stock level](https://dataxapi.com/apis/amazon/products/stock/get/), [Amazon Best Sellers](https://dataxapi.com/apis/amazon/products/trending/)

1688 endpoints: [1688 product details](https://dataxapi.com/apis/alibaba_1688/products/get/), [1688 search by image](https://dataxapi.com/apis/alibaba_1688/products/image/search/), [1688 product reviews](https://dataxapi.com/apis/alibaba_1688/products/reviews/list/), [1688 product search](https://dataxapi.com/apis/alibaba_1688/products/search/), [1688 source factory search](https://dataxapi.com/apis/alibaba_1688/factories/search/), [1688 factory profile](https://dataxapi.com/apis/alibaba_1688/factories/get/), [1688 factory product list](https://dataxapi.com/apis/alibaba_1688/factories/products/list/)

How-to guides and answers: [How do I match a 1688 factory profile to its live product catalog?](https://dataxapi.com/answers/1688-factory-profile-catalog-match/)

Related: [All 1688 endpoints](https://dataxapi.com/apis/alibaba_1688/), [E-commerce data](https://dataxapi.com/categories/commerce/), [The factory profile object's fields](https://dataxapi.com/docs/objects/factory_profile/)

## Questions

### How much does the 1688 factory profile API cost?

$0.0030 per call. The most one call can cost is $0.0030.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2027-01-01 06:16 UTC. Catalog revision 7dca118fb25c8e0c. [HTML version](https://dataxapi.com/apis/alibaba_1688/factories/get/)
