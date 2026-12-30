# Place object

The Place object has 17 fields and is returned by 3 endpoints on Google Maps. A call costs $0.0020. It is a preview structure and may still change.

For machines: [place schema](https://dataxapi.com/openapi.json#/components/schemas/place), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

A Place is a business, shop or landmark as Google Maps lists it: its name and `category`, the full `address` with `latitude` and `longitude`, the `phone` and `website` it publishes, its `rating` out of 5 with the number of reviews, and its opening `hours`, one entry a day.

`id` is Google's place ID: pass it unchanged to the endpoint that lists the place's reviews, which come back as Place reviews. It is not an Account: a place is found by words and where it is, not by a handle.

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | ID of the place (Google's place ID); pass it unchanged to the endpoint that lists the place's reviews |
| `url` | link | `compact` | Link that opens the place on the map |
| `name` | text | `compact` | Name of the place |
| `category` | text | `compact` | Main category, in the map's words (such as Coffee shop) |
| `categories` | list of text | `standard` | Every category the map lists for it, the main one included |
| `description` | text | `standard` | The map's one-line description of it; null where it has none |
| `address` | text | `compact` | Full address, as the map writes it |
| `latitude` | number | `compact` | Latitude, in decimal degrees |
| `longitude` | number | `compact` | Longitude, in decimal degrees |
| `phone` | text | `compact` | Phone number the place lists, as the map writes it (with or without the country code); null where it lists none |
| `website` | link | `compact` | Website the place lists; null where it lists none |
| `rating` | number | `compact` | Visitors' rating, out of 5; null for a place nobody has reviewed |
| `metrics` | object | `compact` | Place counts |
| `metrics.reviews` | integer | `compact` | Reviews |
| `hours` | list of object | `standard` | Opening hours, one entry a day from Monday to Sunday; null where the map gives none |
| `hours[].day` | text | `standard` | Day of the week: monday to sunday: `monday`, `tuesday`, `wednesday`, `thursday`, `friday`, `saturday`, `sunday` |
| `hours[].hours` | text | `standard` | Hours that day, in the map's words: from when to when, or closed, or open all day |
| `permanently_closed` | yes/no | `standard` | Whether the map marks it permanently closed |
| `image_url` | link | `standard` | The place's main photo on the map |

## Endpoints that return Place

### Google Maps

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Google Maps place search](https://dataxapi.com/apis/google_maps/places/search.md) | `GET /v1/google_maps/places/search` | Place list | $0.0020 / call |
| [Google Maps place details](https://dataxapi.com/apis/google_maps/places/get.md) | `GET /v1/google_maps/places/get` | Place | $0.0020 / call |
| [Google Maps nearby search](https://dataxapi.com/apis/google_maps/places/nearby/search.md) | `GET /v1/google_maps/places/nearby/search` | Place list | $0.0020 / call |

## Example

One item from `google_maps.places.search`, as recorded 2026-12-02 06:44 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "ChIJYsa-yh6RUpkbYS287LRWHXw",
  "url": "https://www.google.com/maps/place/?q=place_id:ChIJYsa-yh6RUpkbYS287LRWHXw",
  "name": "Corner Lot Bakery",
  "category": "Bakery",
  "categories": [
    "Bakery",
    "Point of interest",
    // … 6 more
  ],
  "address": "903 Columbia Rd, London EC1R 4QL",
  "latitude": 51.5294378,
  "longitude": -0.1296096,
  "phone": "+44 20 7946 0637",
  "website": "https://www.cornerlotbakery.com/",
  "rating": 4.8,
  "metrics": { "reviews": 913 },
  "hours": [
    { "day": "monday", "hours": "8 AM–6 PM" },
    { "day": "tuesday", "hours": "8 AM–6 PM" },
    // … 5 more
  ],
  "image_url": "https://lh3.googleusercontent.com/p/IT7z8Jmt4RCONJ-47a7cDquGFiEw6QWRJFH2LLK_=w408-h306"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/google_maps/places/search.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/place/)
