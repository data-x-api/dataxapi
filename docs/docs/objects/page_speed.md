# Page speed and Lighthouse report object

The Page speed and Lighthouse report object has 22 fields and is returned by 1 endpoint on Web. A call costs $0.0100. It is a preview structure and may still change.

For machines: [page_speed schema](https://dataxapi.com/openapi.json#/components/schemas/page_speed), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `url` | link | `compact` | The address tested |
| `final_url` | link | `compact` | Where the site's redirects lead |
| `device` | text | `compact` | Tested as a phone or a computer: `mobile`, `desktop` |
| `performance_score` | integer | `compact` | Performance score, 0 to 100 |
| `seo_score` | integer | `compact` | SEO score, 0 to 100 |
| `accessibility_score` | integer | `compact` | Accessibility score, 0 to 100 |
| `best_practices_score` | integer | `compact` | Best practices score, 0 to 100 |
| `lcp_ms` | integer | `compact` | Largest Contentful Paint (LCP); good up to 2500, in milliseconds |
| `cls` | number | `compact` | Cumulative Layout Shift (CLS); good up to 0.1 |
| `tbt_ms` | integer | `compact` | Total Blocking Time (TBT); good up to 200, in milliseconds |
| `fcp_ms` | integer | `compact` | First Contentful Paint (FCP), in milliseconds |
| `speed_index_ms` | integer | `compact` | Speed Index, in milliseconds |
| `interactive_ms` | integer | `compact` | Time to Interactive (TTI), in milliseconds |
| `server_response_ms` | integer | `compact` | Server response time, in milliseconds |
| `page_weight_bytes` | integer | `compact` | All the page downloads, in bytes |
| `failed_audits` | list of object | `compact` | Audits the page failed; an empty list when it passed them all |
| `failed_audits[].audit` | text | `compact` | The audit's ID, as Lighthouse names it |
| `failed_audits[].category` | text | `compact` | Which score it belongs to: `performance`, `seo`, `accessibility`, `best_practices` |
| `failed_audits[].problem` | text | `compact` | What is wrong, in Lighthouse's words |
| `failed_audits[].score` | integer | `compact` | Its score, 0 to 100 |
| `failed_audits[].detail` | text | `compact` | The figure, such as what can be saved; null where there is none |
| `lighthouse_version` | text | `standard` | Lighthouse version |
| `tested_at` | time | `compact` | When it was tested |

## Endpoints that return Page speed and Lighthouse report

### Web

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Page speed and Lighthouse audit](https://dataxapi.com/apis/web/pages/speed/get.md) | `POST /v1/web/pages/speed/get` | Page speed and Lighthouse report | $0.0100 / call |

## Example

One item from `web.pages.speed.get`, as recorded 2026-12-26 13:48 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "url": "https://example.org/",
  "final_url": "https://example.org/",
  "device": "mobile",
  "performance_score": 88,
  "seo_score": 92,
  "accessibility_score": 76,
  "best_practices_score": 100,
  "lcp_ms": 3611,
  "cls": 0.027,
  "tbt_ms": 9,
  "fcp_ms": 2132,
  "speed_index_ms": 2132,
  "interactive_ms": 3611,
  "server_response_ms": 13,
  "page_weight_bytes": 543453,
  "failed_audits": [
    {
      "audit": "cache-insight",
      "category": "performance",
      "problem": "Use efficient cache lifetimes",
      "score": 0,
      "detail": "Est savings of 94 KiB"
    },
    {
      "audit": "font-display-insight",
      "category": "performance",
      "problem": "Font display",
      "score": 50,
      "detail": "Est savings of 20 ms"
    },
    // … 15 more
  ],
  "lighthouse_version": "13.4.0",
  "tested_at": "2026-12-26T13:48:32.081Z"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/web/pages/speed/get.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/page_speed/)
