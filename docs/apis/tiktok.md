# TikTok API

39 endpoints read TikTok: videos, hashtags, users, comments, ad library, Creative Center, TikTok Shop. From $0.0010 a call. No TikTok login and no cookie; a failed call is free.

> 39 endpoints. How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Generated from catalog revision 25282316053e765a, price book 196.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| TikTok Ads Library search | Keyword · `GET /v1/tiktok/ads/search` | Ad list | $0.0020/call |
| TikTok user search | Keyword · `GET /v1/tiktok/users/search` | Account list | $0.0020/call |
| TikTok video search | Keyword · `GET /v1/tiktok/videos/search` | Post list | $0.0020/call |
| TikTok Shop product search | Keyword · `GET /v1/tiktok/shop/products/search` | Product list | $0.0020/call |

## tiktok.ads.search

Search TikTok's public Ads Library (ads shown in Europe) by keyword or by the advertiser's name: advertiser, headline, videos and images, when each was first and last shown, and a bracket of people reached; newest first, 12 ads a page. This is the transparency record of ads, a different set from the Creative Center's Top Ads. Up to 12 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok Ads Library search API
- Request: `GET /v1/tiktok/ads/search`
- Parameters: `query`, `advertiser`, `cursor`, `limit`, `view`, `fields`; give exactly one of query, advertiser
- Whole contract: https://dataxapi.com/apis/tiktok/ads/search.md

## tiktok.ads.region.search

Search a country's TikTok Ads Library by keyword or advertiser name. Covers the EU, EEA, United Kingdom, Brazil and Turkey, returning ad headlines, advertiser names, dates shown and reach brackets. Up to 12 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok Ads Library search by country API
- Request: `GET /v1/tiktok/ads/region/search`
- Parameters: `region` (required), `query`, `advertiser`, `window`, `cursor`, `limit`, `view`, `fields`; give exactly one of query, advertiser
- Whole contract: https://dataxapi.com/apis/tiktok/ads/region/search.md

## tiktok.ads.get

Get one ad of TikTok's public Ads Library by its ID or link: advertiser, headline, videos and images, landing page, when it was first and last shown, the countries it was shown in and the campaign's objective. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: TikTok Ads Library ad detail API
- Request: `GET /v1/tiktok/ads/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/tiktok/ads/get.md

## tiktok.comments.replies.list

Get a page of the replies to a TikTok comment, by the comment's ID and its video's ID, 20 a page: text, replier, likes, time posted, which reply it answers. Up to 20 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok comment replies API
- Request: `GET /v1/tiktok/comments/replies/list`
- Parameters: `id` (required), `post_id` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/comments/replies/list.md

## tiktok.creative_center.ads.get

Get one Top Ad of TikTok's Creative Center by its ID: the ad's video, caption, brand name, landing page, likes, comments, shares, length, campaign objective, industry code and the countries it ran in. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok Creative Center Top Ad detail API
- Request: `GET /v1/tiktok/creative_center/ads/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/creative_center/ads/get.md

## tiktok.creative_center.ads.metrics

Get one Top Ad of TikTok's Creative Center second by second (its page's "Interactive time analysis"): the click-through rate, conversion rate, clicks, conversions or viewer retention at each second of the video (one of the five), the seconds the Creative Center marks as highlights, and where the material stands in its industry. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok Creative Center Top Ad second by second API
- Request: `GET /v1/tiktok/creative_center/ads/metrics`
- Parameters: `id` (required), `metric`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/creative_center/ads/metrics.md

## tiktok.creative_center.ads.top.get

Get TikTok Creative Center Top Ad details by material ID, including where it ran, its landing page, budget tier, click-through rank, campaign objectives and engagement counts. Includes Creative Center's keywords, creative pattern labels and voice-over flag when available. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: TikTok Creative Center Top Ads material detail API
- Request: `GET /v1/tiktok/creative_center/ads/top/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/creative_center/ads/top/get.md

## tiktok.creative_center.ads.top.list

Get TikTok Creative Center Top Ads for a selected country, including video, caption, likes, click-through rank, budget tier, campaign objective, the landing page and its domain, and the countries each ad ran in. Filter by industry, objective and language. A call takes 10–25 seconds. Up to 20 items a call; $0.0700 per call. Errors and timeouts are not charged.

- Name: TikTok Creative Center Top Ads by country API
- Request: `GET /v1/tiktok/creative_center/ads/top/list`
- Parameters: `region` (required), `window`, `order`, `industry_code`, `objective`, `lang`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/creative_center/ads/top/list.md

## tiktok.creative_center.ads.top.search

Up to 20 TikTok Top Ads a call that ran in one country, by keyword; view=full adds any videos, engagement and markets. $0.12 per call. Errors and timeouts are not charged.

- Name: TikTok Top Ads search by keyword and country API
- Request: `GET /v1/tiktok/creative_center/ads/top/search`
- Parameters: `query` (required), `region` (required), `window`, `sort`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/creative_center/ads/top/search.md

## tiktok.creative_center.ads.search

Search the Top Ads of TikTok's Creative Center by keyword: the ad's video, caption, brand name, likes, length and campaign objective; one country at a time, over a chosen period, in the Creative Center's own order or by likes. 20 ads a page. This is a showcase of ads that did well, not an ad library: it has no dates. Up to 20 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok Creative Center Top Ads search API
- Request: `GET /v1/tiktok/creative_center/ads/search`
- Parameters: `query` (required), `region`, `window`, `sort`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/creative_center/ads/search.md

## tiktok.hashtags.videos.list

Get a page of the TikTok videos under a hashtag, by its name, about 20 a page: caption, author, engagement counts, cover and play address. Up to 20 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: TikTok hashtag videos API
- Request: `GET /v1/tiktok/hashtags/videos/list`
- Parameters: `id` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/hashtags/videos/list.md

## tiktok.users.get

Get a TikTok user's profile by handle or ID: name, bio, follower, following and video counts, likes received, verification. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok user profile API
- Request: `GET /v1/tiktok/users/get`
- Parameters: `id`, `username`, `view`, `fields`; give exactly one of id, username
- Whole contract: https://dataxapi.com/apis/tiktok/users/get.md

## tiktok.users.search

Search TikTok accounts by keyword, 30 a page: handle, name, follower, following and video counts, likes received. Up to 30 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok user search API
- Request: `GET /v1/tiktok/users/search`
- Parameters: `query` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/users/search.md

## tiktok.users.videos.list

Get a page of the videos a TikTok user posted, by handle, 10 a page: caption, engagement counts, time posted, cover and play address; newest or most popular first. Up to 10 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: TikTok user videos API
- Request: `GET /v1/tiktok/users/videos/list`
- Parameters: `username` (required), `sort`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/users/videos/list.md

## tiktok.videos.comments.list

Get a page of comments on a TikTok video by ID or link, 50 a page: text, commenter, likes, reply count, time posted. Each comment also says the commenter account's country or region. Up to 50 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok video comments API
- Request: `GET /v1/tiktok/videos/comments/list`
- Parameters: `id`, `url`, `cursor`, `limit`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/tiktok/videos/comments/list.md

## tiktok.videos.get

Get one TikTok video by ID or link: caption, author, like, comment, share, favorite and play counts, cover and play address. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: TikTok video detail API
- Request: `GET /v1/tiktok/videos/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/tiktok/videos/get.md

## tiktok.videos.search

Search TikTok videos by keyword, 30 a page; sort by relevance, likes or time posted, and limit how recently they were posted. Up to 30 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok video search API
- Request: `GET /v1/tiktok/videos/search`
- Parameters: `query` (required), `sort`, `published_within`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/videos/search.md

## tiktok.videos.transcript.get

Get what is said in a TikTok video by ID or link: the whole text and timed segments. lang chooses the language of the captions. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: TikTok video transcript API
- Request: `GET /v1/tiktok/videos/transcript/get`
- Parameters: `id`, `url`, `lang`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/tiktok/videos/transcript/get.md

## tiktok.shop.products.get

Get a TikTok Shop product in the United States by its ID: title, description, pictures, rating, reviews, units sold, the shop with its rating, followers and products on sale, and the price and shipping fee its page shows. The page's price runs about a shipping fee above the price in the shop's list and the search, which the product search gives. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok Shop product detail API
- Request: `GET /v1/tiktok/shop/products/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/shop/products/get.md

## tiktok.shop.products.reviews.list

Get the first 10 buyers' reviews of a TikTok Shop product in the United States by the product's ID: text, rating, time, variant bought, pictures. Up to 10 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok Shop product reviews API
- Request: `GET /v1/tiktok/shop/products/reviews/list`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/shop/products/reviews/list.md

## tiktok.shop.products.search

Search the products of TikTok Shop in the United States by terms: title, current and original price, rating, units sold, shop. About 48 items a call, 60 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok Shop product search API
- Request: `GET /v1/tiktok/shop/products/search`
- Parameters: `query` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/shop/products/search.md

## tiktok.shop.sellers.products.list

Get a page of the products a TikTok Shop seller in the United States has on sale by the seller's ID: title, current and original price, rating, reviews, units sold. Up to 20 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: TikTok Shop seller products API
- Request: `GET /v1/tiktok/shop/sellers/products/list`
- Parameters: `id` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/shop/sellers/products/list.md

## tiktok.users.followers.list

Get a page of the accounts following a TikTok user, by handle, 50 a page, newest followers first: handle, name, bio, follower, following and video counts, likes received, and each account's country or region and language, for where the followers are. Up to 50 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: TikTok user followers API
- Request: `GET /v1/tiktok/users/followers/list`
- Parameters: `username` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/users/followers/list.md

## tiktok.trends.list

Get the top 20 trending hashtags on TikTok in one country over the last 7 or 30 days: rank, name, ID, views and the number of videos posted with each. Up to 20 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok trending hashtags API
- Request: `GET /v1/tiktok/trends/list`
- Parameters: `board`, `region`, `window`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/trends/list.md

## tiktok.users.following.list

Get a page of the accounts a TikTok user follows, by handle, 20 a page with more pages behind a cursor: handle, name, avatar, when the account was made, follower, following and video counts, likes received, and the account's country or region. Up to 20 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: TikTok user following API
- Request: `GET /v1/tiktok/users/following/list`
- Parameters: `username` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/users/following/list.md

## tiktok.videos.trending

Get a batch of the videos TikTok's For You feed serves a viewer in one country, about 16, no further pages: caption, author, views, likes, comments, shares and saves, time posted, length, hashtags, cover and video address. It is a sample of the feed, different each time, not a ranked chart. About 16 items a call, 20 at most; $0.0015 per call. Errors and timeouts are not charged.

- Name: TikTok For You feed sample API
- Request: `GET /v1/tiktok/videos/trending`
- Parameters: `region`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/videos/trending.md

## tiktok.music.get

Get one TikTok sound (music) by its ID or the link to its music page: name, author, length, album, cover, and the number of videos posted with it as TikTok counts them. A song of the library or a video's original sound. One object a call; $0.0010 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: TikTok sound detail API
- Request: `GET /v1/tiktok/music/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/tiktok/music/get.md

## tiktok.music.videos.list

Get a page of the TikTok videos posted with a sound, as its music page lists them, by the sound's ID or the link to its music page, about 12 a page with more pages behind a cursor: caption, author, views, likes, comments, shares and saves, time posted, length, hashtags, cover and video address. About 12 items a call, 15 at most; $0.0010 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: TikTok sound videos API
- Request: `GET /v1/tiktok/music/videos/list`
- Parameters: `id`, `url`, `cursor`, `limit`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/tiktok/music/videos/list.md

## tiktok.videos.media.get

Give a TikTok video or photo post by ID or link and get the address of every file it has: the video without watermark in each quality (with width, height, codec, bit rate, size and when it expires), the cover, the background music, and each picture of a photo post. Where a signature says when an address expires, expires_at says so; another call gives new ones. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: TikTok video downloader, no watermark API
- Request: `GET /v1/tiktok/videos/media/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/tiktok/videos/media/get.md

## tiktok.shop.categories.list

Get a market's whole TikTok Shop category tree in one call: category ID, name and parent. About 240 items a call, 1000 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok Shop categories API
- Request: `GET /v1/tiktok/shop/categories/list`
- Parameters: `region` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/shop/categories/list.md

## tiktok.shop.categories.products.list

List TikTok Shop products by market and category ID: units sold, price, shop and images. Up to 15 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok Shop category products API
- Request: `GET /v1/tiktok/shop/categories/products/list`
- Parameters: `region` (required), `category_id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/shop/categories/products/list.md

## tiktok.shop.creators.get

Look up a TikTok creator's shop by username: followers, products promoted and total units sold. One object a call; $0.0015 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: TikTok Shop creator sales API
- Request: `GET /v1/tiktok/shop/creators/get`
- Parameters: `username` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/shop/creators/get.md

## tiktok.shop.creators.products.list

List the products in a TikTok creator's showcase by username: title, price, images and shop ID. Up to 20 items a call; $0.0025 per call. Errors and timeouts are not charged.

- Name: TikTok Shop creator showcase API
- Request: `GET /v1/tiktok/shop/creators/products/list`
- Parameters: `username` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/shop/creators/products/list.md

## tiktok.shop.keywords.related

Enter a word and get what the TikTok Shop US search box suggests, in order. Up to 20 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok Shop keyword suggestions API
- Request: `GET /v1/tiktok/shop/keywords/related`
- Parameters: `query` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/shop/keywords/related.md

## tiktok.shop.products.skus.list

Look up a TikTok Shop US product by ID to get each SKU’s ID, price and currency. About 3 items a call, 500 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok Shop variant prices API
- Request: `GET /v1/tiktok/shop/products/skus/list`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/shop/products/skus/list.md

## tiktok.shop.products.trending

Get the best-selling TikTok Shop products of a market with units sold, price and shop: Malaysia, Thailand, the Philippines, Singapore and Vietnam. Up to 20 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok Shop best sellers API
- Request: `GET /v1/tiktok/shop/products/trending`
- Parameters: `region` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/shop/products/trending.md

## tiktok.users.audience.metrics

See which countries a TikTok creator's audience comes from and each country's share, by username. One object a call; $0.0350 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: TikTok audience by country API
- Request: `GET /v1/tiktok/users/audience/metrics`
- Parameters: `username` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/users/audience/metrics.md

## tiktok.users.region.get

Look up the region code TikTok holds for an account, by username. One object a call; $0.0025 per call. Errors and timeouts are not charged.

- Name: TikTok account region API
- Request: `GET /v1/tiktok/users/region/get`
- Parameters: `username` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/users/region/get.md

## tiktok.trends.history.list

Up to three hashtags per daily market and industry ranking. Ranks may have gaps. Snapshots start on 2026-12-03 and coverage varies. Each ranking measures 7, 30 or 90 days. Up to 50 snapshots per page. Empty pages are free. Up to 50 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: TikTok hashtag ranking snapshots API
- Request: `GET /v1/tiktok/trends/history/list`
- Parameters: `region`, `industry`, `window`, `start_date`, `end_date`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/tiktok/trends/history/list.md

## Open-source tools on GitHub

- [Example code](https://github.com/data-x-api/tiktok-api)
- [Export posts and comments by keyword](https://github.com/data-x-api/social-media-export)
- [Daily report on competitors' posts](https://github.com/data-x-api/social-media-monitor)
- [Bulk video transcripts](https://github.com/data-x-api/bulk-video-transcripts)
- [Find viral videos from small creators](https://github.com/data-x-api/viral-video-finder)
- [See a competitor's ads](https://github.com/data-x-api/competitor-ads-finder)
