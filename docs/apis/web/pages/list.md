# Site crawl API

Give one address and get the title and text of up to 10 pages of the same site in one call. Up to 10 items a call; $0.0015 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/web/pages/list`
- ID: `web.pages.list`
- Also known as: website crawler, crawl website content
- Price: $0.0015 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 10 a page, everything in one answer, no paging
- Returns site page, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=web.pages.list&params=%7B%22url%22%3A%22https%3A%2F%2Fexample.org%2F%22%7D)
- In Chinese: [整站网页正文抓取 API](https://dataxapi.com/zh/apis/web/pages/list/)

## What you get

Figures, prices and dates recorded 2026-12-17 23:38 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Page title | I tried weekend hiking for 30 days. Here is what happened |
| Extracted text | Everything I wish I knew about weekend hiking before starting. |
| Whether the text reaches the observed 20 | No |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `url` | text | Yes | One public HTTP or HTTPS URL. Example: `https://example.org/`. Full link: `https://example.org/`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.items` is a list of site page objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `url` | link | Page address. | `compact` | Yes |
| `title` | text | Page title. | `compact` | Yes |
| `text` | text | Extracted text, possibly shortened on long pages. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `possibly_truncated` | yes/no | Whether the text reaches the observed 20,000 character limit. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 698 B, `standard` 1.4 KB, `full` 1.4 KB (measured on the response recorded 2026-12-17 23:38 UTC).

## Paging

10 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0015, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0015 (send `X-Max-Price` to refuse anything above your own limit) |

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
curl -G "https://api.dataxapi.com/v1/web/pages/list" \
  --data-urlencode "url=https://example.org/" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.web.pages.list(url="https://example.org/")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.web.pages.list({ url: "https://example.org/" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call web.pages.list url=https://example.org/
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

Add this to your MCP client, then ask your agent to call `web.pages.list`.

## Responses

### 200

From a response recorded 2026-12-17 23:38 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 14.6 KB in the standard view (7.7 KB compact, 14.6 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "ac220ced-05d7-495e-9dbf-6dc8a500e3f1",
  "data": {
    "items": [
      {
        "url": "https://www.dataxapi.com/examples/1337387628710321",
        "title": "I tried weekend hiking for 30 days. Here is what happened",
        "text": "Everything I wish I knew about weekend hiking before starting.",
        "possibly_truncated": false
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
    "capability": "web.pages.list",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:38:22.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.0015",
      "currency": "USD",
      "balance_after": "9.9985"
    }
  }
}
```

### Empty

From a response recorded 2026-12-17 23:40 UTC. The request ID and balance are made up.

Size as sent: 397 B in the standard view (397 B compact, 397 B full).

```jsonc
{
  "code": "ok",
  "request_id": "b6e75988-cfe2-445f-9896-706460696fee",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "web.pages.list",
    "result_status": "empty",
    "fetched_at": "2026-12-17T23:40:41.000Z",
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
  "request_id": "2b8e8cee-4337-4aee-a30b-ed15f18579ae",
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
  "request_id": "69e57604-3ef2-4145-bc0b-0c2c00667dcc",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.0015",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.0015). Top up at top_up_url: $10 at least, about 6,666 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.0015）。到 top_up_url 充值：最低 $10，按这次的价格约够 6,666 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "b6a80dd5-08e0-4015-9e1f-efc576625c1e",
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
  "request_id": "4f410733-3806-4d73-8a50-6686584daee5",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/web/pages/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `web.pages.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/web/pages/list.md and help me use the DataXAPI endpoint web.pages.list (Site crawl).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fweb%2Fpages%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20web.pages.list%20%28Site%20crawl%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fweb%2Fpages%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20web.pages.list%20%28Site%20crawl%29.)

## Related

Part of DataXAPI's Web search and scraping data. The same key also works for: Social media, Creators, Ads, E-commerce, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Web search and scraping data on other platforms: [DuckDuckGo search results](https://dataxapi.com/apis/duckduckgo/results/search/), [Brave search results](https://dataxapi.com/apis/brave/results/search/), [Google search with page text](https://dataxapi.com/apis/google_search/sources/search/), [Google search results](https://dataxapi.com/apis/google_search/results/search/), [Google Images search](https://dataxapi.com/apis/google_search/images/search/), [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search/), [Google Patents search](https://dataxapi.com/apis/google_search/patents/search/), [Baidu search results](https://dataxapi.com/apis/baidu/results/search/), [Google local results](https://dataxapi.com/apis/google_search/local_results/search/), [Google News search](https://dataxapi.com/apis/google_search/news/search/), [Google Flights search](https://dataxapi.com/apis/google_search/flights/search/), [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list/), [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search/), [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get/), [Google SERP](https://dataxapi.com/apis/google_search/full/results/search/), [Bing SERP](https://dataxapi.com/apis/bing/full/results/search/), [Naver search results](https://dataxapi.com/apis/naver/results/search/), [Yahoo search results](https://dataxapi.com/apis/yahoo/results/search/), [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list/), [Bing web results](https://dataxapi.com/apis/bing/results/search/), [Google Videos search](https://dataxapi.com/apis/google_search/videos/search/)

Web endpoints: [URL to Markdown](https://dataxapi.com/apis/web/pages/get/), [Web page HTML](https://dataxapi.com/apis/web/html/get/), [Site crawl](https://dataxapi.com/apis/web/pages/list/), [Site URL discovery](https://dataxapi.com/apis/web/urls/list/), [Web search](https://dataxapi.com/apis/web/results/search/), [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get/), [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get/), [Full-page screenshot](https://dataxapi.com/apis/web/screenshots/get/), [Relevant passages from many pages](https://dataxapi.com/apis/web/pages/passages/list/), [Extract fields from a web page](https://dataxapi.com/apis/web/pages/records/list/)

Related: [All Web endpoints](https://dataxapi.com/apis/web/), [Web search and scraping data](https://dataxapi.com/categories/web-search/), [The site page object's fields](https://dataxapi.com/docs/objects/site_page/)

## Questions

### How much does the Site crawl API cost?

$0.0015 per call. The most one call can cost is $0.0015.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### How many items does one call return, and how do I get the next page?

10 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/web/pages/list/)
