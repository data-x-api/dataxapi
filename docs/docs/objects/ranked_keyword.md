# Ranked organic keyword object

The Ranked organic keyword object has 10 fields and is returned by 1 endpoint on SEO data. A call costs $0.0650. It is a preview structure and may still change.

For machines: [ranked_keyword schema](https://dataxapi.com/openapi.json#/components/schemas/ranked_keyword), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `keyword` | text | `compact` | Keyword |
| `url` | link | `compact` | Ranking page |
| `rank` | integer | `compact` | Organic rank |
| `absolute_rank` | integer | `compact` | Absolute rank |
| `volume` | integer | `compact` | Estimated search volume |
| `difficulty` | number | `compact` | Difficulty |
| `intent` | text | `compact` | Search intent: informational, navigational, commercial or transactional |
| `cpc` | number | `compact` | Average cost per click on Google Ads, in US dollars |
| `traffic` | number | `compact` | Estimated monthly organic visits the keyword brings to the page |
| `updated_at` | time | `compact` | Updated at |

## Endpoints that return Ranked organic keyword

### SEO data

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Keywords a site ranks for](https://dataxapi.com/apis/seo/domains/ranked_keywords/list.md) | `GET /v1/seo/domains/ranked_keywords/list` | Ranked organic keyword list | $0.0650 / call |

## Example

One item from `seo.domains.ranked_keywords.list`, as recorded 2026-12-26 14:40 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "keyword": "outdoors",
  "url": "https://www.dataxapi.com/examples/1896195481040206",
  "rank": 1,
  "absolute_rank": 2,
  "volume": 550000,
  "difficulty": 0,
  "intent": "informational",
  "cpc": null,
  "traffic": 301515.90625,
  "updated_at": "2026-11-20T17:54:10.000Z"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/seo/domains/ranked_keywords/list.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/ranked_keyword/)
