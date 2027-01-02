# Facebook API

12 endpoints read Facebook: posts, pages. From $0.0007 a call. No Facebook login and no cookie; a failed call is free.

> 12 endpoints. How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Generated from catalog revision b69f90945cac4a0f, price book 202.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Facebook event search | Keyword · `GET /v1/facebook/events/search` | Event list | $0.0020/call |
| Facebook post search | Keyword · `GET /v1/facebook/posts/search` | Post list | $0.0250/call |
| Facebook page search | Keyword · `GET /v1/facebook/pages/search` | Account list | $0.0035/call |
| Facebook video transcript | Post ID · `GET /v1/facebook/posts/transcript/get` | Transcript | $0.0020/call |

## facebook.pages.get

Get a public Facebook page by handle, ID or link: name, intro, follower count, likes, category, website, creation date. It also gives the page's ID in Meta's ad library, what getting its ads takes. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Facebook page profile API
- Request: `GET /v1/facebook/pages/get`
- Parameters: `id`, `username`, `url`, `view`, `fields`; give exactly one of id, username, url
- Whole contract: https://dataxapi.com/apis/facebook/pages/get.md

## facebook.pages.posts.list

Get a page of the posts a Facebook page published, by page ID, handle or link: text, time, reaction count, comment count, images; shares and views come from the post capability. Three posts a page, with older pages behind a cursor. Up to 3 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Facebook page posts API
- Request: `GET /v1/facebook/pages/posts/list`
- Parameters: `id`, `username`, `url`, `cursor`, `limit`, `view`, `fields`; give exactly one of id, username, url
- Whole contract: https://dataxapi.com/apis/facebook/pages/posts/list.md

## facebook.posts.comments.list

Get a page of the comments on a Facebook post or reel by the post's ID: text, commenter, reactions, reply count, time posted. Up to 10 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Facebook post comments API
- Request: `GET /v1/facebook/posts/comments/list`
- Parameters: `id` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/facebook/posts/comments/list.md

## facebook.posts.get

Get one Facebook post or reel by its link: text, author, time, reaction count, comment count, shares, views, images. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Facebook post detail API
- Request: `GET /v1/facebook/posts/get`
- Parameters: `url` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/facebook/posts/get.md

## facebook.pages.reels.list

Get a page of the reels a Facebook page published, by handle or link: caption, time, play count, length, still and video address. Ten a page, with older pages behind a cursor. Up to 10 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Facebook page reels API
- Request: `GET /v1/facebook/pages/reels/list`
- Parameters: `username`, `url`, `cursor`, `limit`, `view`, `fields`; give exactly one of username, url
- Whole contract: https://dataxapi.com/apis/facebook/pages/reels/list.md

## facebook.groups.posts.list

Get a page of the posts of a public Facebook group, by its number, the name in its link or its link: text, poster, time, reaction count, comment count, picture. Three or four a page, in the order the group shows them, with more pages behind a cursor. Up to 4 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Facebook group posts API
- Request: `GET /v1/facebook/groups/posts/list`
- Parameters: `id`, `url`, `cursor`, `limit`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/facebook/groups/posts/list.md

## facebook.events.search

Search public Facebook events by keyword, five a page with more pages behind a cursor: name, start, the time as the page words it in local time, place, whether online, going and interested counts, cover. Events already over are found too. Up to 5 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Facebook event search API
- Request: `GET /v1/facebook/events/search`
- Parameters: `query` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/facebook/events/search.md

## facebook.events.get

Get a public Facebook event by its ID or link: name, description, start and end, the time as the page words it in local time, place (name, address, city, latitude and longitude), whether online, whether canceled, going and interested counts, cover. One object a call; $0.0007 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Facebook event detail API
- Request: `GET /v1/facebook/events/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/facebook/events/get.md

## facebook.posts.search

Search public Facebook posts by keyword, as Facebook's own search box does: text, poster, time, reaction, comment and share counts, pictures; can be narrowed by publication date. Up to 20 posts, one page. Up to 20 items a call; $0.0250 per call. Errors and timeouts are not charged.

- Name: Facebook post search API
- Request: `GET /v1/facebook/posts/search`
- Parameters: `query` (required), `since`, `until`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/facebook/posts/search.md

## facebook.posts.transcript.get

Get what is said in a Facebook reel or video post by the post's ID, as one text, with the video's length. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Facebook video transcript API
- Request: `GET /v1/facebook/posts/transcript/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/facebook/posts/transcript/get.md

## facebook.pages.search

Search Facebook pages by keyword: name, username, picture, verified mark and followers. Up to 10 items a call; $0.0035 per call. Errors and timeouts are not charged.

- Name: Facebook page search API
- Request: `GET /v1/facebook/pages/search`
- Parameters: `query` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/facebook/pages/search.md

## facebook.marketplace.products.get

Look up asking price, currency, condition, location and sold or pending flags by listing ID. Sold listings are billed normally. No charge if not found. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Facebook Marketplace listing details API
- Request: `GET /v1/facebook/marketplace/products/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/facebook/marketplace/products/get.md

## Open-source tools on GitHub

- [Example code for the ad libraries](https://github.com/data-x-api/ad-library-api)
- [See a competitor's ads](https://github.com/data-x-api/competitor-ads-finder)
