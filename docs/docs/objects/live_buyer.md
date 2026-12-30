# Livestream buyer object

The Livestream buyer object has 12 fields and is returned by 1 endpoint on Xiaohongshu (RedNote). A call costs $0.0450. It is a preview structure and may still change.

For machines: [live_buyer schema](https://dataxapi.com/openapi.json#/components/schemas/live_buyer), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | PGY creator ID |
| `name` | text | `compact` | Creator name |
| `followers` | integer | `compact` | Followers |
| `categories` | list of text | `compact` | Top-level merchandise categories |
| `commission` | text | `compact` | Commission terms |
| `start_at` | time | `compact` | Scheduled start |
| `end_at` | time | `compact` | Scheduled end |
| `reservations` | text | `compact` | Reservations as displayed |
| `planned_products` | integer | `compact` | Planned product count |
| `selected_products` | integer | `compact` | Products selected |
| `average_viewers` | text | `compact` | Average viewers as displayed |
| `average_sales` | text | `compact` | Average sales band |

## Endpoints that return Livestream buyer

### Xiaohongshu (RedNote)

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu livestream buyer search](https://dataxapi.com/apis/xiaohongshu/pgy/live_creators/search.md) | `GET /v1/xiaohongshu/pgy/live_creators/search` | Livestream buyer list | $0.0450 / call |

## Example

One item from `xiaohongshu.pgy.live_creators.search`, as recorded 2026-12-29 18:49 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "69953f6800000000690ea8c9",
  "name": "阿杰爱折腾",
  "followers": 131525,
  "categories": [
    "女装/女士精品",
    "美容美体仪器",
    // … 1 more
  ],
  "commission": "按品类协商",
  "start_at": "2027-01-03T11:00:00.000Z",
  "end_at": "2027-01-03T16:00:00.000Z",
  "reservations": "1593人",
  "planned_products": 80,
  "selected_products": 0,
  "average_viewers": "83007",
  "average_sales": "200w-500w"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/xiaohongshu/pgy/live_creators/search.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/live_buyer/)
