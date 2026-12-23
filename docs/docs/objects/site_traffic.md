# Estimated site visits object

The Estimated site visits object has 11 fields and is returned by 1 endpoint on Similarweb. A call costs $0.0020. It is a preview structure and may still change.

For machines: [site_traffic schema](https://dataxapi.com/openapi.json#/components/schemas/site_traffic), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `domain` | text | `compact` | Domain |
| `snapshot` | time | `compact` | Reporting month |
| `monthly_visits` | number | `compact` | Estimated monthly visits |
| `direct_share` | number | `standard` | Direct visit share (0 to 1) |
| `organic_search_share` | number | `standard` | Organic search share (0 to 1) |
| `paid_search_share` | number | `standard` | Paid search share (0 to 1) |
| `referral_share` | number | `standard` | Referral share (0 to 1) |
| `global_rank` | integer | `compact` | Global rank |
| `bounce_rate` | number | `compact` | Bounce rate (0 to 1) |
| `pages_per_visit` | number | `compact` | Pages per visit |
| `visit_seconds` | number | `compact` | Average visit duration in seconds |

## Endpoints that return Estimated site visits

### Similarweb

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Similarweb website traffic](https://dataxapi.com/apis/similarweb/sites/metrics.md) | `GET /v1/similarweb/sites/metrics` | Estimated site visits | $0.0020 / call |

## Example

One item from `similarweb.sites.metrics`, as recorded 2026-12-17 23:39 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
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
  "visit_seconds": 137.6975695044914
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/similarweb/sites/metrics.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-23 01:25 UTC. Catalog revision 973ccc0e2a65106f. [HTML version](https://dataxapi.com/docs/objects/site_traffic/)
