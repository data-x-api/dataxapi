# Event object

The Event object has 18 fields and is returned by 2 endpoints on Facebook. A call costs from $0.0007. It is a preview structure and may still change.

For machines: [event schema](https://dataxapi.com/openapi.json#/components/schemas/event), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

An Event is a public gathering set up on Facebook: its name, when it starts (`start_time`, in UTC) and the time as the page words it in local time (`time_text`), where it is held (`place`, or online), and how many people said they are going or interested.

`id` is the number in the event's link: pass it unchanged to the event detail endpoint, which adds the description, the end, the address with latitude and longitude, and whether it is canceled. An event is no Post: it has no author's text or likes, and who hosts it is not given.

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `id` | text | `compact` | ID of the event, the number in its link; pass it unchanged to the event detail endpoint |
| `url` | link | `compact` | Link to the event's page |
| `name` | text | `compact` | Name of the event, as its host wrote it |
| `description` | text | `standard` | What the host wrote about the event; null where they wrote nothing |
| `start_time` | time | `compact` | When it starts |
| `end_time` | time | `standard` | When it ends; null where no end is given |
| `time_text` | text | `standard` | The event's time as the platform shows it, in the event's local time and time zone |
| `is_online` | yes/no | `standard` | Whether the event is online |
| `is_canceled` | yes/no | `standard` | Whether the event is canceled |
| `place` | object | `compact` | Where it is held; null for an event online or one that names no place |
| `place.id` | text | `standard` | ID of the place on the platform |
| `place.name` | text | `compact` | Name of the place, as the platform shows it (for some it is an address) |
| `place.address` | text | `standard` | Full address, as the platform shows it |
| `place.city` | text | `standard` | The city it is in, as the platform shows it |
| `place.latitude` | number | `standard` | Latitude, in decimal degrees |
| `place.longitude` | number | `standard` | Longitude, in decimal degrees |
| `metrics` | object | `compact` | Event counts |
| `metrics.going` | integer | `compact` | People who said they are going |
| `metrics.interested` | integer | `compact` | People who said they are interested |
| `cover_url` | link | `standard` | The event's cover picture |

## Endpoints that return Event

### Facebook

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Facebook event search](https://dataxapi.com/apis/facebook/events/search.md) | `GET /v1/facebook/events/search` | Event list | $0.0020 / call |
| [Facebook event detail](https://dataxapi.com/apis/facebook/events/get.md) | `GET /v1/facebook/events/get` | Event | $0.0007 / call |

## Example

One item from `facebook.events.search`, as recorded 2026-12-02 08:23 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "id": "1083805192834143",
  "url": "https://www.facebook.com/events/1083805192834143/",
  "name": "Jazz Festival Meetup",
  "start_time": "2026-08-21T21:00:00.000Z",
  "time_text": "Fri, Aug 21, 2026 at 9:00 PM UTC",
  "is_online": false,
  "place": { "id": "1905947784379506", "name": "The Warehouse on 5th" },
  "metrics": { "going": 54, "interested": 510 },
  "cover_url": "https://scontent.xx.fbcdn.net/v/t39.35426-6/473967939_191568712937062_n.jpg"
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/facebook/events/search.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/event/)
