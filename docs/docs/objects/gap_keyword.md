# Keyword compared between two sites object

The Keyword compared between two sites object has 12 fields and is returned by 1 endpoint on SEO data. A call costs $0.0350. It is a preview structure and may still change.

For machines: [gap_keyword schema](https://dataxapi.com/openapi.json#/components/schemas/gap_keyword), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `keyword` | text | `compact` | The keyword |
| `region` | text | `compact` | Country or region the figures are for, two uppercase letters |
| `volume` | integer | `compact` | Monthly searches |
| `difficulty` | integer | `compact` | How hard it is to rank in the organic top 10, 0 to 100 |
| `cpc_usd` | number | `compact` | Average cost per click of a search ad, in US dollars |
| `competition_level` | text | `compact` | Competition among advertisers: low, medium or high: `low`, `medium`, `high` |
| `intent` | text | `compact` | Search intent: informational, navigational, commercial or transactional: `informational`, `navigational`, `commercial`, `transactional` |
| `competitor_position` | integer | `compact` | Organic position of the competitor |
| `competitor_url` | link | `compact` | The competitor's page that ranks |
| `competitor_traffic` | number | `compact` | Estimated monthly visits the keyword brings the competitor |
| `domain_position` | integer | `compact` | Organic position of your site (domain); null for a keyword only the competitor ranks for |
| `domain_url` | link | `compact` | Your page that ranks; null where none does |

## Endpoints that return Keyword compared between two sites

### SEO data

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Keyword gap between two sites](https://dataxapi.com/apis/seo/domains/keyword_gap/list.md) | `GET /v1/seo/domains/keyword_gap/list` | Keyword compared between two sites list | $0.0350 / call |

## Example

One item from `seo.domains.keyword_gap.list`, as recorded 2026-12-26 14:40 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "keyword": "website templates",
  "region": "US",
  "volume": 2900,
  "difficulty": 0,
  "cpc_usd": null,
  "competition_level": "low",
  "intent": "informational",
  "competitor_position": 2,
  "competitor_url": "https://example.net/guides",
  "competitor_traffic": 377.19775390625,
  "domain_position": null,
  "domain_url": null
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/seo/domains/keyword_gap/list.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/gap_keyword/)
