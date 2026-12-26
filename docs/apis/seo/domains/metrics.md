# Domain rating and organic traffic API

Look up a domain's rating (DR), monthly organic traffic, traffic value, backlinks and referring domains in one call. One object a call; $0.0075 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/seo/domains/metrics`
- ID: `seo.domains.metrics`
- Also known as: domain rating, domain authority and traffic
- Price: $0.0075 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one domain rating and traffic object
- Returns domain rating and traffic, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=seo.domains.metrics&params=%7B%22domain%22%3A%22example.org%22%7D)
- In Chinese: [域名权重与自然流量 API](https://dataxapi.com/zh/apis/seo/domains/metrics/)

## What you get

The first 5 rows of a response recorded 2026-12-18 06:59 UTC.

| Field | Value |
| --- | --- |
| domain_rating | 97 |
| monthly_traffic | 39,012,791 |
| backlinks | 5,318,757,469 |
| referring_domains | 2,772,888 |
| traffic_value_usd | 25,935,644 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `domain` | text | Yes | A website's domain, such as example.com. Example: `example.org`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one domain rating and traffic object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `domain` | text | Domain. | `compact` | Yes |
| `domain_rating` | number | Domain rating. | `compact` | Yes |
| `monthly_traffic` | number | Estimated monthly organic traffic. | `compact` | Yes |
| `backlinks` | integer | Backlinks. | `compact` | Yes |
| `referring_domains` | integer | Referring domains. | `compact` | Yes |
| `traffic_value_usd` | number | Estimated monthly traffic value in USD. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 151 B, `standard` 151 B, `full` 151 B (measured on the response recorded 2026-12-18 06:59 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0075, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0075 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2026-12-26 06:23 UTC, under price book 169, in effect since 2026-12-26 03:39 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/seo/domains/metrics" \
  --data-urlencode "domain=example.org" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.seo.domains.metrics(domain="example.org")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.seo.domains.metrics({ domain: "example.org" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call seo.domains.metrics domain=example.org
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

Add this to your MCP client, then ask your agent to call `seo.domains.metrics`.

## Responses

### 200

From a response recorded 2026-12-18 06:59 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 468 B in the standard view (468 B compact, 468 B full).

```jsonc
{
  "code": "ok",
  "request_id": "a00c1b71-ac1b-4b01-9da8-78aba0a9af16",
  "data": {
    "item": {
      "domain": "example.org",
      "domain_rating": 97,
      "monthly_traffic": 39012791,
      "backlinks": 5318757469,
      "referring_domains": 2772888,
      "traffic_value_usd": 25935644
    }
  },
  "warnings": [],
  "meta": {
    "capability": "seo.domains.metrics",
    "result_status": "complete",
    "fetched_at": "2026-12-18T06:59:52.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.0075",
      "currency": "USD",
      "balance_after": "9.9925"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "04d9e8a1-6ba2-4082-b48a-4f0cde714ab7",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["domain is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "d9020af3-d26d-42c5-8676-1860f1d4a78b",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.0075",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.0075). Top up at top_up_url: $10 at least, about 1,333 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.0075）。到 top_up_url 充值：最低 $10，按这次的价格约够 1,333 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "fffa7828-3c72-47fd-954e-635f09b49c38",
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
  "request_id": "9b2c36cb-4970-4c9f-a97a-9807e6ecd588",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/seo/domains/metrics.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `seo.domains.metrics`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/seo/domains/metrics.md and help me use the DataXAPI endpoint seo.domains.metrics (Domain rating and organic traffic).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fseo%2Fdomains%2Fmetrics.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20seo.domains.metrics%20%28Domain%20rating%20and%20organic%20traffic%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fseo%2Fdomains%2Fmetrics.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20seo.domains.metrics%20%28Domain%20rating%20and%20organic%20traffic%29.)

## Related

Part of DataXAPI's Search and SEO data. The same key also works for: Social media, Creators, Ads, E-commerce, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More Search and SEO data on other platforms: [URL to Markdown](https://dataxapi.com/apis/web/pages/get/), [Web page HTML](https://dataxapi.com/apis/web/html/get/), [Site crawl](https://dataxapi.com/apis/web/pages/list/), [Site URL discovery](https://dataxapi.com/apis/web/urls/list/), [Web search](https://dataxapi.com/apis/web/results/search/), [DuckDuckGo search results](https://dataxapi.com/apis/duckduckgo/results/search/), [Brave search results](https://dataxapi.com/apis/brave/results/search/), [Google search with page text](https://dataxapi.com/apis/google_search/sources/search/), [Google search results](https://dataxapi.com/apis/google_search/results/search/), [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google Images search](https://dataxapi.com/apis/google_search/images/search/), [Google Scholar search](https://dataxapi.com/apis/google_search/scholar/search/), [Google Patents search](https://dataxapi.com/apis/google_search/patents/search/), [Baidu search results](https://dataxapi.com/apis/baidu/results/search/), [Google local results](https://dataxapi.com/apis/google_search/local_results/search/), [Google News search](https://dataxapi.com/apis/google_search/news/search/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics/), [Google SERP](https://dataxapi.com/apis/google_search/full/results/search/), [Bing SERP](https://dataxapi.com/apis/bing/full/results/search/), [Naver search results](https://dataxapi.com/apis/naver/results/search/), [Yahoo search results](https://dataxapi.com/apis/yahoo/results/search/), [Full-page screenshot](https://dataxapi.com/apis/web/screenshots/get/), [Google redirect link resolver](https://dataxapi.com/apis/google_search/links/list/), [AI search volume](https://dataxapi.com/apis/ai_search/keywords/volume/get/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Similarweb similar sites](https://dataxapi.com/apis/similarweb/sites/related/)

SEO data endpoints: [Domain rating and organic traffic](https://dataxapi.com/apis/seo/domains/metrics/), [Backlinks of a domain](https://dataxapi.com/apis/seo/domains/backlinks/list/), [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list/), [Keyword ideas and difficulty](https://dataxapi.com/apis/seo/keywords/related/)

How-to guides and answers: [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call/), [Website traffic API: total visits vs search traffic](https://dataxapi.com/answers/website-traffic-api/)

Related: [All SEO data endpoints](https://dataxapi.com/apis/seo/), [Search and SEO data](https://dataxapi.com/categories/search-seo/), [The domain rating and traffic object's fields](https://dataxapi.com/docs/objects/domain_metrics/)

## Questions

### How much does the Domain rating and organic traffic API cost?

$0.0075 per call. The most one call can cost is $0.0075.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2026-12-26 06:23 UTC. Catalog revision bcc5f20474afd972. [HTML version](https://dataxapi.com/apis/seo/domains/metrics/)
