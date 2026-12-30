# Hashtag snapshot object

The Hashtag snapshot object has 13 fields and is returned by 1 endpoint on TikTok. A call costs $0.0020. It is a preview structure and may still change.

For machines: [hashtag_snapshot schema](https://dataxapi.com/openapi.json#/components/schemas/hashtag_snapshot), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | Snapshot ID |
| `snapshot_date` | text | `compact` | Snapshot date in China |
| `collected_at` | time | `compact` | Collection time |
| `country` | text | `compact` | Country or region |
| `industry` | text | `compact` | Industry |
| `window` | text | `compact` | Ranking window |
| `hashtag_count` | integer | `compact` | Hashtag count |
| `hashtags` | list of object | `compact` | Ranked hashtags |
| `hashtags[].id` | text | `compact` | Hashtag ID |
| `hashtags[].name` | text | `compact` | Hashtag |
| `hashtags[].rank` | integer | `compact` | Rank |
| `hashtags[].videos` | integer | `compact` | Video count |
| `hashtags[].views` | integer | `compact` | Views |
| `hashtags[].url` | link | `compact` | Hashtag URL |

## Endpoints that return Hashtag snapshot

### TikTok

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [TikTok hashtag ranking snapshots](https://dataxapi.com/apis/tiktok/trends/history/list.md) | `GET /v1/tiktok/trends/history/list` | Hashtag snapshot list | $0.0020 / call |

## Example

One item from `tiktok.trends.history.list`, as recorded 2026-12-19 11:19 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "7297710666967258969",
  "snapshot_date": "2026-12-03",
  "collected_at": "2026-12-03T13:04:23.000Z",
  "country": "US",
  "industry": "household",
  "window": "7d",
  "hashtag_count": 3,
  "hashtags": [
    {
      "id": "7997332990496875519",
      "name": "Hannah Weiss",
      "rank": 1,
      "videos": 72026,
      "views": 174885775,
      "url": "https://www.tiktok.com/@hannah.w.photo/video/7997332990496875519"
    },
    {
      "id": "7185948891048605297",
      "name": "Field Notes Studio",
      "rank": 2,
      "videos": 617,
      "views": 2038679,
      "url": "https://www.tiktok.com/@fieldnotes_studio/video/7185948891048605297"
    },
    // … 1 more
  ]
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/tiktok/trends/history/list.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/hashtag_snapshot/)
