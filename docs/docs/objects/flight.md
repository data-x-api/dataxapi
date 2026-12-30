# Flight object

The Flight object has 14 fields and is returned by 1 endpoint on Google Search. A call costs $0.0030. It is a preview structure and may still change.

For machines: [flight schema](https://dataxapi.com/openapi.json#/components/schemas/flight), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `flight_numbers` | text | `compact` | Flight numbers, those of a connection in order, such as BA178, BA950 |
| `airline` | text | `compact` | Airline |
| `price` | number | `compact` | Price for all travelers; null where Google shows none |
| `price_covers` | text | `compact` | one_way: this flight alone; round_trip_from: the cheapest round trip that goes out on this flight: `one_way`, `round_trip_from` |
| `currency` | text | `compact` | Currency of the prices |
| `stops` | integer | `compact` | Stops; 0 is nonstop |
| `duration_minutes` | integer | `compact` | Total minutes, layovers included |
| `co2_kg` | integer | `standard` | Estimated CO2, in kilograms |
| `legs` | list of object | `compact` | Each leg |
| `legs[].flight_number` | text | `compact` | Flight number |
| `legs[].departure_airport` | text | `compact` | Departure airport code |
| `legs[].arrival_airport` | text | `compact` | Arrival airport code |
| `legs[].departs_at` | text | `compact` | Local departure time, such as 2027-03-10 08:15 |
| `legs[].arrives_at` | text | `compact` | Local arrival time |
| `legs[].duration_minutes` | integer | `compact` | Minutes in the air |

## Endpoints that return Flight

### Google Search

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Google Flights search](https://dataxapi.com/apis/google_search/flights/search.md) | `GET /v1/google_search/flights/search` | Flight list | $0.0030 / call |

## Example

One item from `google_search.flights.search`, as recorded 2026-12-26 13:48 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "flight_numbers": "EX178",
  "airline": "Example Airways",
  "price": 315,
  "price_covers": "one_way",
  "currency": "USD",
  "stops": 0,
  "duration_minutes": 427,
  "co2_kg": 613,
  "legs": [
    {
      "flight_number": "EX178",
      "departure_airport": "JFK",
      "arrival_airport": "LHR",
      "departs_at": "2027-03-10 09:33",
      "arrives_at": "2027-03-10 21:40",
      "duration_minutes": 427
    }
  ]
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/google_search/flights/search.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/flight/)
