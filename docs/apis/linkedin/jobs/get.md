# LinkedIn job details API

Look up one LinkedIn job by ID: company, location, full description, date posted and apply link. One object a call; $0.0030 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/linkedin/jobs/get`
- ID: `linkedin.jobs.get`
- Also known as: LinkedIn job description
- Price: $0.0030 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one job vacancy object
- Returns job vacancy, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=linkedin.jobs.get&params=%7B%22id%22%3A%22310633997%22%7D)
- In Chinese: [领英职位详情 API](https://dataxapi.com/zh/apis/linkedin/jobs/get/)

## What you get

Figures, prices and dates recorded 2026-12-18 00:08 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Title | Coffee Operations Manager |
| Company | Mill Works Coffee |
| Location | Chicago, IL |
| Description | Manage roasting schedules, train baristas and coordinate deliveries to the café. |
| Published at | 2026-07-24 13:32 UTC |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `id` | text | Yes | ID of the first resource in the path. Example: `310633997`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one job vacancy object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | Id. | `compact` | Yes |
| `title` | text | Title. | `compact` | Yes |
| `company` | text | Company. | `compact` | Yes |
| `parent_id` | text | Company ID. | `compact` | Not provided here |
| `location` | text | Location. | `compact` | Yes |
| `url` | link | Job URL. | `compact` | Yes |
| `description` | text | Description. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `standard` | Yes |
| `apply_urls` | list of link | Application URLs. | `compact` | Yes |
| `salary_min` | amount | Salary min. | `compact` | Not provided here |
| `salary_max` | amount | Salary max. | `compact` | Not provided here |
| `currency` | text | Currency. | `compact` | Not provided here |
| `period` | text | Period. | `compact` | Not provided here |
| `published_at` | time | Published at. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 341 B, `standard` 7.0 KB, `full` 7.0 KB (measured on the response recorded 2026-12-18 00:08 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0030, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0030 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-27 06:22 UTC, under price book 184, in effect since 2026-12-27 06:20 UTC; the Playground reads the price in force before a run.

## If the object does not exist

The answer is 404 `not_found`. `charged` and `amount` in the body say what this one cost. `reason` says which: `not_found` (it does not exist) or `private_or_deleted`.

## Errors

Every error has the same structure: `code`, `message`, `charged`, `retry`, `retry_after_seconds`, `param`, `docs_url`.

| HTTP | Code | Meaning | Charged | Retry |
| --- | --- | --- | --- | --- |
| 400 | `invalid_params` | A parameter is invalid | As the answer's charged field says | After a fix |
| 400 | `request_not_served` | This combination of parameters cannot be served at present | No | After a fix |
| 400 | `max_price_exceeded` | The most this call could cost is above the limit you set | No | After a fix |
| 401 | `unauthorized` | No credential was sent, or it is invalid, disabled or expired | No | No |
| 402 | `insufficient_balance` | The balance is too low | No | After a fix |
| 402 | `key_budget_exceeded` | This key's spending limit does not cover the call | No | After a fix |
| 402 | `run_budget_exceeded` | This run's amount or call limit does not cover the call | No | No |
| 403 | `account_suspended` | The account is suspended | No | No |
| 403 | `forbidden` | This credential may not use that option | No | No |
| 403 | `key_scope_denied` | This key may not call this endpoint | No | No |
| 404 | `not_found` | The object does not exist, is private or was deleted | As the answer's charged field says | No |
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
curl -G "https://api.dataxapi.com/v1/linkedin/jobs/get" \
  --data-urlencode "id=310633997" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.linkedin.jobs.get(id="310633997")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.linkedin.jobs.get({ id: "310633997" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call linkedin.jobs.get id=310633997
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

Add this to your MCP client, then ask your agent to call `linkedin.jobs.get`.

## Responses

### 200

From a response recorded 2026-12-18 00:08 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 7.5 KB in the standard view (778 B compact, 7.5 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "4d3b344b-66dd-44ea-a8dd-7f27a3f08466",
  "data": {
    "item": {
      "id": "7192306574765756782",
      "title": "Coffee Operations Manager",
      "company": "Mill Works Coffee",
      "location": "Chicago, IL",
      "url": "https://jobs.example.org/7192306574765756782/details",
      "description": "Manage roasting schedules, train baristas and coordinate deliveries to the café.",
      "apply_urls": ["https://jobs.example.org/7192306574765756782/apply/0"],
      "published_at": "2026-07-24T13:32:14.000Z"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "linkedin.jobs.get",
    "result_status": "complete",
    "fetched_at": "2026-12-18T00:08:36.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "parent_id": "capability",
      "salary_min": "capability",
      "salary_max": "capability",
      "currency": "capability",
      "period": "capability"
    },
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
  "request_id": "a312a08f-b421-4cdc-bcd5-87596d6740b1",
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
  "request_id": "9cda0889-2d01-4977-9df2-bdc4f4fff67f",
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
  "request_id": "97b526fc-381b-4f68-96c5-c468ce6f7534",
  "message": "The object does not exist, is private or was deleted",
  "message_zh": "对象不存在、私密或已删除",
  "charged": true,
  "amount": "0.003",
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
  "request_id": "6c85d6d1-9844-4db6-a7da-d6d16e7c37f2",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/linkedin/jobs/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `linkedin.jobs.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/linkedin/jobs/get.md and help me use the DataXAPI endpoint linkedin.jobs.get (LinkedIn job details).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Flinkedin%2Fjobs%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20linkedin.jobs.get%20%28LinkedIn%20job%20details%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Flinkedin%2Fjobs%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20linkedin.jobs.get%20%28LinkedIn%20job%20details%29.)

## Related

Part of DataXAPI's Jobs and real estate data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, AI images and video.

More Jobs and real estate data on other platforms: [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search/), [Indeed job details](https://dataxapi.com/apis/indeed/jobs/get/), [Glassdoor jobs by company](https://dataxapi.com/apis/glassdoor/jobs/search/), [Indeed job search](https://dataxapi.com/apis/indeed/jobs/search/), [Company search](https://dataxapi.com/apis/company/profiles/search/), [Company data by domain](https://dataxapi.com/apis/company/profiles/get/), [Zillow property search](https://dataxapi.com/apis/zillow/listings/search/), [Zillow property details and Zestimate](https://dataxapi.com/apis/zillow/listings/get/), [Airbnb listings search](https://dataxapi.com/apis/airbnb/listings/search/), [Upwork freelance project search](https://dataxapi.com/apis/upwork/jobs/search/)

LinkedIn endpoints: [LinkedIn ad detail](https://dataxapi.com/apis/linkedin/ads/get/), [LinkedIn Ad Library search](https://dataxapi.com/apis/linkedin/ads/search/), [LinkedIn company page](https://dataxapi.com/apis/linkedin/companies/get/), [LinkedIn company posts](https://dataxapi.com/apis/linkedin/companies/posts/list/), [LinkedIn post detail](https://dataxapi.com/apis/linkedin/posts/get/), [LinkedIn post search](https://dataxapi.com/apis/linkedin/posts/search/), [LinkedIn video transcript](https://dataxapi.com/apis/linkedin/posts/transcript/get/), [LinkedIn profile](https://dataxapi.com/apis/linkedin/users/get/), [LinkedIn profile posts](https://dataxapi.com/apis/linkedin/users/posts/list/), [LinkedIn job search](https://dataxapi.com/apis/linkedin/jobs/search/), [LinkedIn company search](https://dataxapi.com/apis/linkedin/companies/search/), [LinkedIn post comments](https://dataxapi.com/apis/linkedin/posts/comments/list/), [LinkedIn job details](https://dataxapi.com/apis/linkedin/jobs/get/)

How-to guides and answers: [Job postings API for Indeed, LinkedIn and Glassdoor](https://dataxapi.com/answers/job-postings-data-api/)

Related: [All LinkedIn endpoints](https://dataxapi.com/apis/linkedin/), [Jobs and real estate data](https://dataxapi.com/categories/jobs-real-estate/), [The job vacancy object's fields](https://dataxapi.com/docs/objects/vacancy/)

## Questions

### How much does the LinkedIn job details API cost?

$0.0030 per call. The most one call can cost is $0.0030.

### When am I not charged?

Errors and timeouts are not charged.

### What happens if the object does not exist?

The answer is 404 not_found. charged and amount in the body say what this one cost. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2026-12-27 06:22 UTC. Catalog revision 974cce55a7e1570e. [HTML version](https://dataxapi.com/apis/linkedin/jobs/get/)
