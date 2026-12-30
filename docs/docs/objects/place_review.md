# Place review object

The Place review object has 13 fields and is returned by 1 endpoint on Google Maps. A call costs $0.0012. It is a preview structure and may still change.

For machines: [place_review schema](https://dataxapi.com/openapi.json#/components/schemas/place_review), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

A Place review is what a visitor wrote about a place on Google Maps and the stars they gave it, 1 to 5, with when it was posted, who wrote it under their public name on the map, how many found it helpful, and the owner's reply. A review with stars and no words has `text` set to `null`.

It hangs under a Place, asked for by the place's `id`; the review does not repeat it, so keep the ID you asked with. It is not a Review: that one is a buyer's of a product; on TikTok Shop it names the product with `product_id`, while Xiaohongshu's does not.

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | ID of the review |
| `url` | link | `standard` | Link that opens the review on the map |
| `text` | text | `compact` | Text of the review; null when the visitor gave stars and wrote nothing |
| `rating` | number | `compact` | Stars given to the place, 1 to 5 |
| `published_at` | time | `compact` | When it was posted; for a review edited since, when it was last edited |
| `author` | object | `compact` | Reviewer |
| `author.id` | text | `compact` | Reviewer's ID on the map |
| `author.name` | text | `compact` | Reviewer's public name on the map |
| `author.url` | link | `standard` | Reviewer's page on the map |
| `author.avatar_url` | link | `standard` | Reviewer's avatar |
| `author.reviews` | integer | `standard` | How many reviews the reviewer has written in all |
| `author.local_guide` | yes/no | `standard` | Whether the reviewer is one of the map's Local Guides |
| `metrics` | object | `compact` | Review counts |
| `metrics.likes` | integer | `compact` | Likes (marked helpful) |
| `owner_reply` | text | `standard` | The owner's reply; null where there is none |

## Endpoints that return Place review

### Google Maps

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Google Maps place reviews](https://dataxapi.com/apis/google_maps/places/reviews/list.md) | `GET /v1/google_maps/places/reviews/list` | Place review list | $0.0012 / call |

## Example

One item from `google_maps.places.reviews.list`, as recorded 2026-12-02 06:45 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "Ci9DQUlRQUNvZENodHljRjloCRGvFZFh652faKmfPUxO",
  "url": "https://www.google.com/maps/reviews/data=!4m5!14m4!1m3!1m2!1sCi9DQUlRQUNvZENodHljRjloCRGvFZFh652faKmfPUxO",
  "text": "Clean, quiet and easy to find. Would come back.",
  "rating": 5,
  "published_at": "2026-11-30T14:55:25.000Z",
  "author": {
    "id": "124037944925761450716",
    "name": "Field Notes Studio",
    "url": "https://www.google.com/maps/contrib/124037944925761450716",
    "avatar_url": "https://lh3.googleusercontent.com/a-/NFq8Gwna_PjvKKXDOmHseHCr5E6vpfwcGPb9_GZ7=s120-c",
    "reviews": 111,
    "local_guide": true
  },
  "metrics": { "likes": 0 },
  "owner_reply": null
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/google_maps/places/reviews/list.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/place_review/)
