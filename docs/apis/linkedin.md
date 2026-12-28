# LinkedIn API

13 endpoints read LinkedIn: posts, companies, ad library. From $0.0008 a call. No LinkedIn login and no cookie; a failed call is free.

> 13 endpoints. How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Generated from catalog revision 1de0c4eb5998179e, price book 192.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| LinkedIn Ad Library search | Keyword · `GET /v1/linkedin/ads/search` | Ad list | $0.0020/call |
| LinkedIn post search | Keyword · `GET /v1/linkedin/posts/search` | Post list | $0.0020/call |
| LinkedIn job search | Keyword · `GET /v1/linkedin/jobs/search` | Job list | $0.0008/call |
| LinkedIn company search | Keyword · `GET /v1/linkedin/companies/search` | Account list | $0.0080/call |

## linkedin.ads.get

Get one ad of the LinkedIn Ad Library by its ID or link: advertiser, text, headline, images and videos, landing page, first and last day shown, bracket of impressions, the languages and locations targeted. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: LinkedIn ad detail API
- Request: `GET /v1/linkedin/ads/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/linkedin/ads/get.md

## linkedin.ads.search

Search the ads of the LinkedIn Ad Library by keyword or by the company that advertises: advertiser, text, headline, images and videos, landing page, first and last day shown, bracket of impressions, the languages and locations targeted; can be limited to a country. Up to 24 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: LinkedIn Ad Library search API
- Request: `GET /v1/linkedin/ads/search`
- Parameters: `query`, `advertiser`, `region`, `cursor`, `limit`, `view`, `fields`; give exactly one of query, advertiser
- Whole contract: https://dataxapi.com/apis/linkedin/ads/search.md

## linkedin.companies.get

Get a LinkedIn company page by handle or link: name, description, followers, employee count, industry, size, kind of company, headquarters, website. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: LinkedIn company page API
- Request: `GET /v1/linkedin/companies/get`
- Parameters: `username`, `url`, `view`, `fields`; give exactly one of username, url
- Whole contract: https://dataxapi.com/apis/linkedin/companies/get.md

## linkedin.companies.posts.list

Get the latest posts a LinkedIn company page shows publicly (up to 10), by handle or link: ID, link, text, time. No author and no counts, which the post capability gives; this page only, with no older page. Up to 10 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: LinkedIn company posts API
- Request: `GET /v1/linkedin/companies/posts/list`
- Parameters: `username`, `url`, `view`, `fields`; give exactly one of username, url
- Whole contract: https://dataxapi.com/apis/linkedin/companies/posts/list.md

## linkedin.posts.get

Get one LinkedIn post by its activity ID or link: text, author, time, reaction count, comment count, images. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: LinkedIn post detail API
- Request: `GET /v1/linkedin/posts/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/linkedin/posts/get.md

## linkedin.posts.search

Find public LinkedIn posts by search terms: text, author, time, reaction count, comment count; can be limited to a recent period. Results come from a web search engine's index of LinkedIn, not LinkedIn's own search, and are not complete. Up to 10 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: LinkedIn post search API
- Request: `GET /v1/linkedin/posts/search`
- Parameters: `query` (required), `published_within`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/linkedin/posts/search.md

## linkedin.posts.transcript.get

Get what is said in the video of a LinkedIn post by its activity ID or link, as one text. Only where LinkedIn itself publishes a transcript with the video; most videos have none. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: LinkedIn video transcript API
- Request: `GET /v1/linkedin/posts/transcript/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/linkedin/posts/transcript/get.md

## linkedin.users.get

Get a person's public LinkedIn profile by the handle in its link: name, headline, about, location, followers, connections, work history, education and skills. Only what the profile shows publicly; no email, phone or other contact details. One object a call; $0.0040 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: LinkedIn profile API
- Request: `GET /v1/linkedin/users/get`
- Parameters: `username`, `url`, `view`, `fields`; give exactly one of username, url
- Whole contract: https://dataxapi.com/apis/linkedin/users/get.md

## linkedin.users.posts.list

Get the posts a person published on LinkedIn, newest first, by the handle in their profile's link: text, time, reactions, comments, reposts and pictures. Up to 50 a page, with more pages behind a cursor. Their own posts only, not others' posts they reposted. Up to 50 items a call; $0.0080 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: LinkedIn profile posts API
- Request: `GET /v1/linkedin/users/posts/list`
- Parameters: `username`, `url`, `cursor`, `limit`, `view`, `fields`; give exactly one of username, url
- Whole contract: https://dataxapi.com/apis/linkedin/users/posts/list.md

## linkedin.jobs.search

Search LinkedIn's public job listings by keyword, optionally in a place: title, the company hiring with its page and logo, where the work is, and the listing's link. Ten a page, with more pages behind a cursor. No description, pay or date posted. Up to 10 items a call; $0.0008 per call. Errors and timeouts are not charged.

- Name: LinkedIn job search API
- Request: `GET /v1/linkedin/jobs/search`
- Parameters: `query` (required), `location`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/linkedin/jobs/search.md

## linkedin.companies.search

Search LinkedIn company pages by keyword, up to 20 in one answer and no further pages: ID, handle, name, logo, industry and place. The handle goes unchanged to the company page and company posts endpoints. Up to 20 items a call; $0.0080 per call. Errors and timeouts are not charged.

- Name: LinkedIn company search API
- Request: `GET /v1/linkedin/companies/search`
- Parameters: `query` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/linkedin/companies/search.md

## linkedin.posts.comments.list

Use a LinkedIn post link to get up to 10 comments on that post in a single page. The returned comments are sorted from newest to oldest. Fields include text, time, likes, replies, whether pinned or edited, and the commenter's name, handle, picture and profile headline. $0.0050 per call. Errors and timeouts are not charged.

- Name: LinkedIn post comments API
- Request: `GET /v1/linkedin/posts/comments/list`
- Parameters: `url` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/linkedin/posts/comments/list.md

## linkedin.jobs.get

Look up one LinkedIn job by ID: company, location, full description, date posted and apply link. One object a call; $0.0030 per call. Errors and timeouts are not charged.

- Name: LinkedIn job details API
- Request: `GET /v1/linkedin/jobs/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/linkedin/jobs/get.md

## Open-source tools on GitHub

- [Example code for the ad libraries](https://github.com/data-x-api/ad-library-api)
- [See a competitor's ads](https://github.com/data-x-api/competitor-ads-finder)
