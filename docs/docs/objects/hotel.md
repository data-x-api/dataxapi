# Hotel object

The Hotel object has 22 fields and is returned by 2 endpoints on Google Search. A call costs $0.0030. It is a preview structure and may still change.

For machines: [hotel schema](https://dataxapi.com/openapi.json#/components/schemas/hotel), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | The hotel's ID, for its details and offers |
| `name` | text | `compact` | Name |
| `price_per_night` | number | `compact` | Lowest price a night; null where there is none for the dates |
| `total_price` | number | `compact` | Price of the whole stay |
| `currency` | text | `compact` | Currency of the prices |
| `rating` | number | `compact` | Google rating, out of 5 |
| `review_count` | integer | `compact` | Reviews |
| `stars` | integer | `compact` | Star class; null where it has none |
| `description` | text | `compact` | One-line description |
| `address` | text | `compact` | Address |
| `phone` | text | `compact` | Phone |
| `website` | link | `compact` | Website |
| `check_in_time` | text | `compact` | Check-in from |
| `check_out_time` | text | `compact` | Check-out by |
| `latitude` | number | `standard` | Latitude |
| `longitude` | number | `standard` | Longitude |
| `amenities` | list of text | `compact` | Amenities |
| `images` | list of link | `standard` | Images |
| `offers` | list of object | `compact` | Offers by booking site |
| `offers[].site` | text | `compact` | Booking site |
| `offers[].price_per_night` | number | `compact` | Price a night |
| `offers[].total_price` | number | `compact` | Total price |
| `offers[].url` | link | `standard` | Booking link |

## Endpoints that return Hotel

### Google Search

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Google Hotels search](https://dataxapi.com/apis/google_search/hotels/search.md) | `GET /v1/google_search/hotels/search` | Hotel list | $0.0030 / call |
| [Google hotel details and offers](https://dataxapi.com/apis/google_search/hotels/get.md) | `GET /v1/google_search/hotels/get` | Hotel | $0.0030 / call |

## Example

One item from `google_search.hotels.search`, as recorded 2026-12-26 13:48 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "ChgIexampleexampleexampleexampleexample",
  "name": "Harbour View Hotel",
  "price_per_night": 71,
  "total_price": 142,
  "currency": "USD",
  "rating": 4.5,
  "review_count": 609,
  "stars": null,
  "description": "Quiet rooms by the river, with breakfast and a roof terrace.",
  "latitude": 38.7130722,
  "longitude": -9.140006600000001,
  "amenities": [
    "Free breakfast",
    "Free Wi-Fi",
    // … 7 more
  ],
  "images": [
    "https://harbour-view.example.com/room.jpg",
    "https://harbour-view.example.com/room.jpg",
    // … 7 more
  ]
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/google_search/hotels/search.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/hotel/)
