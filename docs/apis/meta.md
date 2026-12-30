# Meta Ad Library API

7 endpoints read Meta Ad Library: ad library, advertisers. From $0.0020 a call. No Meta Ad Library login and no cookie; a failed call is free.

> 7 endpoints. How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Generated from catalog revision 25282316053e765a, price book 196.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Meta Ad Library search | Keyword · `GET /v1/meta/ads/search` | Ad list | $0.0020/call |
| Meta advertiser search | Keyword · `GET /v1/meta/advertisers/search` | Advertiser list | $0.0020/call |
| Meta ad video transcript | Ad ID or URL · `GET /v1/meta/ads/transcript/get` | Transcript | $0.0020/call |
| Meta Ad Library history search | Keyword · `GET /v1/meta/ads/history/search` | Ad list | $0.0020/call |

## meta.ads.get

Get one ad of the Meta Ad Library by its library ID or link: advertiser, text, headline, images and videos, landing page, first and last day shown, the platforms it is delivered on, and whether it is still running. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Meta ad detail API
- Request: `GET /v1/meta/ads/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/meta/ads/get.md

## meta.ads.search

Search the ads running now in the Meta Ad Library (Facebook, Instagram and Meta's other apps) by keyword: advertiser, text, headline, images and videos, landing page, first and last day shown; can be limited to a country and to image or video ads, sorted by impressions or newest first. 30 ads a page. Up to 30 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Meta Ad Library search API
- Request: `GET /v1/meta/ads/search`
- Parameters: `query` (required), `region`, `sort`, `type`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/meta/ads/search.md

## meta.ads.history.search

Search running and stopped ads in the Meta Ad Library by keyword. Filter by campaign status, dates shown, country and creative type, or match an exact phrase. Up to 30 ads per page. Up to 30 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Meta Ad Library history search API
- Request: `GET /v1/meta/ads/history/search`
- Parameters: `query` (required), `region`, `sort`, `type`, `status`, `since`, `until`, `match`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/meta/ads/history/search.md

## meta.ads.transcript.get

Get what is said in the video of a Meta Ad Library ad by its library ID or link, as one text. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Meta ad video transcript API
- Request: `GET /v1/meta/ads/transcript/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/meta/ads/transcript/get.md

## meta.advertisers.ads.list

Get the ads an advertiser (a Facebook page) is running now in the Meta Ad Library, by the page's ID: text, headline, images and videos, landing page, first and last day shown; can be limited to a country and to image or video ads, sorted by impressions or newest first. 30 ads a page. Up to 30 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Meta advertiser's ads API
- Request: `GET /v1/meta/advertisers/ads/list`
- Parameters: `id` (required), `region`, `sort`, `type`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/meta/advertisers/ads/list.md

## meta.advertisers.ads.history.list

Find an advertiser's running and stopped ads in the Meta Ad Library by its page ID. Filter by campaign status, dates shown, country and creative type. Up to 30 ads per page. Up to 30 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Meta advertiser ad history API
- Request: `GET /v1/meta/advertisers/ads/history/list`
- Parameters: `id` (required), `region`, `sort`, `type`, `status`, `since`, `until`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/meta/advertisers/ads/history/list.md

## meta.advertisers.search

Find advertisers (Facebook pages) in the Meta Ad Library by name: ID, name, picture, category, page likes, the linked Instagram account. The ID is what the advertiser's ads are asked for by. Up to 15 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Meta advertiser search API
- Request: `GET /v1/meta/advertisers/search`
- Parameters: `query` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/meta/advertisers/search.md

## Open-source tools on GitHub

- [Example code for the ad libraries](https://github.com/data-x-api/ad-library-api)
- [See a competitor's ads](https://github.com/data-x-api/competitor-ads-finder)
