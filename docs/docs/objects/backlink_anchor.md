# Backlink anchor text object

The Backlink anchor text object has 8 fields and is returned by 1 endpoint on SEO data. A call costs $0.0400. It is a preview structure and may still change.

For machines: [backlink_anchor schema](https://dataxapi.com/openapi.json#/components/schemas/backlink_anchor), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `anchor` | text | `compact` | The anchor text. Links with none, such as images, are one row where this is null |
| `kind` | text | `compact` | text, or no_text for links without words, mostly images: `text`, `no_text` |
| `backlinks` | integer | `compact` | Links |
| `rank` | integer | `compact` | Strength of these links, 0 to 1000 |
| `spam_score` | integer | `compact` | How spammy the links look, 0 to 100 |
| `first_seen_at` | time | `compact` | When first seen |
| `referring_domains` | integer | `compact` | How many sites use it |
| `nofollow_domains` | integer | `compact` | Sites of those whose links are nofollow |

## Endpoints that return Backlink anchor text

### SEO data

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Anchor text of a site's backlinks](https://dataxapi.com/apis/seo/domains/anchors/list.md) | `GET /v1/seo/domains/anchors/list` | Backlink anchor text list | $0.0400 / call |

## Example

One item from `seo.domains.anchors.list`, as recorded 2026-12-26 13:48 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "anchor": "example.org",
  "kind": "text",
  "backlinks": 2430038,
  "rank": 556,
  "spam_score": 5,
  "first_seen_at": "2019-01-16T01:47:52.000Z",
  "referring_domains": 2034,
  "nofollow_domains": 296
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/seo/domains/anchors/list.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/backlink_anchor/)
