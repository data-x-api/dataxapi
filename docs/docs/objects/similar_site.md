# Similar website object

The Similar website object has 8 fields and is returned by 1 endpoint on Similarweb. A call costs $0.0020. It is a preview structure and may still change.

For machines: [similar_site schema](https://dataxapi.com/openapi.json#/components/schemas/similar_site), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `domain` | text | `compact` | Domain of the similar website |
| `similar_to` | text | `compact` | The website it is similar to: the domain asked about |
| `rank` | integer | `compact` | Position by similarity, from 1 |
| `similarity` | number | `compact` | How similar it is to the website asked about (0 to 1) |
| `category` | text | `compact` | Site category, as group/category |
| `top_country_rank` | integer | `compact` | Rank in the country or region that sends it the most visits |
| `visits_estimate` | number | `compact` | Rough monthly visits, for comparing sizes. The month is not stated, so it differs from similarweb.sites.metrics; use that for a dated figure |
| `description` | text | `standard` | The website's own description; null where it has none |

## Endpoints that return Similar website

### Similarweb

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Similarweb similar sites](https://dataxapi.com/apis/similarweb/sites/related.md) | `GET /v1/similarweb/sites/related` | Similar website list | $0.0020 / call |

## Example

One item from `similarweb.sites.related`, as recorded 2026-12-24 15:42 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "domain": "guides.example.org",
  "similar_to": "example.org",
  "rank": 1,
  "similarity": 0.6853,
  "category": "computers_electronics_and_technology/programming_and_developer_software",
  "top_country_rank": 479,
  "visits_estimate": 26225091,
  "description": "Guides, reference pages and examples for people who build websites."
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/similarweb/sites/related.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/similar_site/)
