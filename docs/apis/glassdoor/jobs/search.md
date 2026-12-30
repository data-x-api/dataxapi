# Glassdoor jobs by company API

List a company's openings from its Glassdoor page: location, description, salary range and apply link. Up to 20 items a call; $0.0030 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/glassdoor/jobs/search`
- ID: `glassdoor.jobs.search`
- Also known as: Glassdoor jobs, Glassdoor company vacancies
- Price: $0.0030 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 20 a page, a page, with a cursor for the next
- Returns job vacancy, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=glassdoor.jobs.search&params=%7B%22url%22%3A%22https%3A%2F%2Fwww.glassdoor.com%2FOverview%2FWorking-at-Example-EI_IE1234.11%2C18.htm%22%7D)
- In Chinese: [Glassdoor 公司在招职位 API](https://dataxapi.com/zh/apis/glassdoor/jobs/search/)

## What you get

Figures, prices and dates recorded 2026-12-17 23:40 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Title | Coffee Operations Manager |
| Salary min | 105000 USD |
| Company | Mill Works Coffee |
| Location | Chicago, IL |
| Description | Manage roasting schedules, train baristas and coordinate deliveries to the café. |
| Salary max | 145000 USD |
| Period | year |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `url` | text | Yes | Link to the object, instead of its ID. Example: `https://www.glassdoor.com/Overview/Working-at-Example-EI_IE1234.11,18.htm`. Full link: `https://www.glassdoor.com/Overview/Working-at-Example-EI_IE1234.11,18.htm`. |
| `cursor` | text |  | Cursor returned by the previous page. Pass `page.next_cursor` of the page before, unchanged. Each page is charged as a call of its own. |
| `limit` | integer |  | How many items you want, 1 to 100. Above one page, the server pages for you: ceil(limit / 20) pages, at most 5, each charged as one call. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of job vacancy objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `id` | text | Id. | `compact` | Yes |
| `title` | text | Title. | `compact` | Yes |
| `company` | text | Company. | `compact` | Yes |
| `parent_id` | text | Company ID. | `compact` | Yes |
| `location` | text | Location. | `compact` | Yes |
| `url` | link | Job URL. | `compact` | Not provided here |
| `description` | text | Description. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `standard` | Yes |
| `apply_urls` | list of link | Application URLs. | `compact` | Yes |
| `salary_min` | amount | Salary min. | `compact` | Yes |
| `salary_max` | amount | Salary max. | `compact` | Yes |
| `currency` | text | Currency. | `compact` | Yes |
| `period` | text | Period. | `compact` | Yes |
| `published_at` | time | Published at. | `compact` | Not provided here |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 741 B, `standard` 5.4 KB, `full` 5.4 KB (measured on the response recorded 2026-12-17 23:40 UTC).

## Paging

20 items a page. The page size is the platform's; with `limit` one request gets several pages, at most 5, each charged as one call ($0.003), so at most $0.015.

For the next page pass `page.next_cursor` as `cursor`; a cursor is valid for 1 hour. `page.has_more` is false on the last page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0030, once per call |
| Each further page | charged as a call of its own |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call (one page) can cost | $0.0030 (send `X-Max-Price` to refuse anything above your own limit) |
| A request with `limit` (several pages) | each page charged as one call, at most 5 pages: $0.0150 at most; with `X-Max-Price`, only the pages it covers |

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
curl -G "https://api.dataxapi.com/v1/glassdoor/jobs/search" \
  --data-urlencode "url=https://www.glassdoor.com/Overview/Working-at-Example-EI_IE1234.11,18.htm" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.glassdoor.jobs.search(url="https://www.glassdoor.com/Overview/Working-at-Example-EI_IE1234.11,18.htm")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.glassdoor.jobs.search({ url: "https://www.glassdoor.com/Overview/Working-at-Example-EI_IE1234.11,18.htm" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call glassdoor.jobs.search url=https://www.glassdoor.com/Overview/Working-at-Example-EI_IE1234.11,18.htm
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

Add this to your MCP client, then ask your agent to call `glassdoor.jobs.search`.

## Responses

### 200

From a response recorded 2026-12-17 23:40 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 107.8 KB in the standard view (14.9 KB compact, 107.8 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "fbd7580a-1bc8-4435-a3da-1a148af21c96",
  "data": {
    "items": [
      {
        "id": "1537428004592725",
        "title": "Coffee Operations Manager",
        "company": "Mill Works Coffee",
        "parent_id": "1079195808799047",
        "location": "Chicago, IL",
        "description": "Manage roasting schedules, train baristas and coordinate deliveries to the café.",
        "apply_urls": ["https://jobs.example.org/1537428004592725/apply/0"],
        "salary_min": "105000",
        "salary_max": "145000",
        "currency": "USD",
        "period": "year"
      },
      // … 19 more
    ]
  },
  "page": {
    "next_cursor": "c1.SHHtl7TvgdBnE-QaECbzh61ICCTqevFn_QlVOTcb",
    "cursor_expires_at": "2026-12-18T00:40:04.000Z",
    "has_more": true,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "glassdoor.jobs.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:40:04.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "url": "capability", "published_at": "capability" },
    "billing": {
      "amount": "0.003",
      "currency": "USD",
      "balance_after": "9.997"
    }
  }
}
```

### Empty

From a response recorded 2026-12-17 23:43 UTC. The request ID and balance are made up.

Size as sent: 450 B in the standard view (450 B compact, 450 B full).

```jsonc
{
  "code": "ok",
  "request_id": "4151b63b-1935-45e0-a188-7948d85373d7",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "glassdoor.jobs.search",
    "result_status": "empty",
    "fetched_at": "2026-12-17T23:43:01.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "url": "capability", "published_at": "capability" },
    "billing": { "amount": "0", "currency": "USD", "balance_after": "10" }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "10a5b482-53a2-4aba-b522-93c73d2e77ae",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["url is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "84f92000-a2f4-4255-9f32-88250b85950e",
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

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "1345c784-9e3c-48c9-a0f7-b0322b049f19",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/glassdoor/jobs/search.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `glassdoor.jobs.search`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/glassdoor/jobs/search.md and help me use the DataXAPI endpoint glassdoor.jobs.search (Glassdoor jobs by company).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fglassdoor%2Fjobs%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20glassdoor.jobs.search%20%28Glassdoor%20jobs%20by%20company%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fglassdoor%2Fjobs%2Fsearch.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20glassdoor.jobs.search%20%28Glassdoor%20jobs%20by%20company%29.)

## Related

Part of DataXAPI's Jobs and real estate data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, SEO and website traffic, AI search and GEO, Apps and reviews, AI images and video.

More Jobs and real estate data on other platforms: [Google Jobs search](https://dataxapi.com/apis/google_search/jobs/search/), [LinkedIn job details](https://dataxapi.com/apis/linkedin/jobs/get/), [Indeed job details](https://dataxapi.com/apis/indeed/jobs/get/), [Indeed job search](https://dataxapi.com/apis/indeed/jobs/search/), [Company search](https://dataxapi.com/apis/company/profiles/search/), [Company data by domain](https://dataxapi.com/apis/company/profiles/get/), [Zillow property search](https://dataxapi.com/apis/zillow/listings/search/), [Zillow property details and Zestimate](https://dataxapi.com/apis/zillow/listings/get/), [Airbnb listings search](https://dataxapi.com/apis/airbnb/listings/search/), [Upwork freelance project search](https://dataxapi.com/apis/upwork/jobs/search/)

How-to guides and answers: [Job postings API for Indeed, LinkedIn and Glassdoor](https://dataxapi.com/answers/job-postings-data-api/)

Related: [Jobs and real estate data](https://dataxapi.com/categories/jobs-real-estate/), [The job vacancy object's fields](https://dataxapi.com/docs/objects/vacancy/)

## Questions

### How much does the Glassdoor jobs by company API cost?

$0.0030 per call. The most one call (one page) can cost is $0.0030. With limit, one request is at most 5 pages, $0.0150.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

20 items a page. The page size is the platform's; with limit one request gets several pages, at most 5, each charged as one call ($0.003), so at most $0.015. For the next page pass page.next_cursor as cursor; a cursor is valid for 1 hour. page.has_more is false on the last page.

### What happens if the object does not exist?

An absent target can also return an empty list.

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/apis/glassdoor/jobs/search/)
