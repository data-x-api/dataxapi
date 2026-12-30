# Alternative software object

The Alternative software object has 11 fields and is returned by 1 endpoint on G2. A call costs $0.0020. It is a preview structure and may still change.

For machines: [software_alternative schema](https://dataxapi.com/openapi.json#/components/schemas/software_alternative), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | Product name in its address; its reviews are read by it |
| `name` | text | `compact` | Name |
| `position` | integer | `compact` | Position among the alternatives, from 1 |
| `rating` | number | `compact` | Rating out of five |
| `review_count` | integer | `compact` | Number of reviews |
| `reviewers_say` | list of text | `compact` | How reviewers compare it with the product asked about |
| `shared_categories` | list of text | `compact` | Categories both are in |
| `vendor` | text | `compact` | Company that sells it |
| `description` | text | `standard` | Description |
| `url` | link | `compact` | G2 page |
| `image` | link | `standard` | Icon URL |

## Endpoints that return Alternative software

### G2

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [G2 software alternatives](https://dataxapi.com/apis/g2/products/alternatives/list.md) | `GET /v1/g2/products/alternatives/list` | Alternative software list | $0.0020 / call |

## Example

One item from `g2.products.alternatives.list`, as recorded 2026-12-26 15:23 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "example-forms",
  "name": "Example Forms",
  "position": 1,
  "rating": 4.7,
  "review_count": 811,
  "reviewers_say": [
    "Easier to do business with",
    "Better at support",
    // … 1 more
  ],
  "shared_categories": [
    "Google Workspace Office Tools",
    "E-Signature",
    // … 1 more
  ],
  "vendor": "Example Forms GmbH",
  "description": "Send documents, collect signatures and keep signed copies in one place.",
  "url": "https://www.g2.com/products/example-forms/reviews",
  "image": "https://images.example.com/example-forms.png"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/g2/products/alternatives/list.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/software_alternative/)
