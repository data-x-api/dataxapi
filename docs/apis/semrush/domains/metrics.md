# Semrush domain overview API

Look up a domain's Semrush overview in one call: Authority Score, organic and paid traffic and keywords, traffic value, backlinks, referring domains, AI visibility and its top 10 keywords. One object a call; $0.0080 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/semrush/domains/metrics`
- ID: `semrush.domains.metrics`
- Also known as: Semrush domain overview, Semrush authority score, Semrush traffic checker
- Price: $0.0080 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one domain seo overview object
- Returns domain seo overview, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=semrush.domains.metrics&params=%7B%22domain%22%3A%22example.org%22%7D)
- In Chinese: [Semrush 网站总览 API](https://dataxapi.com/zh/apis/semrush/domains/metrics/)

## What you get

The first 2 rows of a response recorded 2026-12-26 07:32 UTC.

| position | volume | traffic | difficulty | cpc_usd |
| --- | --- | --- | --- | --- |
| 1 | 1,500,000 | 1,200,000 | 91 | 3.44 |
| 1 | 1,220,000 | 161,040 | 42 | 0.01 |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `domain` | text | Yes | The website's main domain, such as example.com, without https:// or a path. For a subdomain only authority and links are given; search figures are null. Example: `example.org`. |
| `region` | text |  | Two uppercase country or region letters, default US; 100 are supported. Example: `GB`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one domain seo overview object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `domain` | text | The domain asked about. | `compact` | Yes |
| `region` | text | Country or region the search figures are for, two uppercase letters. | `compact` | Yes |
| `authority_score` | integer | Authority Score, 0 to 100. | `compact` | Yes |
| `organic_traffic` | integer | Estimated monthly visits from organic search. | `compact` | Yes |
| `organic_keywords` | integer | Keywords it ranks for organically. | `compact` | Yes |
| `organic_traffic_value_usd` | number | What that organic traffic would cost a month as ads, in US dollars. | `compact` | Yes |
| `paid_traffic` | integer | Estimated monthly visits from search ads. | `compact` | Yes |
| `paid_keywords` | integer | Keywords it buys search ads on. | `compact` | Yes |
| `paid_traffic_cost_usd` | number | Estimated monthly spend on search ads, in US dollars. | `compact` | Yes |
| `backlinks` | integer | Backlinks. | `compact` | Yes |
| `follow_backlinks` | integer | Follow backlinks. | `standard` | Yes |
| `nofollow_backlinks` | integer | Nofollow backlinks. | `standard` | Yes |
| `referring_domains` | integer | Websites that link to it. | `compact` | Yes |
| `ai_visibility` | integer | Visibility score in AI answers, 0 to 100. | `compact` | Yes |
| `top_region` | text | Country or region that brings it the most organic traffic, two uppercase letters. | `compact` | Yes |
| `top_keywords` | list of object | The organic keywords that bring the most traffic, up to 10. | `compact` | Yes |
| `top_keywords[].keyword` | text | Keyword. | `compact` | Yes |
| `top_keywords[].position` | integer | Organic position. | `compact` | Yes |
| `top_keywords[].volume` | integer | Monthly searches. | `compact` | Yes |
| `top_keywords[].traffic` | integer | Estimated monthly visits it brings. | `compact` | Yes |
| `top_keywords[].difficulty` | integer | Difficulty, 0 to 100. | `compact` | Yes |
| `top_keywords[].cpc_usd` | number | Average cost per click, in US dollars. | `standard` | Yes |
| `top_keywords[].intents` | list of text | Search intent. Values: `informational`, `navigational`, `commercial`, `transactional`. | `standard` | Yes |
| `top_keywords[].url` | link | The page that ranks. | `compact` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 1.2 KB, `standard` 1.5 KB, `full` 1.5 KB (measured on the response recorded 2026-12-26 07:32 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0080, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0080 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2027-01-02 06:34 UTC, under price book 202, in effect since 2027-01-01 17:10 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/semrush/domains/metrics" \
  --data-urlencode "domain=example.org" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.semrush.domains.metrics(domain="example.org")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.semrush.domains.metrics({ domain: "example.org" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call semrush.domains.metrics domain=example.org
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

Add this to your MCP client, then ask your agent to call `semrush.domains.metrics`.

## Responses

### 200

From a response recorded 2026-12-26 07:32 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 1.9 KB in the standard view (1.5 KB compact, 1.9 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "aa748909-e038-4973-80fa-f6a465ead18b",
  "data": {
    "item": {
      "domain": "example.org",
      "region": "US",
      "authority_score": 100,
      "organic_traffic": 16989973,
      "organic_keywords": 6196703,
      "organic_traffic_value_usd": 27271148,
      "paid_traffic": 9860,
      "paid_keywords": 209,
      "paid_traffic_cost_usd": 69895,
      "backlinks": 5986692838,
      "follow_backlinks": 5132476648,
      "nofollow_backlinks": 846214518,
      "referring_domains": 4744151,
      "ai_visibility": 62,
      "top_region": "US",
      "top_keywords": [
        {
          "keyword": "example domain",
          "position": 1,
          "volume": 1500000,
          "traffic": 1200000,
          "difficulty": 91,
          "cpc_usd": 3.44,
          "intents": [],
          "url": "https://www.dataxapi.com/examples/1107501121939601"
        },
        {
          "keyword": "example org",
          "position": 1,
          "volume": 1220000,
          "traffic": 161040,
          "difficulty": 42,
          "cpc_usd": 0.01,
          "intents": ["navigational"],
          "url": "https://www.dataxapi.com/examples/1125779839944754"
        },
        // … 5 more
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "semrush.domains.metrics",
    "result_status": "complete",
    "fetched_at": "2026-12-26T07:32:20.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.008",
      "currency": "USD",
      "balance_after": "9.992"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "2221f84b-7a6d-46f5-872a-a3b86b070421",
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
  "request_id": "9a8c0a49-82ef-47dc-a9e3-8c21d2cce5ed",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.008",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.008). Top up at top_up_url: $10 at least, about 1,250 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.008）。到 top_up_url 充值：最低 $10，按这次的价格约够 1,250 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "71bc0c4a-5401-42aa-98a1-df8c3a46db1d",
  "message": "The object does not exist, is private or was deleted",
  "message_zh": "对象不存在、私密或已删除",
  "charged": true,
  "amount": "0.008",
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
  "request_id": "a848b5bf-5235-4b2d-90b8-3e234ce0cb66",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/semrush/domains/metrics.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `semrush.domains.metrics`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/semrush/domains/metrics.md and help me use the DataXAPI endpoint semrush.domains.metrics (Semrush domain overview).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fsemrush%2Fdomains%2Fmetrics.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20semrush.domains.metrics%20%28Semrush%20domain%20overview%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fsemrush%2Fdomains%2Fmetrics.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20semrush.domains.metrics%20%28Semrush%20domain%20overview%29.)

## Related

Part of DataXAPI's SEO and website traffic data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More SEO and website traffic data on other platforms: [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics/), [Ahrefs domain rating and organic traffic](https://dataxapi.com/apis/ahrefs/domains/metrics/), [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list/), [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list/), [Ahrefs keyword ideas and difficulty bands](https://dataxapi.com/apis/ahrefs/keywords/related/), [Bulk keyword volume and difficulty](https://dataxapi.com/apis/seo/keywords/metrics/list/), [Long-tail keyword suggestions](https://dataxapi.com/apis/seo/keywords/suggestions/list/), [Pages of a site with Google traffic](https://dataxapi.com/apis/seo/domains/pages/list/), [Backlinks of a site or page in detail](https://dataxapi.com/apis/seo/backlinks/list/), [Search competitors of a site](https://dataxapi.com/apis/seo/domains/competitors/list/), [Keyword gap between two sites](https://dataxapi.com/apis/seo/domains/keyword_gap/list/), [Referring domains of a site](https://dataxapi.com/apis/seo/domains/referring_domains/list/), [Anchor text of a site's backlinks](https://dataxapi.com/apis/seo/domains/anchors/list/), [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get/), [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get/), [Baidu Index of a keyword for one day](https://dataxapi.com/apis/baidu/keywords/index/get/), [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/), [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/), [AI search volume](https://dataxapi.com/apis/ai_search/keywords/volume/get/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/), [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list/), [Similarweb similar sites](https://dataxapi.com/apis/similarweb/sites/related/), [Similarweb website audience demographics](https://dataxapi.com/apis/similarweb/sites/audience/get/), [Ahrefs keyword difficulty and volume](https://dataxapi.com/apis/ahrefs/keywords/metrics/)

Semrush endpoints: [Semrush domain overview](https://dataxapi.com/apis/semrush/domains/metrics/), [Semrush keyword research](https://dataxapi.com/apis/semrush/keywords/metrics/)

How-to guides and answers: [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call/)

Related: [All Semrush endpoints](https://dataxapi.com/apis/semrush/), [SEO and website traffic data](https://dataxapi.com/categories/seo/), [The domain seo overview object's fields](https://dataxapi.com/docs/objects/domain_overview/)

## Questions

### How much does the Semrush domain overview API cost?

$0.0080 per call. The most one call can cost is $0.0080.

### When am I not charged?

Errors and timeouts are not charged.

### What happens if the object does not exist?

The answer is 404 not_found. charged and amount in the body say what this one cost. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/semrush/domains/metrics/)
