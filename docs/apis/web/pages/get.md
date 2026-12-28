# URL to Markdown API

Give a URL and get the page back as Markdown with its title and description, ready for an AI to read. One object a call; $0.0010 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/web/pages/get`
- ID: `web.pages.get`
- Also known as: web page scraper, scrape a web page, extract page text
- Price: $0.0010 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one web page object
- Returns web page, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=web.pages.get&params=%7B%22url%22%3A%22https%3A%2F%2Fexample.org%2F%22%7D)
- In Chinese: [网页转 Markdown API](https://dataxapi.com/zh/apis/web/pages/get/)

## What you get

Figures, prices and dates recorded 2026-12-17 23:38 UTC. Names and texts are written for the example.

| Field | Content |
| --- | --- |
| Page title | I tried weekend hiking for 30 days. Here is what happened |
| Page Markdown | # I tried weekend hiking for 30 days. Here is what happened Weekend hiking from last ni… |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `url` | text | Yes | One public HTTP or HTTPS URL. Example: `https://example.org/`. Full link: `https://example.org/`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one web page object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `url` | link | Requested URL including the query, without the fragment. | `compact` | Yes |
| `final_url` | link | Final address. | `compact` | Yes |
| `title` | text | Page title. | `compact` | Yes |
| `description` | text | Page description. | `standard` | Yes |
| `markdown` | text | Page Markdown, including any navigation. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Yes |
| `html` | text | Processed page HTML. Long text: the compact view keeps the first 500 characters and says so in `warnings`. | `compact` | Not provided here |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 669 B, `standard` 2.8 KB, `full` 2.8 KB (measured on the response recorded 2026-12-17 23:38 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0010, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0010 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-28 15:23 UTC, under price book 192, in effect since 2026-12-28 09:47 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/web/pages/get" \
  --data-urlencode "url=https://example.org/" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.web.pages.get(url="https://example.org/")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.web.pages.get({ url: "https://example.org/" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call web.pages.get url=https://example.org/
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

Add this to your MCP client, then ask your agent to call `web.pages.get`.

## Responses

### 200

From a response recorded 2026-12-17 23:38 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 3.1 KB in the standard view (1.0 KB compact, 3.1 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "10a3e130-1fde-4cbb-9ab7-e02e578acbc8",
  "data": {
    "item": {
      "url": "https://www.dataxapi.com/examples/1869944981249810",
      "final_url": "https://www.dataxapi.com/examples/1566172220986998",
      "title": "I tried weekend hiking for 30 days. Here is what happened",
      "description": null,
      "markdown": "# I tried weekend hiking for 30 days. Here is what happened\n\nWeekend hiking from last night, no filter. Settings in the comments."
    }
  },
  "warnings": [],
  "meta": {
    "capability": "web.pages.get",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:38:14.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "html": "capability" },
    "billing": {
      "amount": "0.001",
      "currency": "USD",
      "balance_after": "9.999"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "85500645-0fad-49ee-8d18-22bba2067ebe",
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
  "request_id": "8e4b8b17-e8b4-45a5-9fe8-16ef8d728335",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.001",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.001). Top up at top_up_url: $10 at least, about 10,000 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.001）。到 top_up_url 充值：最低 $10，按这次的价格约够 10,000 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "6316be68-e3a5-4069-8463-29a0dcc12f67",
  "message": "The object does not exist, is private or was deleted",
  "message_zh": "对象不存在、私密或已删除",
  "charged": true,
  "amount": "0.001",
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
  "request_id": "db35fb6d-7d81-439c-b63c-487f22790da9",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/web/pages/get.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `web.pages.get`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/web/pages/get.md and help me use the DataXAPI endpoint web.pages.get (URL to Markdown).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fweb%2Fpages%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20web.pages.get%20%28URL%20to%20Markdown%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fweb%2Fpages%2Fget.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20web.pages.get%20%28URL%20to%20Markdown%29.)

## Related

Part of DataXAPI's Web search and scraping data. The same key also works for: Social media, Creators, Ads, E-commerce, SEO and website traffic, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Web search and scraping data on other platforms: [DuckDuckGo search results](https://dataxapi.com/apis/duckduckgo/results/search/), [Brave search results](https://dataxapi.com/apis/brave/results/search/), [Google search with page text](https://dataxapi.com/apis/google_search/sources/search/), [Google search results](https://dataxapi.com/apis/google_search/results/search/), [Google Images search](https://dataxapi.com/apis/google_search/images/search/), [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search/), [Google Patents search](https://dataxapi.com/apis/google_search/patents/search/), [Baidu search results](https://dataxapi.com/apis/baidu/results/search/), [Google local results](https://dataxapi.com/apis/google_search/local_results/search/), [Google News search](https://dataxapi.com/apis/google_search/news/search/), [Google Flights search](https://dataxapi.com/apis/google_search/flights/search/), [Google Flights price calendar](https://dataxapi.com/apis/google_search/flights/calendar/list/), [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search/), [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get/), [Google SERP](https://dataxapi.com/apis/google_search/full/results/search/), [Bing SERP](https://dataxapi.com/apis/bing/full/results/search/), [Naver search results](https://dataxapi.com/apis/naver/results/search/), [Yahoo search results](https://dataxapi.com/apis/yahoo/results/search/), [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list/), [Bing web results](https://dataxapi.com/apis/bing/results/search/), [Google Videos search](https://dataxapi.com/apis/google_search/videos/search/)

Web endpoints: [URL to Markdown](https://dataxapi.com/apis/web/pages/get/), [Web page HTML](https://dataxapi.com/apis/web/html/get/), [Site crawl](https://dataxapi.com/apis/web/pages/list/), [Site URL discovery](https://dataxapi.com/apis/web/urls/list/), [Web search](https://dataxapi.com/apis/web/results/search/), [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get/), [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get/), [Full-page screenshot](https://dataxapi.com/apis/web/screenshots/get/), [Relevant passages from many pages](https://dataxapi.com/apis/web/pages/passages/list/), [Extract fields from a web page](https://dataxapi.com/apis/web/pages/records/list/)

How-to guides and answers: [How to find the pages AI cites and read them in full](https://dataxapi.com/guides/read-the-pages-ai-assistants-cite/), [How to check whether AI recommends your brand, with an API](https://dataxapi.com/answers/check-if-ai-recommends-your-brand/), [Track your brand in Doubao, DeepSeek, Yuanbao and Qwen](https://dataxapi.com/answers/track-your-brand-in-chinese-ai-assistants/), [Web search API for AI agents: how to choose, and prices](https://dataxapi.com/answers/web-search-api-for-ai-agents/), [URL to Markdown API: web pages as text an AI can read](https://dataxapi.com/answers/url-to-markdown-api/), [Website screenshot API: a full page from a URL](https://dataxapi.com/answers/website-screenshot-api/)

Related: [All Web endpoints](https://dataxapi.com/apis/web/), [Web search and scraping data](https://dataxapi.com/categories/web-search/), [The web page object's fields](https://dataxapi.com/docs/objects/web_page/)

## Questions

### How much does the URL to Markdown API cost?

$0.0010 per call. The most one call can cost is $0.0010.

### When am I not charged?

Errors and timeouts are not charged.

### What happens if the object does not exist?

The answer is 404 not_found. charged and amount in the body say what this one cost. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2026-12-28 15:23 UTC. Catalog revision 1de0c4eb5998179e. [HTML version](https://dataxapi.com/apis/web/pages/get/)
