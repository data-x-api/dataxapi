# Similarweb website traffic API

Look up a website's monthly visits, three-month trend, top countries, global rank, bounce rate and visit time by domain, with search, social and AI channel shares. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/similarweb/sites/metrics`
- ID: `similarweb.sites.metrics`
- Also known as: website traffic, Similarweb website traffic, website traffic trend, website visitors by country
- Price: $0.0020 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 1 object, one estimated site visits object
- Returns estimated site visits, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=similarweb.sites.metrics&params=%7B%22domain%22%3A%22example.org%22%7D)
- In Chinese: [Similarweb 网站流量估算 API](https://dataxapi.com/zh/apis/similarweb/sites/metrics/)

## What you get

The first 8 rows of a response recorded 2026-12-17 23:39 UTC.

| Field | Value |
| --- | --- |
| snapshot | 2026-11-01 |
| monthly_visits | 10,411,768 |
| direct_share | 32.9% |
| organic_search_share | 50.3% |
| paid_search_share | 0.0% |
| referral_share | 6.0% |
| global_rank | 5,762 |
| bounce_rate | 45.4% |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `domain` | text | Yes | Only the website's domain, such as example.com, without https:// or a path. Figures are for the whole site; a single page cannot be looked up. Example: `example.org`. |
| `view` | text |  | How much of each item to return. All three cost the same. Values: `compact`, `standard` (default), `full`. |
| `fields` | list of text |  | Return only these fields. Each by its path, such as `author.name`. |

Budget a repeat ranking check

Use query=coffee grinder, region=US, lang=en. Use one default device group and omit device. Restart daily in the same time zone and follow the cursor for page two if present. Keep page and position. Compare the first organic occurrence of the domain in retrieval order and record coverage if absent. Report search calls, monthly search volume and site visits separately. Use prompt and country for AI Overviews. A no_answer status counts as a result. Optional quantities cover the entire period. Enter 0 to skip.

Site traffic only · https://github.com/data-x-api/seo-research-skills/blob/main/skills/bulk-website-traffic/scripts/site_traffic.py

Google search results (google_search.results.search) · Keywords × Regions × Device groups (1 only) × Depth (1–2) × Days · $0.0009/page · empty result budget $0.0009 · cap $0.0009 per call

Optional · Google AI Overviews (google_search.ai_overviews.get) · AI Overview calls · $0.00192/call · cap $0.00192 per call

Optional · Keywords a site ranks for (seo.domains.ranked_keywords.list) · Ranked keyword pages · $0.065/page · empty result budget $0.065 · cap $0.065 per call

Optional · Backlinks of a site or page in detail (seo.backlinks.list) · Backlink calls · $0.05/call · empty result budget $0.05 · cap $0.05 per call

Optional · Similarweb website traffic (similarweb.sites.metrics) · Site traffic calls · $0.002/call · not-found budget $0.002 · cap $0.002 per call

Default estimate $0.0009. Upper bound $0.0009. Fetch one page per call until the cursor ends. Only the listed empty and not-found outcomes replace regular charges. Check receipts for actual charges. Local estimate only, no requests or scheduling.

## Returned fields

`data.item` is one estimated site visits object. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `domain` | text | Domain. | `compact` | Yes |
| `snapshot` | time | Reporting month. | `compact` | Yes |
| `monthly_visits` | number | Estimated monthly visits. | `compact` | Yes |
| `direct_share` | number | Direct visit share (0 to 1). | `standard` | Yes |
| `organic_search_share` | number | Organic search share (0 to 1). | `standard` | Yes |
| `paid_search_share` | number | Paid search share (0 to 1). | `standard` | Yes |
| `referral_share` | number | Referral share (0 to 1). | `standard` | Yes |
| `global_rank` | integer | Global rank. | `compact` | Yes |
| `bounce_rate` | number | Bounce rate (0 to 1). | `compact` | Yes |
| `pages_per_visit` | number | Pages per visit. | `compact` | Yes |
| `visit_seconds` | number | Average visit duration in seconds. | `compact` | Yes |
| `visits_history` | list of object | Estimated visits in each recent month, oldest first, usually the last three. | `compact` | Yes |
| `visits_history[].month` | text | Month, such as 2026-11. | `compact` | Yes |
| `visits_history[].visits` | number | Estimated visits in the month. | `compact` | Yes |
| `top_countries` | list of object | The countries or regions that send the most visits, largest first, five at most. | `compact` | Yes |
| `top_countries[].country` | text | Country or region name. | `compact` | Yes |
| `top_countries[].code` | text | Two-letter uppercase country or region code. | `compact` | Yes |
| `top_countries[].share` | number | Share of all visits (0 to 1). | `compact` | Yes |
| `country_code` | text | Two-letter code of the main country or region, the one country_rank is for. | `compact` | Yes |
| `country_rank` | integer | Rank in the main country or region. | `compact` | Yes |
| `category` | text | Site category, as group/category. | `compact` | Yes |
| `category_rank` | integer | Rank in its category. | `compact` | Yes |
| `organic_social_share` | number | Organic social share (0 to 1). | `standard` | Yes |
| `paid_social_share` | number | Paid social share (0 to 1). | `standard` | Yes |
| `display_ads_share` | number | Display ads share (0 to 1). | `standard` | Yes |
| `email_share` | number | Email share (0 to 1). | `standard` | Yes |
| `affiliate_share` | number | Affiliate share (0 to 1). | `standard` | Yes |
| `gen_ai_share` | number | Share from AI chat tools (0 to 1). | `standard` | Yes |
| `top_keywords` | list of object | The search terms that bring the most traffic, five at most. | `standard` | Yes |
| `top_keywords[].keyword` | text | Search term. | `standard` | Yes |
| `top_keywords[].volume` | integer | Estimated search volume. | `standard` | Yes |
| `top_keywords[].cpc_usd` | number | Cost per click in USD. | `standard` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 821 B, `standard` 1.5 KB, `full` 1.5 KB (measured on the response recorded 2026-12-17 23:39 UTC).

## Paging

One object per call: there is nothing to page.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0020, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0020 (send `X-Max-Price` to refuse anything above your own limit) |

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
curl -G "https://api.dataxapi.com/v1/similarweb/sites/metrics" \
  --data-urlencode "domain=example.org" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.similarweb.sites.metrics(domain="example.org")
print(result["data"]["item"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.similarweb.sites.metrics({ domain: "example.org" });
console.log(result.data.item);
```

### CLI

```bash
dataxapi call similarweb.sites.metrics domain=example.org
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

Add this to your MCP client, then ask your agent to call `similarweb.sites.metrics`.

## Responses

### 200

From a response recorded 2026-12-17 23:39 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 1.8 KB in the standard view (1.1 KB compact, 1.8 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "08701e37-5cce-4f02-921f-610e79cefc27",
  "data": {
    "item": {
      "domain": "example.org",
      "snapshot": "2026-11-01T00:00:00.000Z",
      "monthly_visits": 10411768,
      "direct_share": 0.3288004864966133,
      "organic_search_share": 0.503302666580568,
      "paid_search_share": 0.00007051531352093819,
      "referral_share": 0.059661099206978235,
      "global_rank": 5762,
      "bounce_rate": 0.45444815795485766,
      "pages_per_visit": 2.7881309558618184,
      "visit_seconds": 137.6975695044914,
      "visits_history": [
        { "month": "2026-09", "visits": 10535583 },
        { "month": "2026-10", "visits": 11209673 },
        // … 1 more
      ],
      "top_countries": [
        {
          "country": "United States",
          "code": "US",
          "share": 0.16783162465651272
        },
        {
          "country": "United Kingdom",
          "code": "GB",
          "share": 0.11427232019343711
        },
        // … 3 more
      ],
      "country_code": "US",
      "country_rank": 7517,
      "category": "computers_electronics_and_technology/programming_and_developer_software",
      "category_rank": 173,
      "organic_social_share": 0.036365666667312585,
      "paid_social_share": 0.00011363208118959846,
      "display_ads_share": 0.0005215106524874367,
      "email_share": 0.003335523818985849,
      "affiliate_share": 0.000004606046345425813,
      "gen_ai_share": 0.06782429313599832,
      "top_keywords": [
        { "keyword": "example domain", "volume": 1706850, "cpc_usd": 1.08 },
        { "keyword": "example org", "volume": 487880, "cpc_usd": 1.54 },
        // … 3 more
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "similarweb.sites.metrics",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:35.000Z",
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

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "e765b03f-c91b-4077-89ba-c5047580f672",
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
  "request_id": "b2da6e12-1a41-4758-a5ce-bb206acd28f7",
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

### 404

An example written to the specification, not a recorded response.

```json
{
  "code": "not_found",
  "request_id": "067b135c-4f45-45bb-8ffa-991a6ac2c4c8",
  "message": "The object does not exist, is private or was deleted",
  "message_zh": "对象不存在、私密或已删除",
  "charged": true,
  "amount": "0.002",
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
  "request_id": "7e611cdb-288e-4b89-8e76-1c45245f842a",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/similarweb/sites/metrics.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `similarweb.sites.metrics`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/similarweb/sites/metrics.md and help me use the DataXAPI endpoint similarweb.sites.metrics (Similarweb website traffic).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fsimilarweb%2Fsites%2Fmetrics.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20similarweb.sites.metrics%20%28Similarweb%20website%20traffic%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fsimilarweb%2Fsites%2Fmetrics.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20similarweb.sites.metrics%20%28Similarweb%20website%20traffic%29.)

## Related

Part of DataXAPI's SEO and website traffic data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More SEO and website traffic data on other platforms: [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Ahrefs domain rating and organic traffic](https://dataxapi.com/apis/ahrefs/domains/metrics/), [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list/), [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list/), [Ahrefs keyword ideas and difficulty bands](https://dataxapi.com/apis/ahrefs/keywords/related/), [Bulk keyword volume and difficulty](https://dataxapi.com/apis/seo/keywords/metrics/list/), [Long-tail keyword suggestions](https://dataxapi.com/apis/seo/keywords/suggestions/list/), [Pages of a site with Google traffic](https://dataxapi.com/apis/seo/domains/pages/list/), [Backlinks of a site or page in detail](https://dataxapi.com/apis/seo/backlinks/list/), [Search competitors of a site](https://dataxapi.com/apis/seo/domains/competitors/list/), [Keyword gap between two sites](https://dataxapi.com/apis/seo/domains/keyword_gap/list/), [Referring domains of a site](https://dataxapi.com/apis/seo/domains/referring_domains/list/), [Anchor text of a site's backlinks](https://dataxapi.com/apis/seo/domains/anchors/list/), [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get/), [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get/), [Baidu Index of a keyword for one day](https://dataxapi.com/apis/baidu/keywords/index/get/), [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/), [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/), [AI search volume](https://dataxapi.com/apis/ai_search/keywords/volume/get/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/), [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list/), [Ahrefs keyword difficulty and volume](https://dataxapi.com/apis/ahrefs/keywords/metrics/), [Semrush domain overview](https://dataxapi.com/apis/semrush/domains/metrics/), [Semrush keyword research](https://dataxapi.com/apis/semrush/keywords/metrics/)

Similarweb endpoints: [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics/), [Similarweb similar sites](https://dataxapi.com/apis/similarweb/sites/related/), [Similarweb website audience demographics](https://dataxapi.com/apis/similarweb/sites/audience/get/)

How-to guides and answers: [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call/), [Website traffic API: total visits vs search traffic](https://dataxapi.com/answers/website-traffic-api/)

Related: [All Similarweb endpoints](https://dataxapi.com/apis/similarweb/), [SEO and website traffic data](https://dataxapi.com/categories/seo/), [The estimated site visits object's fields](https://dataxapi.com/docs/objects/site_traffic/)

## Questions

### How much does the Similarweb website traffic API cost?

$0.0020 per call. The most one call can cost is $0.0020.

### When am I not charged?

Errors and timeouts are not charged.

### What happens if the object does not exist?

The answer is 404 not_found. charged and amount in the body say what this one cost. reason says which: not_found (it does not exist) or private_or_deleted.

---

Last checked 2027-01-02 06:34 UTC. Catalog revision b69f90945cac4a0f. [HTML version](https://dataxapi.com/apis/similarweb/sites/metrics/)
