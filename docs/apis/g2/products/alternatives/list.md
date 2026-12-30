# G2 software alternatives API

Enter a G2 product name or URL and get the alternatives G2 ranks for it: name, rating, review count, how reviewers compare them and shared categories, about 10 a call. About 10 items a call, 20 at most; $0.0020 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/g2/products/alternatives/list`
- ID: `g2.products.alternatives.list`
- Also known as: G2 competitors, software alternatives
- Price: $0.0020 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: up to 20 a page, everything in one answer, no paging
- Returns alternative software, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=g2.products.alternatives.list&params=%7B%22id%22%3A%22docusign%22%7D)
- In Chinese: [G2 同类替代软件 API](https://dataxapi.com/zh/apis/g2/products/alternatives/list/)

## What you get

The first 5 rows of a response recorded 2026-12-26 15:23 UTC.

| Field | Value |
| --- | --- |
| position | 1 |
| rating | 4.7 |
| review_count | 811 |
| reviewers_say[] | Easier to do business with |
| shared_categories[] | Google Workspace Office Tools |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | give exactly one of `id`, `url` | Product name in its G2 address, after /products/, such as docusign. Example: `docusign`. |
| `url` | text | give exactly one of `id`, `url` | Link to the object, instead of its ID. Example: `https://www.g2.com/products/docusign/reviews`. Full link: `https://www.g2.com/products/docusign/reviews`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of alternative software objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | Product name in its address; its reviews are read by it. | `compact` | Yes |
| `name` | text | Name. | `compact` | Yes |
| `position` | integer | Position among the alternatives, from 1. | `compact` | Yes |
| `rating` | number | Rating out of five. | `compact` | Yes |
| `review_count` | integer | Number of reviews. | `compact` | Yes |
| `reviewers_say` | list of text | How reviewers compare it with the product asked about. | `compact` | Yes |
| `shared_categories` | list of text | Categories both are in. | `compact` | Yes |
| `vendor` | text | Company that sells it. | `compact` | Yes |
| `description` | text | Description. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `standard` | Yes |
| `url` | link | G2 page. | `compact` | Yes |
| `image` | link | Icon URL. | `standard` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 311 B, `standard` 744 B, `full` 744 B (measured on the response recorded 2026-12-26 15:23 UTC).

## Paging

About 10 items a page, 20 at most. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0020, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0020 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-30 06:16 UTC, under price book 196, in effect since 2026-12-29 21:33 UTC; the Playground reads the price in force before a run.

## If the object does not exist

An absent target can also return an empty list.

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
curl -G "https://api.dataxapi.com/v1/g2/products/alternatives/list" \
  --data-urlencode "id=docusign" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.g2.products.alternatives.list(id="docusign")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.g2.products.alternatives.list({ id: "docusign" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call g2.products.alternatives.list id=docusign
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

Add this to your MCP client, then ask your agent to call `g2.products.alternatives.list`.

## Responses

### 200

From a response recorded 2026-12-26 15:23 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 7.7 KB in the standard view (3.4 KB compact, 7.7 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "bed7a756-1a59-4c7f-a614-066b5811c188",
  "data": {
    "items": [
      {
        "id": "example-forms",
        "name": "Example Forms",
        "position": 1,
        "rating": 4.7,
        "review_count": 811,
        "reviewers_say": [
          "Easier to do business with",
          "Better at support",
          // … 1 more
        ],
        "shared_categories": [
          "Google Workspace Office Tools",
          "E-Signature",
          // … 1 more
        ],
        "vendor": "Example Forms GmbH",
        "description": "Send documents, collect signatures and keep signed copies in one place.",
        "url": "https://www.g2.com/products/example-forms/reviews",
        "image": "https://images.example.com/example-forms.png"
      },
      // … 9 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 10
  },
  "warnings": [],
  "meta": {
    "capability": "g2.products.alternatives.list",
    "result_status": "complete",
    "fetched_at": "2026-12-26T15:23:08.000Z",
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

### Empty

From a response recorded 2026-12-26 15:23 UTC. The request ID and balance are made up.

Size as sent: 412 B in the standard view (412 B compact, 412 B full).

```jsonc
{
  "code": "ok",
  "request_id": "97d1b838-4cc3-4acb-9a32-7fe0ad21d0e7",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "g2.products.alternatives.list",
    "result_status": "empty",
    "fetched_at": "2026-12-26T15:23:08.000Z",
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
  "request_id": "2ab0f0e4-5d34-48eb-bab0-1435688e1834",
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
  "request_id": "d3fb3d6a-e765-46b2-aacc-59265aba4105",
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

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "41912d5e-291d-441d-af6a-47a87a72f26c",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/g2/products/alternatives/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `g2.products.alternatives.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/g2/products/alternatives/list.md and help me use the DataXAPI endpoint g2.products.alternatives.list (G2 software alternatives).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fg2%2Fproducts%2Falternatives%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20g2.products.alternatives.list%20%28G2%20software%20alternatives%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fg2%2Fproducts%2Falternatives%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20g2.products.alternatives.list%20%28G2%20software%20alternatives%29.)

## Related

Part of DataXAPI's Apps and reviews data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Jobs and real estate, AI images and video.

More Apps and reviews data on other platforms: [App Store app details](https://dataxapi.com/apis/app_store/apps/get/), [App Store search](https://dataxapi.com/apis/app_store/apps/search/), [Google Play app details](https://dataxapi.com/apis/google_play/apps/get/), [Google Play search](https://dataxapi.com/apis/google_play/apps/search/), [App Store reviews](https://dataxapi.com/apis/app_store/apps/reviews/list/), [Google Play reviews](https://dataxapi.com/apis/google_play/apps/reviews/list/), [Trustpilot reviews](https://dataxapi.com/apis/trustpilot/companies/reviews/list/), [Airbnb reviews](https://dataxapi.com/apis/airbnb/listings/reviews/list/), [Tripadvisor reviews](https://dataxapi.com/apis/tripadvisor/places/reviews/list/), [Yelp reviews](https://dataxapi.com/apis/yelp/places/reviews/list/)

G2 endpoints: [G2 software reviews](https://dataxapi.com/apis/g2/products/reviews/list/), [G2 software alternatives](https://dataxapi.com/apis/g2/products/alternatives/list/)

Related: [Apps and reviews data](https://dataxapi.com/categories/apps-reviews/), [The alternative software object's fields](https://dataxapi.com/docs/objects/software_alternative/)

## Questions

### How much does the G2 software alternatives API cost?

$0.0020 per call. The most one call can cost is $0.0020.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

About 10 items a page, 20 at most. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

### What happens if the object does not exist?

An absent target can also return an empty list.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/g2/products/alternatives/list/)
