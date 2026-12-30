# Page with search traffic object

The Page with search traffic object has 9 fields and is returned by 1 endpoint on SEO data. A call costs $0.0450. It is a preview structure and may still change.

For machines: [ranking_page schema](https://dataxapi.com/openapi.json#/components/schemas/ranking_page), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `url` | link | `compact` | The page |
| `monthly_traffic` | number | `compact` | Estimated visits a month from Google's organic results |
| `traffic_value_usd` | number | `compact` | What those visits would cost a month as ads, in US dollars |
| `keywords` | integer | `compact` | Keywords it ranks in the top 100 for |
| `keywords_top_3` | integer | `compact` | Keywords it ranks in the top 3 for |
| `keywords_top_10` | integer | `compact` | Keywords it ranks in the top 10 for |
| `keywords_new` | integer | `standard` | Keywords new to the top 100 |
| `keywords_up` | integer | `standard` | Keywords that moved up |
| `keywords_down` | integer | `standard` | Keywords that moved down |

## Endpoints that return Page with search traffic

### SEO data

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Pages of a site with Google traffic](https://dataxapi.com/apis/seo/domains/pages/list.md) | `GET /v1/seo/domains/pages/list` | Page with search traffic list | $0.0450 / call |

## Example

One item from `seo.domains.pages.list`, as recorded 2026-12-26 09:22 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "url": "https://example.org/",
  "monthly_traffic": 55417.31838732505,
  "traffic_value_usd": 703929.2805016022,
  "keywords": 2419,
  "keywords_top_3": 304,
  "keywords_top_10": 516,
  "keywords_new": 2108,
  "keywords_up": 32,
  "keywords_down": 126
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/seo/domains/pages/list.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/ranking_page/)
