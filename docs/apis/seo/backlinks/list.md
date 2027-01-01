# Backlinks of a site or page in detail API

See who links to a site or one page: up to 100 linking sites, one link of each, with the referring page, anchor text, dofollow or not, first and last seen, the site's strength and a spam score. Up to 100 items a call; $0.0500 per call. Errors and timeouts are not charged.

- Endpoint: `GET https://api.dataxapi.com/v1/seo/backlinks/list`
- ID: `seo.backlinks.list`
- Also known as: backlinks, backlink checker, backlink details, backlinks of a page, dofollow backlinks, competitor backlink analysis
- Price: $0.0500 / call
- Live status is not on this page, which is a snapshot. Read it with `GET https://api.dataxapi.com/v1/catalog/status`
- Returns: 100 a page, everything in one answer, no paging
- Returns backlink, a preview structure that may still change
- [Run it in the Playground](https://dataxapi.com/console/playground/?capability=seo.backlinks.list&params=%7B%22domain%22%3A%22example.org%22%7D)
- In Chinese: [网站或网址的外链明细 API](https://dataxapi.com/zh/apis/seo/backlinks/list/)

## What you get

The first 8 rows of a response recorded 2026-12-26 09:22 UTC.

| Field | Value |
| --- | --- |
| links_from_domain | 17,256,843 |
| source_rank | 665 |
| page_rank | 847 |
| dofollow | true |
| link_type | anchor |
| spam_score | 0 |
| first_seen_at | 2024-07-09 10:42 UTC |
| last_seen_at | 2026-12-08 20:44 UTC |

## Parameters

| Parameter | Type | required | Description |
| --- | --- | --- | --- |
| `domain` | text | give exactly one of `domain`, `url` | A website's domain, such as example.com, for links to the whole site. Example: `example.org`. |
| `url` | text | give exactly one of `domain`, `url` | One page's URL, for links to that page alone. Example: `https://example.org/`. Full link: `https://example.org/`. |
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

`data.items` is a list of backlink objects. Preview: the structure may change, announced beforehand.

Three views: `compact` (the most used fields, long text cut short), `standard` (the default: every standard field) and `full` (adds `ext`, the platform's own fields). A field is in the view named and in every larger one.

| Field | Type | Description | From view | This endpoint |
| --- | --- | --- | --- | --- |
| `source_url` | link | Referring page. | `compact` | Yes |
| `target_url` | link | Target page. | `compact` | Yes |
| `title` | text | Title. | `compact` | Yes |
| `anchor` | text | Anchor. | `compact` | Yes |
| `domain_rating` | number | Domain rating. | `compact` | Not provided here |
| `source_domain` | text | Domain of the linking site. | `compact` | Yes |
| `links_from_domain` | integer | How many links that site gives in all. | `compact` | Yes |
| `source_rank` | integer | Strength of the linking site, 0 to 1000. | `compact` | Yes |
| `page_rank` | integer | Strength of the referring page, 0 to 1000. | `standard` | Yes |
| `dofollow` | yes/no | Whether it is a dofollow link; false is nofollow. | `compact` | Yes |
| `link_type` | text | Kind of link: anchor text, an image, a redirect, a canonical address or other. Values: `anchor`, `image`, `redirect`, `canonical`, `other`. | `compact` | Yes |
| `spam_score` | integer | How spammy the referring page looks, 0 to 100. | `compact` | Yes |
| `first_seen_at` | time | When the link was first seen. | `compact` | Yes |
| `last_seen_at` | time | When the link was last seen. | `compact` | Yes |
| `source_lang` | text | Language of the referring page, two letters. | `standard` | Yes |
| `source_region` | text | Country or region of the linking site, two uppercase letters. | `standard` | Yes |
| `approximate` | list of object | Which numbers of this item are approximate or lower bounds; absent when all are exact. | `compact` | Yes |
| `approximate[].field` | text | Path of the field, such as metrics.views. | `compact` | Yes |
| `approximate[].kind` | text | Approximate, or a lower bound. Values: `approximate`, `lower_bound`. | `compact` | Yes |

A field with no value on an item is `null`. A field this endpoint cannot give is left out and listed in `meta.unavailable`.

Typical size of one item: `compact` 415 B, `standard` 471 B, `full` 471 B (measured on the response recorded 2026-12-26 09:22 UTC).

## Paging

100 items a page. The page size is the platform's; `limit` is not accepted.

Everything comes in one page; no cursor is issued.

## When you are charged

| Case | Charged |
| --- | --- |
| A result with data | $0.0500, once per call |
| Invalid parameters, a failure or a timeout | not charged |
| The most one call can cost | $0.0500 (send `X-Max-Price` to refuse anything above your own limit) |

Prices as read 2027-01-01 06:16 UTC, under price book 197, in effect since 2026-12-30 21:50 UTC; the Playground reads the price in force before a run.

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
curl -G "https://api.dataxapi.com/v1/seo/backlinks/list" \
  --data-urlencode "domain=example.org" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

### Python

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.seo.backlinks.list(domain="example.org")
print(result["data"]["items"])
```

### TypeScript

```typescript
// npm i @dataxapi/sdk
import { DataXAPI } from "@dataxapi/sdk";

const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.seo.backlinks.list({ domain: "example.org" });
console.log(result.data.items);
```

### CLI

```bash
dataxapi call seo.backlinks.list domain=example.org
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

Add this to your MCP client, then ask your agent to call `seo.backlinks.list`.

## Responses

### 200

From a response recorded 2026-12-26 09:22 UTC. Names, text and IDs are examples, and so are the links: none is the recorded one (the page shows no one's personal data); the figures are as recorded. Long lists are cut. The request ID, cursor and balance are made up.

Size as sent: 46.4 KB in the standard view (40.9 KB compact, 46.4 KB full).

```jsonc
{
  "code": "ok",
  "request_id": "8eae445d-4aa0-435e-b58a-000827d99449",
  "data": {
    "items": [
      {
        "source_url": "https://guides.example.org/websites",
        "target_url": "https://example.org/",
        "title": "How to document a website",
        "anchor": "example domain",
        "source_domain": "guides.example.org",
        "links_from_domain": 17256843,
        "source_rank": 665,
        "page_rank": 847,
        "dofollow": true,
        "link_type": "anchor",
        "spam_score": 0,
        "first_seen_at": "2024-07-09T10:42:47.000Z",
        "last_seen_at": "2026-12-08T20:44:59.000Z",
        "source_lang": "en",
        "source_region": "US"
      },
      // … 99 more
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 100
  },
  "warnings": [],
  "meta": {
    "capability": "seo.backlinks.list",
    "result_status": "complete",
    "fetched_at": "2026-12-26T09:22:25.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "domain_rating": "capability" },
    "billing": {
      "amount": "0.05",
      "currency": "USD",
      "balance_after": "9.95"
    }
  }
}
```

### Empty

From a response recorded 2026-12-26 09:22 UTC. The request ID and balance are made up.

Size as sent: 429 B in the standard view (429 B compact, 429 B full).

```jsonc
{
  "code": "ok",
  "request_id": "74338294-38e8-4353-9858-c2ed661a0429",
  "data": { "items": [] },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 0
  },
  "warnings": [],
  "meta": {
    "capability": "seo.backlinks.list",
    "result_status": "empty",
    "fetched_at": "2026-12-26T09:22:19.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "domain_rating": "capability" },
    "billing": {
      "amount": "0.05",
      "currency": "USD",
      "balance_after": "9.95"
    }
  }
}
```

### 400

An example written to the specification, not a recorded response.

```json
{
  "code": "invalid_params",
  "request_id": "f4bc4df2-30bd-463f-9feb-f9ec082bc6f5",
  "message": "A parameter is invalid",
  "message_zh": "参数不合法",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "problems": ["give exactly one of domain, url"],
  "docs_url": "https://dataxapi.com/docs/errors#invalid_params"
}
```

### 402

An example written to the specification, not a recorded response.

```json
{
  "code": "insufficient_balance",
  "request_id": "ba41eae1-a179-4f30-8542-302219365fb0",
  "message": "The balance is too low",
  "message_zh": "余额不足",
  "charged": false,
  "retry": "after_fix",
  "retry_after_seconds": null,
  "param": null,
  "required": "0.05",
  "available": "0",
  "top_up_url": "https://dataxapi.com/console/billing/?amount=10",
  "next_step": "The balance does not cover this call ($0.05). Top up at top_up_url: $10 at least, about 200 calls at this price; a card or Alipay, and the balance never expires. Then send the same request again, unchanged. Nothing was charged for this one.",
  "next_step_zh": "余额不够这次调用（$0.05）。到 top_up_url 充值：最低 $10，按这次的价格约够 200 次；支付宝、银行卡都能付，余额不过期。到账后把同一个请求原样再发一次。这次没有扣钱。",
  "docs_url": "https://dataxapi.com/docs/errors#insufficient_balance"
}
```

### 502

An example written to the specification, not a recorded response.

```json
{
  "code": "upstream_failed",
  "request_id": "74530722-3914-4a87-8d17-93d03105a195",
  "message": "No result came back this time and nothing was charged; retry shortly",
  "message_zh": "这次没有取到结果，没有扣费，可以稍后重试",
  "charged": false,
  "retry": "yes",
  "retry_after_seconds": null,
  "param": null,
  "docs_url": "https://dataxapi.com/docs/errors#upstream_failed"
}
```

[This example as a JSON file](https://dataxapi.com/apis/seo/backlinks/list.example.json)

## Use it in your AI

`dataxapi setup` gives the agents on your machine (Claude Code, Codex, Cursor) the DataXAPI MCP server and the base skill. The key is read from DATAXAPI_API_KEY; none is written into a file.

MCP server: `https://api.dataxapi.com/mcp`. The entry for your client is under MCP in the request examples of this page; then ask your agent to call `seo.backlinks.list`.

Or paste this to any AI:

> Read https://dataxapi.com/apis/seo/backlinks/list.md and help me use the DataXAPI endpoint seo.backlinks.list (Backlinks of a site or page in detail).

[Open in ChatGPT](https://chatgpt.com/?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fseo%2Fbacklinks%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20seo.backlinks.list%20%28Backlinks%20of%20a%20site%20or%20page%20in%20detail%29.) · [Open in Claude](https://claude.ai/new?q=Read%20https%3A%2F%2Fdataxapi.com%2Fapis%2Fseo%2Fbacklinks%2Flist.md%20and%20help%20me%20use%20the%20DataXAPI%20endpoint%20seo.backlinks.list%20%28Backlinks%20of%20a%20site%20or%20page%20in%20detail%29.)

## Related

Part of DataXAPI's SEO and website traffic data. The same key also works for: Social media, Creators, Ads, E-commerce, Web search and scraping, AI search and GEO, Apps and reviews, Jobs and real estate, AI images and video.

More SEO and website traffic data on other platforms: [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list/), [Google autocomplete](https://dataxapi.com/apis/google_search/keywords/related/), [Google search interest over time](https://dataxapi.com/apis/google_search/keywords/history/), [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics/), [Ahrefs domain rating and organic traffic](https://dataxapi.com/apis/ahrefs/domains/metrics/), [Ahrefs keyword ideas and difficulty bands](https://dataxapi.com/apis/ahrefs/keywords/related/), [Page SEO audit](https://dataxapi.com/apis/web/pages/audit/get/), [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get/), [Baidu Index of a keyword for one day](https://dataxapi.com/apis/baidu/keywords/index/get/), [Google Trends comparison](https://dataxapi.com/apis/google_search/keywords/comparison/list/), [Google search interest by region](https://dataxapi.com/apis/google_search/keywords/regions/list/), [AI search volume](https://dataxapi.com/apis/ai_search/keywords/volume/get/), [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get/), [Google Trending Now searches](https://dataxapi.com/apis/google_search/keywords/trending/list/), [Google Trends top and rising queries](https://dataxapi.com/apis/google_search/keywords/rising/list/), [Similarweb similar sites](https://dataxapi.com/apis/similarweb/sites/related/), [Similarweb website audience demographics](https://dataxapi.com/apis/similarweb/sites/audience/get/), [Ahrefs keyword difficulty and volume](https://dataxapi.com/apis/ahrefs/keywords/metrics/), [Semrush domain overview](https://dataxapi.com/apis/semrush/domains/metrics/), [Semrush keyword research](https://dataxapi.com/apis/semrush/keywords/metrics/)

SEO data endpoints: [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list/), [Bulk keyword volume and difficulty](https://dataxapi.com/apis/seo/keywords/metrics/list/), [Long-tail keyword suggestions](https://dataxapi.com/apis/seo/keywords/suggestions/list/), [Pages of a site with Google traffic](https://dataxapi.com/apis/seo/domains/pages/list/), [Backlinks of a site or page in detail](https://dataxapi.com/apis/seo/backlinks/list/), [Search competitors of a site](https://dataxapi.com/apis/seo/domains/competitors/list/), [Keyword gap between two sites](https://dataxapi.com/apis/seo/domains/keyword_gap/list/), [Referring domains of a site](https://dataxapi.com/apis/seo/domains/referring_domains/list/), [Anchor text of a site's backlinks](https://dataxapi.com/apis/seo/domains/anchors/list/)

How-to guides and answers: [SEO data API by the call: backlinks, rankings, traffic](https://dataxapi.com/answers/seo-data-api-pay-per-call/)

Related: [All SEO data endpoints](https://dataxapi.com/apis/seo/), [SEO and website traffic data](https://dataxapi.com/categories/seo/), [The backlink object's fields](https://dataxapi.com/docs/objects/backlink/)

## Questions

### How much does the Backlinks of a site or page in detail API cost?

$0.0500 per call. The most one call can cost is $0.0500.

### When am I not charged?

Errors and timeouts are not charged.

### How many items does one call return, and how do I get the next page?

100 items a page. The page size is the platform's; limit is not accepted. Everything comes in one page; no cursor is issued.

### What happens if the object does not exist?

An absent target can also return an empty list.

---

Last checked 2027-01-01 06:16 UTC. Catalog revision 7dca118fb25c8e0c. [HTML version](https://dataxapi.com/apis/seo/backlinks/list/)
