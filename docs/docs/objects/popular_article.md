# 100k+ article object

The 100k+ article object has 17 fields and is returned by 1 endpoint on WeChat Official Accounts. A call costs $0.0120. It is a preview structure and may still change.

For machines: [popular_article schema](https://dataxapi.com/openapi.json#/components/schemas/popular_article), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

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
| `id` | text | `compact` | Chart article ID |
| `account_id` | text | `compact` | Official Account ID |
| `summary` | text | `compact` | Article summary |
| `reads` | text | `compact` | Read count lower bound |
| `watch` | text | `compact` | Wow count as displayed |
| `original` | yes/no | `compact` | Marked original |
| `url` | link | `compact` | Original article URL |

## Endpoints that return 100k+ article

### WeChat Official Accounts

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [WeChat Official Account 100k+ article ranking](https://dataxapi.com/apis/wechat_mp/articles/top_reads/list.md) | `GET /v1/wechat_mp/articles/top_reads/list` | 100k+ article list | $0.0120 / call |

## Example

One item from `wechat_mp.articles.top_reads.list`, as recorded 2026-12-29 18:49 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "date": "2026-12-28",
  "category": "总排名",
  "rank": 1,
  "title": "周末露营装备清单，新手照着买就行",
  "author": "认真生活的阿雅",
  "published_at": "2026-12-28T01:16:00.000Z",
  "cover": "https://mp.weixin.qq.com/s/Sb4Zi7M9O4hejHjp9YN8z5",
  "likes": "591",
  "shares": "4579",
  "comments": "83",
  "id": "2666382688_1",
  "account_id": "gh_99465ce24fea",
  "summary": "周末露营这件事，越简单越好",
  "reads": "10w+",
  "watch": "170",
  "original": true,
  "url": "https://mp.weixin.qq.com/s/az1GaoJkG6mPqkEbs2rS1m"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/wechat_mp/articles/top_reads/list.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/popular_article/)
