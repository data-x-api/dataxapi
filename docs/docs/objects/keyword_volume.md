# Monthly keyword metrics object

2 endpoints on 2 platforms return the Monthly keyword metrics object with the same 5 fields, so code written for one platform reads the others unchanged. A call costs from $0.0180. It is a preview structure and may still change.

For machines: [keyword_volume schema](https://dataxapi.com/openapi.json#/components/schemas/keyword_volume), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `keyword` | text | `compact` | Keyword |
| `volume` | integer | `compact` | Monthly volume |
| `estimated` | yes/no | `compact` | AI prompt volume is always estimated |
| `monthly` | list of object | `compact` | Monthly breakdown |
| `monthly[].month` | text | `compact` | Month |
| `monthly[].volume` | integer | `compact` | Monthly volume |

## Endpoints that return Monthly keyword metrics

### AI prompt volume

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [AI search volume](https://dataxapi.com/apis/ai_search/keywords/volume/get.md) | `POST /v1/ai_search/keywords/volume/get` | Monthly keyword metrics list | $0.0180 / call |

### Google Search

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Google keyword search volume](https://dataxapi.com/apis/google_search/keywords/volume/get.md) | `POST /v1/google_search/keywords/volume/get` | Monthly keyword metrics list | $0.162 / call |

## Example

One item from `ai_search.keywords.volume.get`, as recorded 2026-12-18 09:09 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "keyword": "coffee grinder",
  "volume": 12077,
  "estimated": true,
  "monthly": [
    { "month": "2026-11", "volume": 14690 },
    { "month": "2026-10", "volume": 13989 },
    // … 10 more
  ]
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/ai_search/keywords/volume/get.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/keyword_volume/)
