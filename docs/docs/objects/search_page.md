# Search results page object

4 endpoints on 4 platforms return the Search results page object with the same 45 fields, so code written for one platform reads the others unchanged. A call costs from $0.00108. It is a preview structure and may still change.

For machines: [search_page schema](https://dataxapi.com/openapi.json#/components/schemas/search_page), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `query` | text | `compact` | Query |
| `results` | list of object | `compact` | Organic results |
| `results[].position` | integer | `compact` | Position |
| `results[].title` | text | `compact` | Title |
| `results[].url` | link | `compact` | URL |
| `results[].domain` | text | `compact` | Domain |
| `results[].snippet` | text | `compact` | Snippet |
| `results[].published_at` | text | `compact` | Date |
| `features` | list of object | `compact` | Search engine blocks |
| `features[].type` | text | `compact` | Block type |
| `features[].title` | text | `compact` | Title |
| `features[].url` | link | `compact` | URL |
| `ads` | list of object | `compact` | Ads |
| `ads[].position` | integer | `compact` | Position |
| `ads[].title` | text | `compact` | Title |
| `ads[].url` | link | `compact` | URL |
| `ads[].advertiser` | text | `compact` | Advertiser |
| `ads[].text` | text | `compact` | Ad text |
| `ads[].block` | text | `compact` | Placement |
| `ads[].sitelinks` | list of text | `compact` | Sitelinks |
| `ads[].badges` | list of text | `compact` | Badges |
| `related_searches` | list of text | `compact` | Related searches |
| `people_also_ask` | list of text | `compact` | People also ask |
| `videos` | list of object | `compact` | Videos |
| `videos[].position` | integer | `compact` | Position |
| `videos[].title` | text | `compact` | Title |
| `videos[].url` | link | `compact` | URL |
| `videos[].platform` | text | `compact` | Platform |
| `videos[].author` | text | `compact` | Author |
| `videos[].published_at` | text | `compact` | Date |
| `videos[].duration_seconds` | integer | `compact` | Duration in seconds |
| `products` | list of object | `compact` | Products |
| `products[].position` | integer | `compact` | Position |
| `products[].title` | text | `compact` | Title |
| `products[].url` | link | `compact` | URL |
| `products[].product_id` | text | `compact` | Product ID |
| `products[].price` | number | `compact` | Price |
| `products[].price_text` | text | `compact` | Price text |
| `products[].original_price` | number | `compact` | Original price |
| `products[].currency` | text | `compact` | Currency |
| `products[].seller` | text | `compact` | Seller |
| `products[].brand` | text | `compact` | Brand |
| `products[].image_url` | link | `compact` | Image |
| `products[].review_count` | integer | `compact` | Review count |
| `products[].rating` | number | `compact` | Rating |
| `products[].sponsored` | yes/no | `compact` | Sponsored placement |
| `ai_summary` | object | `compact` | AI summary |
| `ai_summary.text` | text | `compact` | Text |
| `ai_summary.citations` | list of object | `compact` | Sources |
| `ai_summary.citations[].title` | text | `compact` | Title |
| `ai_summary.citations[].url` | link | `compact` | URL |
| `ai_summary.citations[].usage` | text | `compact` | Usage |

## Endpoints that return Search results page

### Google Search

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Google SERP](https://dataxapi.com/apis/google_search/full/results/search.md) | `GET /v1/google_search/full/results/search` | Search results page | $0.00138 / call |

### Bing

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Bing SERP](https://dataxapi.com/apis/bing/full/results/search.md) | `GET /v1/bing/full/results/search` | Search results page | $0.0045 / call |

### Naver

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Naver search results](https://dataxapi.com/apis/naver/results/search.md) | `GET /v1/naver/results/search` | Search results page | $0.00108 / call |

### Yahoo

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Yahoo search results](https://dataxapi.com/apis/yahoo/results/search.md) | `GET /v1/yahoo/results/search` | Search results page | $0.0036 / call |

## Example

One item from `google_search.full.results.search`, as recorded 2026-12-18 09:12 UTC. Names, text, IDs and links are examples; the figures are as recorded.

```jsonc
{
  "query": "coffee grinder",
  "results": [
    {
      "position": 1,
      "title": "How to choose a manual coffee grinder",
      "url": "https://dailybrew.example.org/results/coffee-grinder",
      "domain": "dailybrew.example.org",
      "snippet": "Compare burr materials, grind consistency and capacity for home brewing.",
      "published_at": null
    },
    {
      "position": 2,
      "title": "How to choose a electric coffee grinder",
      "url": "https://millworks.example.org/results/coffee-grinder",
      "domain": "millworks.example.org",
      "snippet": "Compare burr materials, grind consistency and capacity for home brewing.",
      "published_at": null
    },
    // … 5 more
  ],
  "features": [],
  "related_searches": [
    "coffee grinder for espresso",
    "manual coffee grinder",
    // … 6 more
  ],
  "people_also_ask": [
    "What grind size works for espresso?",
    "How do I clean a burr grinder?",
    // … 6 more
  ],
  "videos": [
    {
      "position": 1,
      "title": "How to choose a manual coffee grinder",
      "url": "https://dailybrew.example.org/videos/coffee-grinder",
      "platform": "Brew Clips",
      "author": "Daily Brew",
      "published_at": "2026-09-24",
      "duration_seconds": 384
    },
    {
      "position": 2,
      "title": "How to choose a electric coffee grinder",
      "url": "https://millworks.example.org/videos/coffee-grinder",
      "platform": "Brew Clips",
      "author": "Mill Works",
      "published_at": "2026-10-12",
      "duration_seconds": 931
    },
    // … 1 more
  ],
  "products": [
    {
      "position": 1,
      "title": "Manual Burr Coffee Grinder",
      "url": null,
      "product_id": null,
      "price": 43.99,
      "price_text": "$43.99",
      "original_price": null,
      "currency": "USD",
      "seller": "Daily Brew",
      "brand": null,
      "image_url": null,
      "review_count": null,
      "rating": null,
      "sponsored": null
    },
    {
      "position": 2,
      "title": "Electric Burr Coffee Grinder",
      "url": null,
      "product_id": null,
      "price": 12.58,
      "price_text": "$12.58",
      "original_price": null,
      "currency": "USD",
      "seller": "Mill Works",
      "brand": null,
      "image_url": null,
      "review_count": null,
      "rating": null,
      "sponsored": null
    },
    // … 14 more
  ]
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/google_search/full/results/search.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/search_page/)
