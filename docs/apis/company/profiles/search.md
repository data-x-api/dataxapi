# Company search API

Describe a business in words and find the companies that match: name, domain, description, city, headcount and year founded, by country. Up to 10 items a call; $0.0065 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/company/profiles/search`
- ID: `company.profiles.search`
- Also known as: find companies, find companies by industry
- Price: $0.0065 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 10 a page, everything in one answer, no paging
- Returns company profile, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=company.profiles.search&params=%7B%22query%22%3A%22cloud+software%22%7D)
- In Chinese: [企业搜索 API](https://dataxapi.com/zh/apis/company/profiles/search/)

## What you get

Figures, prices and dates recorded 2026-12-17 23:38 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Name | Hollowpine Cloud |
| Domain | hollowpine.example.org |
| Description | Cloud backup software for small teams. |
| Head office country code | US |
| City | Portland |
| Employees | 2 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `query` | text | Yes | Search terms. Example: `cloud software`. |
| `region` | text |  | Two-letter uppercase country or region code, such as US. Example: `US`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of company profile objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `domain` | text | Domain. | `compact` | Yes |
| `name` | text | Name. | `compact` | Yes |
| `description` | text | Description. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `standard` | Yes |
| `country` | text | Head office country code. | `compact` | Yes |
| `city` | text | City. | `compact` | Yes |
| `employees` | integer | Employees. | `compact` | Yes |
| `industry` | text | Industry. | `compact` | Not provided here |
| `size` | text | Employee range. | `compact` | Not provided here |
| `founded` | integer | Founded. | `compact` | Yes |
| `linkedin_url` | link | Company page. | `compact` | Not provided here |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 107 B, `standard` 929 B, `full` 929 B (measured on the response recorded 2026-12-17 23:38 UTC).

## Paging

10 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0065, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0065 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-31 06:19 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/company/profiles/search" \
  --data-urlencode "query=cloud software" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.company.profiles.search(query="cloud software")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.company.profiles.search({ query: "cloud software" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call company.profiles.search 'query=cloud software'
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

Add this to your MCP client, then ask your agent to call `company.profiles.search`.

## Responses

### 200

From a response recorded 2026-12-17 23:38 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 9.7 KB in the standard view (1.7 KB compact, 9.7 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "f6ddd1f4-f0bc-4185-9d59-61c0bfddf661",
  "data": {
    "items": [
      {
        "domain": "hollowpine.example.org",
        "name": "Hollowpine Cloud",
        "description": "Cloud backup software for small teams.",
        "country": "US",
        "city": "Portland",
        "employees": 2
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
  "warnings": [
    {
      "code": "fields_unparsed",
      "item": 0,
      "fields": ["founded"]
    },
    {
      "code": "fields_unparsed",
      "item": 8,
      "fields": ["employees"]
    },
    {
      "code": "fields_unparsed",
      "item": 9,
      "fields": ["employees", "founded"]
    }
  ],
  "meta": {
    "capability": "company.profiles.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:38:24.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "industry": "capability",
      "size": "capability",
      "linkedin_url": "capability"
    },
    "billing": {
      "amount": "0.0065",
      "currency": "USD",
      "balance_after": "9.9935"
    }
  }
}
```

### Empty

From a response recorded 2026-12-17 23:42 UTC. The request ID and balance are made up.

Size as sent: 477 B in the standard view (477 B compact, 477 B full).

```jsonc
{
  "code": "ok",
  "request_id": "48ce8a13-cd35-4266-a76e-1172f9ebe977",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "company.profiles.search",
    "result_status": "empty",
    "fetched_at": "2026-12-17T23:42:00.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "industry": "capability",
      "size": "capability",
      "linkedin_url": "capability"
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
  "request_id": "fa0ea3e3-3e8e-42c7-a50d-b31b5a2a1002",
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
  "request_id": "97bebced-078d-4ebc-a02d-b68a2421ce5f",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.0065",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.0065). Top up at top_up_url: $10 at least, about 1,538 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.0065）。到 top_up_url 充值：最低 $10，按这次的价格约够 1,538 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "080444a2-b915-4148-898c-c3223d73486f",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/company/profiles/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `company.profiles.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/company/profiles/search.md and help me use the DataXAPI endpoint company.profiles.search (Company search).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fcompany%2Fprofiles%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20company.profiles.search%20%28Company%20search%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fcompany%2Fprofiles%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20company.profiles.search%20%28Company%20search%29.)

## Related

Part of DataXAPI's Jobs and real estate data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, AI images and video.

More Jobs and real estate data on other platforms: [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search/), [LinkedIn job details](https://dataxapi.com/apis/linkedin/jobs/get/), [Indeed job details](https://dataxapi.com/apis/indeed/jobs/get/), [Glassdoor jobs by company](https://dataxapi.com/apis/glassdoor/jobs/search/), [Indeed job search](https://dataxapi.com/apis/indeed/jobs/search/), [Zillow property search](https://dataxapi.com/apis/zillow/listings/search/), [Zillow property details and Zestimate](https://dataxapi.com/apis/zillow/listings/get/), [Airbnb listings search](https://dataxapi.com/apis/airbnb/listings/search/), [Upwork freelance project search](https://dataxapi.com/apis/upwork/jobs/search/)

Company data endpoints: [Company search](https://dataxapi.com/apis/company/profiles/search/), [Company data by domain](https://dataxapi.com/apis/company/profiles/get/)

How-to guides and answers: [Company data API: look up a company by its domain](https://dataxapi.com/answers/company-data-api-by-domain/)

Related: [Jobs and real estate data](https://dataxapi.com/categories/jobs-real-estate/), [The company profile object's fields](https://dataxapi.com/docs/objects/company_profile/)

## Questions

### How much does the Company search API cost?

$0.0065 per call. The most one call can cost is $0.0065.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

10 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

---

Last checked 2026-12-31 06:19 UTC. Catalog revision d47997e3f68b38b0. [HTML version](https://dataxapi.com/apis/company/profiles/search/)
