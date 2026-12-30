# Breakout note object

The Breakout note object has 17 fields and is returned by 1 endpoint on Xiaohongshu (RedNote). A call costs $0.0150. It is a preview structure and may still change.

For machines: [breakout_note schema](https://dataxapi.com/openapi.json#/components/schemas/breakout_note), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `date` | text | `compact` | Ranking day in China |
| `category` | text | `compact` | Chart category |
| `rank` | integer | `compact` | Rank, starting at one |
| `title` | text | `compact` | Title |
| `author` | text | `compact` | Author or account name |
| `published_at` | time | `compact` | Publication time |
| `cover` | link | `compact` | Cover |
| `likes` | text | `compact` | Likes as displayed |
| `shares` | text | `compact` | Shares as displayed |
| `comments` | text | `compact` | Comments as displayed |
| `id` | text | `compact` | Note ID |
| `author_id` | text | `compact` | Author ID |
| `followers` | integer | `compact` | Author followers |
| `interactions` | text | `compact` | Total engagement label |
| `saves` | text | `compact` | Saves as displayed |
| `description` | text | `standard` | Note excerpt |
| `estimated_reads` | text | `standard` | Estimated reads label |

## Endpoints that return Breakout note

### Xiaohongshu (RedNote)

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu breakout notes by small creators](https://dataxapi.com/apis/xiaohongshu/notes/breakout/list.md) | `GET /v1/xiaohongshu/notes/breakout/list` | Breakout note list | $0.0150 / call |

## Example

One item from `xiaohongshu.notes.breakout.list`, as recorded 2026-12-29 18:49 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "date": "2026-12-28",
  "category": "时尚穿搭",
  "rank": 1,
  "title": null,
  "author": "一颗柠檬糖",
  "published_at": "2026-12-27T17:01:46.000Z",
  "cover": "https://www.xiaohongshu.com/explore/69958028000000001e96333f",
  "likes": "1w+",
  "shares": "134",
  "comments": "83",
  "id": "69958028000000001e96333f",
  "author_id": "62d085140000000004c46d2c",
  "followers": 1910,
  "interactions": "1w+",
  "saves": "601",
  "description": null,
  "estimated_reads": null
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/xiaohongshu/notes/breakout/list.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/breakout_note/)
