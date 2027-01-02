# Semrush keyword research API

Get Semrush data on one keyword: monthly searches, difficulty, cost per click, ad competition and intent, with up to 30 related keywords and 30 questions, each with its volume and difficulty. It takes about 6 seconds: the quick way to look up one keyword. One object a call; $0.0080 per call. Errors, timeouts and objects that do not exist are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/semrush/keywords/metrics`
- ID: `semrush.keywords.metrics`
- Also known as: Semrush keyword difficulty, Semrush search volume, Semrush keyword overview
- Price: $0.0080 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one keyword metrics object
- Returns keyword metrics, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=semrush.keywords.metrics&params=%7B%22keyword%22%3A%22ceramic+mug%22%7D)
- In Chinese: [Semrush 关键词数据 API](https://dataxapi.com/zh/apis/semrush/keywords/metrics/)

## What you get

The first 6 rows of a response recorded 2026-12-26 07:35 UTC.

| Field | Value |
| --- | --- |
| volume | 49,500 |
| difficulty | 46 |
| cpc_usd | 0.54 |
| referring_domains_median | 14 |
| competition | 1 |
| intents[] | informational |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `keyword` | text | Yes | One keyword a call. Example: `ceramic mug`. |
| `region` | text |  | Two uppercase country or region letters, default US; 100 are supported. Example: `GB`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

## Returned fields

`data.item` is one keyword metrics object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `keyword` | text | The keyword. | `compact` | Yes |
| `region` | text | Country or region the figures are for, two uppercase letters. | `compact` | Yes |
| `volume` | integer | Monthly searches. | `compact` | Yes |
| `difficulty` | integer | How hard it is to rank in the organic top 10, 0 to 100. | `compact` | Yes |
| `cpc_usd` | number | Average cost per click of a search ad, in US dollars. | `compact` | Yes |
| `referring_domains_needed` | integer | About how many websites must link to a page for it to reach the top 10. | `compact` | Not provided here |
| `referring_domains_median` | integer | Median number of websites linking to the pages that rank now. | `compact` | Yes |
| `competition` | number | Competition among advertisers, 0 to 1. | `compact` | Yes |
| `competition_level` | text | Competition among advertisers: low, medium or high. Values: `low`, `medium`, `high`. | `compact` | Not provided here |
| `bid_low_usd` | number | Low end of what advertisers bid to be above the results, in US dollars. | `standard` | Not provided here |
| `bid_high_usd` | number | High end of what advertisers bid to be above the results, in US dollars. | `standard` | Not provided here |
| `monthly` | list of object | Searches in each of the last 12 months, the oldest first. | `standard` | Not provided here |
| `monthly[].month` | text | Year and month, such as 2026-11. | `standard` | Not provided here |
| `monthly[].volume` | integer | Searches that month. | `standard` | Not provided here |
| `intents` | list of text | Search intent: informational, navigational, commercial or transactional. Values: `informational`, `navigational`, `commercial`, `transactional`. | `compact` | Yes |
| `related_keywords` | list of object | Related keywords, up to 30, the most searched first. | `compact` | Yes |
| `related_keywords[].keyword` | text | Keyword. | `compact` | Yes |
| `related_keywords[].volume` | integer | Monthly searches. | `compact` | Yes |
| `related_keywords[].difficulty` | integer | Difficulty, 0 to 100; null where there is no figure. | `compact` | Yes |
| `questions` | list of object | Questions people search, up to 30, the most searched first. | `compact` | Yes |
| `questions[].keyword` | text | Keyword. | `compact` | Yes |
| `questions[].volume` | integer | Monthly searches. | `compact` | Yes |
| `questions[].difficulty` | integer | Difficulty, 0 to 100; null where there is no figure. | `compact` | Yes |
| `updated_at` | time | When the figures were updated. | `compact` | Not provided here |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 4.8 KB, `standard` 4.8 KB, `full` 4.8 KB (measured on the response recorded 2026-12-26 07:35 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0080, once per call |
| The object does not exist (404) | not charged |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0080 (send `X-Max-Price` to refuse anything above your own limit) |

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
curl -G "https://api.dataxapi.com/v1/semrush/keywords/metrics" \
  --data-urlencode "keyword=ceramic mug" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.semrush.keywords.metrics(keyword="ceramic mug")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.semrush.keywords.metrics({ keyword: "ceramic mug" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call semrush.keywords.metrics 'keyword=ceramic mug'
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

Add this to your MCP client, then ask your agent to call `semrush.keywords.metrics`.

## Responses

### 200

From a response recorded 2026-12-26 07:35 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 5.3 KB in the standard view (5.3 KB compact, 5.3 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "a484c63d-f6b5-46f5-bd63-0c889f0c064d",
  "data": {
    "item": {
      "keyword": "ceramic mug",
      "region": "US",
      "volume": 49500,
      "difficulty": 46,
      "cpc_usd": 0.54,
      "referring_domains_median": 14,
      "competition": 1,
      "intents": ["informational", "commercial"],
      "related_keywords": [
        {
          "keyword": "green ceramic mug",
          "volume": 135000,
          "difficulty": 43
        },
        {
          "keyword": "green ceramic mug",
          "volume": 49500,
          "difficulty": 46
        },
        // … 28 more
      ],
      "questions": [
        {
          "keyword": "what is ceramic mug",
          "volume": 1000,
          "difficulty": 48
        },
        { "keyword": "what is ceramic mug", "volume": 720, "difficulty": 6 },
        // … 28 more
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "semrush.keywords.metrics",
    "result_status": "complete",
    "fetched_at": "2026-12-26T07:35:39.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "referring_domains_needed": "capability",
      "updated_at": "capability",
      "competition_level": "capability",
      "bid_low_usd": "capability",
      "bid_high_usd": "capability",
      "monthly": "capability"
    },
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
  "request_id": "6e5d09d3-86fc-44dc-a9fc-21d0b5650849",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["keyword is required"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "41cde3b2-6dda-448b-95ee-38ea110638d3",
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
  "request_id": "abf60f77-5576-42cd-8f37-84d3baf07658",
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
  "request_id": "255406c8-2489-4db5-9930-676ad5f305c6",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/semrush/keywords/metrics.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `semrush.keywords.metrics`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/semrush/keywords/metrics.md and help me use the DataXAPI endpoint semrush.keywords.metrics (Semrush keyword research).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fsemrush%2Fkeywords%2Fmetrics.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20semrush.keywords.metrics%20%28Semrush%20keyword%20research%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fsemrush%2Fkeywords%2Fmetrics.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20semrush.keywords.metrics%20%28Semrush%20keyword%20research%29.)

## Related

Part of DataXAPI's SEO and website traffic data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More SEO and website traffic data on other platforms: [Bulk keyword volume and difficulty](https://dataxapi.com/apis/seo/keywords/metrics/list/), [Long-tail keyword suggestions](https://dataxapi.com/apis/seo/keywords/suggestions/list/), [Ahrefs keyword difficulty and volume](https://dataxapi.com/apis/ahrefs/keywords/metrics/), [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics/), [Ahrefs domain rating and organic traffic](https://dataxapi.com/apis/ahrefs/domains/metrics/), [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list/), [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list/), [Ahrefs keyword ideas and difficulty bands](https://dataxapi.com/apis/ahrefs/keywords/related/), [Pages of a site with Google traffic](https://dataxapi.com/apis/seo/domains/pages/list/), [Backlinks of a site or page in detail](https://dataxapi.com/apis/seo/backlinks/list/), [Search competitors of a site](https://dataxapi.com/apis/seo/domains/competitors/list/), [Keyword gap between two sites](https://dataxapi.com/apis/seo/domains/keyword_gap/list/), [Referring domains of a site](https://dataxapi.com/apis/seo/domains/referring_domains/list/), [Anchor text of a site's backlinks](https://dataxapi.com/apis/seo/domains/anchors/list/), [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get/), [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get/), [Baidu Index of a keyword for one day](https://dataxapi.com/apis/baidu/keywords/index/get/), [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/), [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/), [AI search volume](https://dataxapi.com/apis/ai_search/keywords/volume/get/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/), [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list/), [Similarweb similar sites](https://dataxapi.com/apis/similarweb/sites/related/), [Similarweb website audience demographics](https://dataxapi.com/apis/similarweb/sites/audience/get/)

Semrush endpoints: [Semrush domain overview](https://dataxapi.com/apis/semrush/domains/metrics/), [Semrush keyword research](https://dataxapi.com/apis/semrush/keywords/metrics/)

How-to guides and answers: [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call/)

Related: [All Semrush endpoints](https://dataxapi.com/apis/semrush/), [SEO and website traffic data](https://dataxapi.com/categories/seo/), [The keyword metrics object's fields](https://dataxapi.com/docs/objects/keyword_metrics/)

## Questions

### How much does the Semrush keyword research API cost?

$0.0080 per call. The most one call can cost is $0.0080.

### When am I not charged?

Errors, timeouts and objects that do not exist are not charged.

### What happens if the object does not exist?

The answer is 404 not_found and nothing is charged. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/semrush/keywords/metrics/)
