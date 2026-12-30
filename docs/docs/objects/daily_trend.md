# Daily trend object

The Daily trend object has 13 fields and is returned by 1 endpoint on Weibo. A call costs $0.0040. It is a preview structure and may still change.

For machines: [daily_trend schema](https://dataxapi.com/openapi.json#/components/schemas/daily_trend), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `title` | text | `compact` | Search term |
| `rank` | integer | `compact` | Position on this chart |
| `url` | link | `compact` | Search URL |
| `label` | text | `compact` | Chart label |
| `hot_value` | integer | `compact` | Peak popularity |
| `date` | text | `compact` | Chart date |
| `hot_at` | time | `compact` | Peak time |
| `best_rank` | integer | `compact` | Best rank |
| `first_seen_at` | time | `compact` | First seen |
| `last_seen_at` | time | `compact` | Last seen |
| `duration_minutes` | integer | `compact` | Minutes on the chart |
| `total_count` | integer | `compact` | Terms across all pages |
| `missing_minutes` | integer | `compact` | Minutes without observations |

## Endpoints that return Daily trend

### Weibo

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Weibo daily hot search history](https://dataxapi.com/apis/weibo/trends/daily/list.md) | `GET /v1/weibo/trends/daily/list` | Daily trend list | $0.0040 / call |

## Example

One item from `weibo.trends.daily.list`, as recorded 2026-12-29 18:50 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "title": "关于周末露营，我踩过的五个坑",
  "rank": 1,
  "url": "https://weibo.com/6280092678/49ItlLUcG",
  "label": "爆",
  "hot_value": 15269785,
  "date": "2026-12-29",
  "hot_at": "2026-12-29T08:55:00.000Z",
  "best_rank": 11,
  "first_seen_at": "2026-12-29T07:05:00.000Z",
  "last_seen_at": "2026-12-29T09:50:58.000Z",
  "duration_minutes": 168,
  "total_count": 509,
  "missing_minutes": 0
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/weibo/trends/daily/list.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/daily_trend/)
