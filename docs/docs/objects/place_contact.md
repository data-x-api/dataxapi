# Business contact object

The Business contact object has 19 fields and is returned by 1 endpoint on Google Maps. A call costs $0.0050. It is a preview structure and may still change.

For machines: [place_contact schema](https://dataxapi.com/openapi.json#/components/schemas/place_contact), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | ID of the place (Google's place ID); pass it unchanged to the endpoint that lists the place's reviews |
| `url` | link | `compact` | Link that opens the business on the map |
| `name` | text | `compact` | Name of the business |
| `category` | text | `compact` | Main category, in the map's words (such as Plumber) |
| `address` | text | `compact` | Full address |
| `latitude` | number | `standard` | Latitude |
| `longitude` | number | `standard` | Longitude |
| `phone` | text | `compact` | Phone number on the map; null where there is none |
| `website` | link | `compact` | Its website; null where there is none |
| `emails` | list of text | `compact` | Email addresses published on its website; empty where none was found |
| `other_phones` | list of text | `standard` | Other phone numbers on its website, as written there |
| `facebook` | list of link | `compact` | Facebook pages found on its website; empty where there are none |
| `instagram` | list of link | `compact` | Instagram pages found on its website; empty where there are none |
| `linkedin` | list of link | `compact` | LinkedIn pages found on its website; empty where there are none |
| `youtube` | list of link | `compact` | YouTube pages found on its website; empty where there are none |
| `tiktok` | list of link | `compact` | TikTok pages found on its website; empty where there are none |
| `x` | list of link | `compact` | X pages found on its website; empty where there are none |
| `rating` | number | `compact` | Visitors' rating, out of 5; null where nobody has reviewed it |
| `reviews` | integer | `compact` | Reviews |

## Endpoints that return Business contact

### Google Maps

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Google Maps business contacts](https://dataxapi.com/apis/google_maps/contacts/search.md) | `GET /v1/google_maps/contacts/search` | Business contact list | $0.0050 / call |

## Example

One item from `google_maps.contacts.search`, as recorded 2026-12-26 08:24 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "125922874746787638163",
  "url": "https://www.google.com/maps/place/?q=place_id:125922874746787638163",
  "name": "Pine Street Bakery",
  "category": "Bakery",
  "address": "372 Marylebone High St, London EC1R 4QL",
  "latitude": 51.5294378,
  "longitude": -0.1296096,
  "phone": "+44 20 7946 0186",
  "website": "https://www.pinestreetbakery.com/",
  "emails": [],
  "other_phones": ["+1 206 555 0148", "+1 206 555 0148"],
  "facebook": ["https://www.dataxapi.com/examples/125922874746787638163"],
  "instagram": ["https://www.dataxapi.com/examples/125922874746787638163"],
  "linkedin": [],
  "youtube": [],
  "tiktok": [],
  "x": [],
  "rating": 4.8,
  "reviews": 917
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/google_maps/contacts/search.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/place_contact/)
