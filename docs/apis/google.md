# Google Ads API

5 endpoints read Google Ads: ad library, advertisers. From $0.0020 a call. No Google Ads login and no cookie; a failed call is free.

> 5 endpoints. How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Generated from catalog revision 1de0c4eb5998179e, price book 192.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Google advertiser search | Keyword · `GET /v1/google/advertisers/search` | Advertiser list | $0.0020/call |
| Google ad detail | Ad ID or URL · `GET /v1/google/ads/get` | Ad | $0.0020/call |
| Google Ads Transparency Center video links | Ad ID or URL · `GET /v1/google/ads/media/get` | Ad | $0.0030/call |
| Google advertiser's ads | ID · `GET /v1/google/advertisers/ads/list` | Ad list | $0.0020/call |

## google.ads.get

Get one ad of the Google Ads Transparency Center by its ID or link: format, headline, description, landing page, images and videos, when it was first and last shown, the countries or regions it was shown in, and the range of total impressions where the center publishes it. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Google ad detail API
- Request: `GET /v1/google/ads/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/google/ads/get.md

## google.ads.media.get

Get a Google Ads Transparency Center ad's available YouTube IDs and watch links, or its still images and their text. Ask by the ad's ID or link, with view=full. Not every variation has a YouTube video: one the center plays itself comes with its video file's address where that address lasts, and with none where it is good only for the one who asked; one of words alone comes with its words only; length, headline, description and button text come where the variation has them. Some ads take about 15 seconds. One object a call; $0.0030 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Google Ads Transparency Center video links API
- Request: `GET /v1/google/ads/media/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/google/ads/media/get.md

## google.advertisers.ads.list

Get an advertiser's ads from the Google Ads Transparency Center, by the advertiser's ID: format (text, image, video), when each was first and last shown, and a picture of it; can be limited to a country and to one format. 40 ads a page; what an ad says and where it leads come from the Google ad capability. Up to 40 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Google advertiser's ads API
- Request: `GET /v1/google/advertisers/ads/list`
- Parameters: `id` (required), `region`, `type`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/google/advertisers/ads/list.md

## google.domains.ads.list

Find ads in the Google Ads Transparency Center that lead to a website domain. Each ad names its advertiser, including affiliates that send traffic to the site. Filter by country and get up to 40 ads per page. Up to 40 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Google ads by website domain API
- Request: `GET /v1/google/domains/ads/list`
- Parameters: `domain` (required), `region`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/google/domains/ads/list.md

## google.advertisers.search

Find advertisers in the Google Ads Transparency Center by name: ID, name, the country or region they are registered in, and the center's estimate of how many ads they have. The ID is what the advertiser's ads are asked for by. Up to 10 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Google advertiser search API
- Request: `GET /v1/google/advertisers/search`
- Parameters: `query` (required), `region`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/google/advertisers/search.md

## Open-source tools on GitHub

- [Example code for the ad libraries](https://github.com/data-x-api/ad-library-api)
- [See a competitor's ads](https://github.com/data-x-api/competitor-ads-finder)
