# Backlink object

2 endpoints on 2 platforms return the Backlink object with the same 16 fields, so code written for one platform reads the others unchanged. A call costs from $0.0150. It is a preview structure and may still change.

For machines: [backlink schema](https://dataxapi.com/openapi.json#/components/schemas/backlink), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `source_url` | link | `compact` | Referring page |
| `target_url` | link | `compact` | Target page |
| `title` | text | `compact` | Title |
| `anchor` | text | `compact` | Anchor |
| `domain_rating` | number | `compact` | Domain rating |
| `source_domain` | text | `compact` | Domain of the linking site |
| `links_from_domain` | integer | `compact` | How many links that site gives in all |
| `source_rank` | integer | `compact` | Strength of the linking site, 0 to 1000 |
| `page_rank` | integer | `standard` | Strength of the referring page, 0 to 1000 |
| `dofollow` | yes/no | `compact` | Whether it is a dofollow link; false is nofollow |
| `link_type` | text | `compact` | Kind of link: anchor text, an image, a redirect, a canonical address or other: `anchor`, `image`, `redirect`, `canonical`, `other` |
| `spam_score` | integer | `compact` | How spammy the referring page looks, 0 to 100 |
| `first_seen_at` | time | `compact` | When the link was first seen |
| `last_seen_at` | time | `compact` | When the link was last seen |
| `source_lang` | text | `standard` | Language of the referring page, two letters |
| `source_region` | text | `standard` | Country or region of the linking site, two uppercase letters |

## What a platform cannot give

A platform stands against a field when none of its endpoints gives it.

| Field | Not available on |
| --- | --- |
| `domain_rating` | SEO data |
| `source_domain` | Ahrefs |
| `links_from_domain` | Ahrefs |
| `source_rank` | Ahrefs |
| `page_rank` | Ahrefs |
| `dofollow` | Ahrefs |
| `link_type` | Ahrefs |
| `spam_score` | Ahrefs |
| `first_seen_at` | Ahrefs |
| `last_seen_at` | Ahrefs |
| `source_lang` | Ahrefs |
| `source_region` | Ahrefs |

One endpoint may still leave out a field another gives: each endpoint's page lists what it cannot give, and every answer says so in `meta.unavailable`.

## Endpoints that return Backlink

### Ahrefs

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Ahrefs backlinks of a domain](https://dataxapi.com/apis/ahrefs/domains/backlinks/list.md) | `GET /v1/ahrefs/domains/backlinks/list` | Backlink list | $0.0150 / call |

### SEO data

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Backlinks of a site or page in detail](https://dataxapi.com/apis/seo/backlinks/list.md) | `GET /v1/seo/backlinks/list` | Backlink list | $0.0500 / call |

## Example

One item from `ahrefs.domains.backlinks.list`, as recorded 2026-12-17 23:39 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "source_url": "https://guides.example.org/websites",
  "target_url": "https://example.org/",
  "title": "How to document a website",
  "anchor": "example domain",
  "domain_rating": 94
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/ahrefs/domains/backlinks/list.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/backlink/)
