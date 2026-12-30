# PGY keyword overview object

The PGY keyword overview object has 16 fields and is returned by 1 endpoint on Xiaohongshu (RedNote). A call costs $0.0450. It is a preview structure and may still change.

For machines: [keyword_overview schema](https://dataxapi.com/openapi.json#/components/schemas/keyword_overview), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `keyword` | text | `compact` | Keyword |
| `date` | text | `compact` | Report date |
| `search_index` | integer | `compact` | Search index |
| `searchers` | integer | `compact` | People searching |
| `notes` | integer | `compact` | Notes |
| `impressions` | integer | `compact` | Impressions |
| `reads` | integer | `compact` | Reads |
| `index_change` | number | `compact` | 30-day search index change (%) |
| `searchers_change` | number | `compact` | 30-day change in searchers (%) |
| `notes_change` | number | `compact` | 30-day change in notes (%) |
| `impressions_change` | number | `compact` | 30-day change in impressions (%) |
| `reads_change` | number | `compact` | 30-day change in reads (%) |
| `content_tags` | list of object | `compact` | Content mix of collaborating creators |
| `content_tags[].name` | text | `compact` | Label |
| `content_tags[].percent` | number | `compact` | Percentage points out of 100 |
| `persona_tags` | list of object | `compact` | Persona mix of collaborating creators |
| `persona_tags[].name` | text | `compact` | Label |
| `persona_tags[].percent` | number | `compact` | Percentage points out of 100 |

## Endpoints that return PGY keyword overview

### Xiaohongshu (RedNote)

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu PGY keyword overview](https://dataxapi.com/apis/xiaohongshu/pgy/keywords/metrics.md) | `GET /v1/xiaohongshu/pgy/keywords/metrics` | PGY keyword overview | $0.0450 / call |

## Example

One item from `xiaohongshu.pgy.keywords.metrics`, as recorded 2026-12-29 18:49 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "keyword": "防晒霜",
  "date": null,
  "search_index": 347892,
  "searchers": 35137,
  "notes": 43263,
  "impressions": 688622183,
  "reads": 110759056,
  "index_change": -21.6,
  "searchers_change": -36.1,
  "notes_change": -35.6,
  "impressions_change": -20,
  "reads_change": -32.2,
  "content_tags": [
    { "name": "护肤", "percent": 72.7 },
    { "name": "美妆", "percent": 10.6 },
    // … 3 more
  ],
  "persona_tags": [
    { "name": "妈妈", "percent": 28.6 },
    { "name": "留学背景", "percent": 16.8 },
    // … 3 more
  ]
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/xiaohongshu/pgy/keywords/metrics.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/keyword_overview/)
