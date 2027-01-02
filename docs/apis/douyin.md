# Douyin API

56 endpoints read Douyin: videos, hashtags, users, comments, trends, keywords, trend-index, Xingtu. From $0.0015 a call. No Douyin login and no cookie; a failed call is free.

> 56 endpoints. How to call, pay and handle errors is the same everywhere: https://dataxapi.com/llms.txt

Generated from catalog revision b69f90945cac4a0f, price book 202.

## Common starting points

| Endpoint | Input and request | Returns | Price |
| --- | --- | --- | --- |
| Douyin video search | Keyword · `GET /v1/douyin/videos/search` | Post list | $0.0200/call |
| Douyin video comments | Video ID or URL · `GET /v1/douyin/videos/comments/list` | Comment list | $0.0020/call |
| Douyin user videos | User ID or URL · `GET /v1/douyin/users/videos/list` | Post list | $0.0020/call |
| Douyin video transcript (video to text) | Video ID or URL · `GET /v1/douyin/videos/transcript/get` | Transcript | $0.0020 / call + $0.0038 / minute recognised |

### How do I go from a Douyin search result to its creator and a comment thread?

Send a keyword as `query` to `douyin.videos.search`. Pass `author.id` to `douyin.users.get` for the profile and the video’s `id` to `douyin.videos.comments.list` for top-level comments. To expand one thread with `douyin.comments.replies.list`, use the comment ID as `id` and the original video ID as `post_id`. On December 11, 2026 one thread returned 20 replies and then 16, with 36 distinct reply IDs. Those two pages alone cost $0.0040. Budget $0.0280 for five successful calls covering one search page, one profile, one comment page and two reply pages.

## douyin.comments.replies.list

Get a page of the replies under a Douyin comment, by the comment's ID and its video's ID: text, replier, likes, time posted. Up to 20 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin comment replies API
- Request: `GET /v1/douyin/comments/replies/list`
- Parameters: `id` (required), `post_id` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/comments/replies/list.md

## douyin.hashtags.videos.list

Get a page of Douyin videos under a hashtag, by the hashtag's ID, in the platform's order, most liked first or newest first: caption, author, engagement counts, time posted. Up to 10 items a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Douyin hashtag videos API
- Request: `GET /v1/douyin/hashtags/videos/list`
- Parameters: `id` (required), `sort`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/hashtags/videos/list.md

## douyin.index.brands.history

Get a brand's day-by-day search, content and spread indexes on Douyin over a date range, from the platform's own index tool. An index is the platform's score, not a count; days are calendar days in China time (UTC+8). One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin trend-index brand trends API
- Request: `GET /v1/douyin/index/brands/history`
- Parameters: `brand` (required), `since`, `until`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/index/brands/history.md

## douyin.index.brands.metrics

Get the daily averages of a brand's search, content and spread indexes on Douyin over a date range, from the platform's own index tool, with the averages of every brand in its industry and of the industry's top 3, 5, 10, 15 and 30 to hold them against. An index is the platform's score, not a count. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin trend-index brand comparison API
- Request: `GET /v1/douyin/index/brands/metrics`
- Parameters: `brand` (required), `since`, `until`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/index/brands/metrics.md

## douyin.index.creators.videos.list

Get the videos the platform's own index tool lists as a Douyin account's top videos for a span of up to 30 days, by the account's numeric ID: up to twenty, most liked first, each with caption, link, day published, its engagement counts and followers gained. As recorded, the tool picks from what was published on the last day or two of the span, not from all of it: set the end date to the day you want. One page; no view counts. Up to 20 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin trend-index creator top videos API
- Request: `GET /v1/douyin/index/creators/videos/list`
- Parameters: `id` (required), `since`, `until`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/index/creators/videos/list.md

## douyin.index.creators.audience.get

Get who follows a Douyin account from the platform's own index tool, by the account's numeric ID: the share of each segment by gender, age, province, city, city tier, phone brand and interest. Not limited to marketplace creators; shares only, no head counts. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin trend-index creator follower profile API
- Request: `GET /v1/douyin/index/creators/audience/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/index/creators/audience/get.md

## douyin.index.creators.metrics

Get a Douyin creator's core figures from the platform's own index tool, by the account's numeric ID: new likes, shares and comments a day and the tool's own count of follows a day, on average over the last week and the last month, each as a ratio against the period before. The follows are not the net gain in followers, and come out larger. An account the tool has nothing on (every figure 0) is answered as not found. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin trend-index creator core metrics API
- Request: `GET /v1/douyin/index/creators/metrics`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/index/creators/metrics.md

## douyin.index.keywords.audience.get

Get who is behind a keyword on Douyin over a date range, from the platform's own keyword tool: the share and TGI of each age group, gender, province, city, city tier and interest. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin trend-index keyword audience API
- Request: `GET /v1/douyin/index/keywords/audience/get`
- Parameters: `keyword` (required), `since`, `until`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/index/keywords/audience/get.md

## douyin.index.keywords.history

Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range, from 巨量算数 (the Douyin index), with the daily averages of the period, of the one before and of a year earlier. An index is the platform's score of volume, not a count of searches; days are calendar days in China time (UTC+8). About 1 item a call, 5 at most; $0.0060 per call. Errors and timeouts are not charged.

- Name: Douyin trend-index keyword trends API
- Request: `GET or POST /v1/douyin/index/keywords/history`
- Parameters: `keyword`, `keywords`, `since`, `until`, `view`, `fields`; give exactly one of keywords, keyword
- Whole contract: https://dataxapi.com/apis/douyin/index/keywords/history.md

## douyin.index.keywords.related

Get the keywords related to a keyword on Douyin in one week, from the platform's own keyword tool: those searched together with it and those that appear with it in content, each with its relevance, its place by relevance, its search index and its composite index. An index is the platform's score of volume, not a count of searches. About 170 items a call, 250 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin trend-index related keywords API
- Request: `GET /v1/douyin/index/keywords/related`
- Parameters: `keyword` (required), `until`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/index/keywords/related.md

## douyin.index.trends.list

Get the live topic board or the fastest-rising topic board of Douyin's index tool, about 30 entries each: place, name, topic index, number of related videos, their plays and a category. The topic index is the platform's score of heat, not a count of searches. About 30 items a call, 50 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin trend-index live hot topics API
- Request: `GET /v1/douyin/index/trends/list`
- Parameters: `board`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/index/trends/list.md

## douyin.index.videos.search

Get the roughly 20 high-index videos Douyin's index tool puts forward for a keyword: caption, link, author's display name, likes, video index and category. One page only; the author's ID and the publication time are not given, the video endpoint has them. Up to 20 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin trend-index keyword hot videos API
- Request: `GET /v1/douyin/index/videos/search`
- Parameters: `query` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/index/videos/search.md

## douyin.trends.list

Get a Douyin hot list: hot searches, rising topics, topic ranking, top search terms or the music chart, with rank and heat. About 50 items a call, 51 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin hot search board API
- Request: `GET /v1/douyin/trends/list`
- Parameters: `board`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/trends/list.md

## douyin.users.get

Get a Douyin user's profile by account ID or profile link: name, handle, bio, follower, following and post counts, total likes, verification; in the full view also what the badge says, whether it is an organisation's or shop's (blue V), whether the profile has a product showcase, whether the account may sell live, and whether it is live now, with the room's ID. One object a call; $0.0020 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Douyin user profile API
- Request: `GET /v1/douyin/users/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/douyin/users/get.md

## douyin.users.history

Get how a Douyin account's numbers moved over the last 7 or 30 days, by its numeric ID, from the platform's own index tool: net new followers, new likes, comments, shares and posts, each as a ratio against the period before, and the totals now; up to five accounts in one request. It is one period's sum, not a day-by-day series. One object a call; up to 5 in one request with ids; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin creator engagement and follower trends API
- Request: `GET or POST /v1/douyin/users/history`
- Parameters: `id`, `ids`, `window`, `view`, `fields`; give exactly one of id, ids
- Whole contract: https://dataxapi.com/apis/douyin/users/history.md

## douyin.users.search

Search Douyin accounts by terms, a page at a time: account ID, display name, avatar, follower count, post count, total likes. Up to 30 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin user search API
- Request: `GET /v1/douyin/users/search`
- Parameters: `query` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/users/search.md

## douyin.users.videos.list

Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted. About 20 items a call, 23 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin user videos API
- Request: `GET /v1/douyin/users/videos/list`
- Parameters: `id`, `url`, `cursor`, `limit`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/douyin/users/videos/list.md

## douyin.videos.comments.list

Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted. Up to 20 items a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin video comments API
- Request: `GET /v1/douyin/videos/comments/list`
- Parameters: `id`, `url`, `cursor`, `limit`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/douyin/videos/comments/list.md

## douyin.videos.get

Get one Douyin video or image post by ID or link: caption, author, engagement counts, time posted. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin video detail API
- Request: `GET /v1/douyin/videos/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/douyin/videos/get.md

## douyin.videos.transcript.get

Give a Douyin video's link, share text or ID and get what is said in it: the whole text, each sentence with its start and end time, and ready SRT subtitles, with the title, author and length; speakers can be told apart. Charged a call, plus by the minute of video when its speech is recognised; nothing when nobody speaks. A video of up to 5 minutes comes back as text; one over 5 minutes and up to 2 hours is answered at once with a job: call again with it a little later for the text, charged by its actual minutes and only when the text is delivered. One object a call; $0.0020 a call, plus $0.0038 a minute when the speech is recognised (a part minute counts as one); none when the platform's own captions are used; at most $0.0210 a call for a video of up to 5 minutes, a longer one, up to 2 hours, by its actual minutes. Errors, timeouts and objects that do not exist are not charged.

- Name: Douyin video transcript (video to text) API
- Request: `GET /v1/douyin/videos/transcript/get`
- Parameters: `id`, `url`, `speakers`, `job`, `view`, `fields`; give exactly one of id, url, job
- Whole contract: https://dataxapi.com/apis/douyin/videos/transcript/get.md

## douyin.videos.metrics

Get a Douyin video's counts as of now, by its ID: plays and likes. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin video play count API
- Request: `GET /v1/douyin/videos/metrics`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/douyin/videos/metrics.md

## douyin.videos.related

Get the batch of videos Douyin recommends beside a video, by its ID: caption, author, engagement counts. The recommendations may differ from call to call. About 10 items a call, 20 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin related videos API
- Request: `GET /v1/douyin/videos/related`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/videos/related.md

## douyin.videos.search

Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption, author with follower count, engagement counts. About 8 items a call, 20 at most; $0.0200 per call. Errors and timeouts are not charged.

- Name: Douyin video search API
- Request: `GET /v1/douyin/videos/search`
- Parameters: `query` (required), `sort`, `published_within`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/videos/search.md

## douyin.videos.trending

Get a Douyin video board for the last day: breakouts from small accounts, highest like rate, highest completion rate or highest follow rate, with plays, likes and the author's follower count. About 9 items a call, 10 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin trending videos API
- Request: `GET /v1/douyin/videos/trending`
- Parameters: `board`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/videos/trending.md

## douyin.xingtu.creators.rates.get

Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled. One object a call; $0.0400 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Douyin Xingtu creator rate card API
- Request: `GET /v1/douyin/xingtu/creators/rates/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/xingtu/creators/rates/get.md

## douyin.xingtu.creators.search

Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender, or ordered by expected CPM, lowest first:Xingtu creator ID, name, location, content categories, followers; in the full view also what an integrated and a custom video cost, expected CPMs (in yuan), expected views, the last 30 days' interaction and completion ratios and median views, the e-commerce level, gender and content labels. The creator ID the other Xingtu endpoints take comes from here. Up to 20 items a call; $0.0040 per call. Errors and timeouts are not charged.

- Name: Douyin Xingtu creator search API
- Request: `GET /v1/douyin/xingtu/creators/search`
- Parameters: `query` (required), `followers_min`, `followers_max`, `cpm_min`, `cpm_max`, `gender`, `sort`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/xingtu/creators/search.md

## douyin.xingtu.creators.get

Get a Douyin creator's profile on Xingtu by Xingtu creator ID: name, location, content categories, followers, gender; one ID also gives the Douyin account ID, handle, agency and content labels, several IDs (up to 50) give what an integrated and a custom video cost, their expected CPMs (in yuan) and the views expected of a video instead. One object a call; up to 50 in one request with ids; $0.0040 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Douyin Xingtu creator profile API
- Request: `GET or POST /v1/douyin/xingtu/creators/get`
- Parameters: `id`, `ids`, `view`, `fields`; give exactly one of id, ids
- Whole contract: https://dataxapi.com/apis/douyin/xingtu/creators/get.md

## douyin.xingtu.creators.audience.get

Get who follows a Douyin creator, by Xingtu creator ID: followers and share in each segment by gender, age, province, city, city tier, interest, device, consumer group, purchase category and purchase amount. One object a call; $0.0040 per call. Errors and timeouts are not charged.

- Name: Douyin Xingtu creator audience API
- Request: `GET /v1/douyin/xingtu/creators/audience/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/xingtu/creators/audience/get.md

## douyin.xingtu.creators.metrics

Get how a Douyin creator's videos did over the last 30 or 90 days, by Xingtu creator ID: videos, median views, average likes, comments and shares, engagement and completion ratios, expected cost per thousand views and per interaction (in yuan). The figures are of all the videos: the platform gives none for the sponsored ones alone. One object a call; $0.0040 per call. Errors and timeouts are not charged.

- Name: Douyin Xingtu creator metrics API
- Request: `GET /v1/douyin/xingtu/creators/metrics`
- Parameters: `id` (required), `window`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/xingtu/creators/metrics.md

## douyin.xingtu.creators.videos.list

Get a page of a Douyin creator's videos by Xingtu creator ID, newest first, with the figures Xingtu gives for each: views, likes, completion and engagement ratios, length. Sponsored and everyday videos come together: the platform neither marks which are sponsored nor gives the sponsored ones alone. Up to 20 items a call; $0.0040 per call. Errors and timeouts are not charged.

- Name: Douyin Xingtu creator video performance API
- Request: `GET /v1/douyin/xingtu/creators/videos/list`
- Parameters: `id` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/xingtu/creators/videos/list.md

## douyin.xingtu.creators.keywords.get

Get the words Xingtu takes from a few of a Douyin creator's recent videos, by Xingtu creator ID: about twenty, each with how many times it was counted (usually single digits). They often come from one or two videos, which may be a sponsored one: a news outlet's account was found to return nothing but skincare words. They do not stand for the creator's content as a whole; for that, use the Xingtu content mix endpoint. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin Xingtu creator content keywords API
- Request: `GET /v1/douyin/xingtu/creators/keywords/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/xingtu/creators/keywords/get.md

## douyin.xingtu.creators.scores.get

Get the six scores Xingtu gives a Douyin creator, by Xingtu creator ID: the overall Xingtu score and those for reach, seeding, conversion, cooperation and value for money, each with the score, the average of comparable creators, the rank and how far from the top that rank is. One object a call; $0.0080 per call. Errors and timeouts are not charged.

- Name: Douyin Xingtu creator index scores API
- Request: `GET /v1/douyin/xingtu/creators/scores/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/xingtu/creators/scores/get.md

## douyin.xingtu.creators.content_mix.get

Get what a Douyin creator's recent videos are about, by Xingtu creator ID: the number of videos in each of the marketplace's content categories and their share. It shows whether the creator keeps to one subject. One object a call; $0.0040 per call. Errors and timeouts are not charged.

- Name: Douyin Xingtu creator content mix API
- Request: `GET /v1/douyin/xingtu/creators/content_mix/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/xingtu/creators/content_mix/get.md

## douyin.xingtu.creators.conversion.get

Get how well a Douyin creator's product videos sell, by Xingtu creator ID: videos counted, their median views, products recommended, the bands that sales, sales per thousand views, product price, cost per click, product-link clicks and click rate fall in, and the categories of goods. A band is the platform's text, not an exact figure; for most creators tried, a seller of e-commerce level L4 among them, every band was empty (null), and a creator with no selling figures is answered as not found. One object a call; $0.0040 per call. Errors and timeouts are not charged.

- Name: Douyin Xingtu creator conversion API
- Request: `GET /v1/douyin/xingtu/creators/conversion/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/xingtu/creators/conversion/get.md

## douyin.xingtu.campaigns.list

Get the campaigns on Xingtu's marketing calendar over a span of time: platform events, e-commerce and seasonal moments, creative and industry campaigns, each with its name, description, kind, stage, sign-up period and running period. All at once, no paging. About 40 items a call, 200 at most; $0.0040 per call. Errors and timeouts are not charged.

- Name: Douyin Xingtu marketing calendar API
- Request: `GET /v1/douyin/xingtu/campaigns/list`
- Parameters: `since` (required), `until` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/xingtu/campaigns/list.md

## douyin.xingtu.videos.get

Get Xingtu's report on one Douyin video by ID or link: plays and engagement counts, plus the completion rate, interaction rate, length, the author's followers and the author's Xingtu creator ID (to look up the creator's rates and metrics next). Only for videos Xingtu covers (mostly its creators'). One object a call; $0.0040 per call. Errors and timeouts are not charged.

- Name: Douyin Xingtu video report: plays and completion rate API
- Request: `GET /v1/douyin/xingtu/videos/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/douyin/xingtu/videos/get.md

## douyin.keywords.related

Get the suggestions Douyin's search box lists as a keyword is typed into it (autocomplete), in the order it lists them, about 10 at a time. The words and their places only, with no index. About 10 items a call, 20 at most; $0.0200 per call. Errors and timeouts are not charged.

- Name: Douyin search suggestions API
- Request: `GET /v1/douyin/keywords/related`
- Parameters: `keyword` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/keywords/related.md

## douyin.lives.search

Find Douyin streamers by Douyin ID or nickname and whether they are live right now: account ID, Douyin ID, nickname, avatar, followers, whether live, and while live the room's ID and title. A topic word (games, say) usually finds nothing. Up to 10 items a call; $0.0200 per call. Errors and timeouts are not charged.

- Name: Douyin live search API
- Request: `GET /v1/douyin/lives/search`
- Parameters: `query` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/lives/search.md

## douyin.hashtags.search

Search Douyin hashtags (challenges) by terms, a page at a time: the hashtag's ID, name, description, views and people taking part. With the ID, list the videos under it. About 19 items a call, 20 at most; $0.0200 per call. Errors and timeouts are not charged.

- Name: Douyin hashtag search API
- Request: `GET /v1/douyin/hashtags/search`
- Parameters: `query` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/hashtags/search.md

## douyin.music.search

Search Douyin music by song, performer or style, about 10 a page: ID, name, author, length, the address of its audio file (mostly an MP3), cover, how many people have posted with it, whether Douyin marks it as commercial music, and whether it is a video's original sound. About 10 items a call, 20 at most; $0.0200 per call. Errors and timeouts are not charged.

- Name: Douyin music search API
- Request: `GET /v1/douyin/music/search`
- Parameters: `query` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/music/search.md

## douyin.shop.products.search

Search the products of Douyin's shop by keyword, in the platform's order, most sold first, or by price either way: product ID, title, the price the card shows in yuan, main picture, shop ID, and whether the card is a plain product, one sold in a video or one sold in a live stream (with the video's or the room's ID). About 10 items a call, 30 at most; $0.0250 per call. Errors and timeouts are not charged.

- Name: Douyin product search API
- Request: `GET /v1/douyin/shop/products/search`
- Parameters: `query` (required), `sort`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/shop/products/search.md

## douyin.shop.products.get

Get a product of Douyin's shop by its ID or link: title, current and original price in yuan, units sold, review count, main and detail pictures, shop, variant options, product properties, buyer protections, shipping and where it ships from. One object a call; $0.0250 per call. Errors, timeouts and objects that do not exist are not charged.

- Name: Douyin product detail API
- Request: `GET /v1/douyin/shop/products/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/douyin/shop/products/get.md

## douyin.shop.products.reviews.list

Page through the buyers' reviews of a product of Douyin's shop by its ID or link, in the platform's order or newest first, all or only the good, middling, bad, with pictures or video, or followed up: text, time, variant bought, pictures, good or bad, helpful votes, views, follow-ups and the shop's reply. Up to 20 items a call; $0.0250 per call. Errors and timeouts are not charged.

- Name: Douyin product reviews API
- Request: `GET /v1/douyin/shop/products/reviews/list`
- Parameters: `id`, `url`, `sort`, `filter`, `cursor`, `limit`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/douyin/shop/products/reviews/list.md

## douyin.videos.media.get

Give a Douyin video or image post by ID, link or share text and get the address of every file it has: the video without watermark in each quality (with the platform's play address beside it), the cover, the background music, and each picture of an image post as a JPEG with its live photo video. The addresses need no headers; where a signature says when one expires, expires_at says so, and another call gives new ones. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin video downloader, no watermark API
- Request: `GET /v1/douyin/videos/media/get`
- Parameters: `id`, `url`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/douyin/videos/media/get.md

## douyin.music.get

Get one piece of Douyin music by its ID: name, author, length, the address of its audio file (mostly an MP3), cover, whether Douyin marks it as commercial music (in its commercial music library), whether it is a video's original sound, and how many people have posted with it. The ID is that of a video's background music, or an id of the music chart. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin music detail API
- Request: `GET /v1/douyin/music/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/music/get.md

## douyin.live.rooms.get

Check a Douyin live room by the number in its address: whether it is live, title, host and viewers. One object a call; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin live room status API
- Request: `GET /v1/douyin/live/rooms/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/live/rooms/get.md

## douyin.tracks.videos.list

List the Douyin videos and image posts that use a sound: caption, author, likes, comments, saves and shares. About 9 items a call, 20 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin videos using a sound API
- Request: `GET /v1/douyin/tracks/videos/list`
- Parameters: `id` (required), `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/tracks/videos/list.md

## douyin.ai_search.get

Ask Douyin's AI Search a question and get the full answer, with a link to each Douyin video it lists as a source. Options include province, thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. One object a call; $0.03036 per call. Errors and timeouts are not charged.

- Name: Douyin AI Search answers API
- Request: `POST /v1/douyin/ai_search/get`
- Parameters: `prompt` (required), `region`, `thinking`, `screenshot`, `screenshot_if_mentioned`, `brands`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/ai_search/get.md

## douyin.trends.history.list

Look back 1 to 168 hours (default 24) for first and last sightings, sample counts and peaks. Up to 300 keywords, so longer periods may be incomplete. Empty results are free. About 150 items a call, 300 at most; $0.0020 per call. Errors and timeouts are not charged.

- Name: Douyin trending keyword history API
- Request: `GET /v1/douyin/trends/history/list`
- Parameters: `board`, `hours`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/trends/history/list.md

## douyin.videos.comment_keywords.list

Rank comment keywords on a hot video by relative weight, from $0.0025 per call with no charge for failures.

- Name: Douyin hot video comment keywords API
- Request: `GET /v1/douyin/videos/comment_keywords/list`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/videos/comment_keywords/list.md

## douyin.videos.like_provinces.list

Get provincial shares of likes on one hot video, from $0.0030 per call with no charge for failures.

- Name: Douyin hot video likes by province API
- Request: `GET /v1/douyin/videos/like_provinces/list`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/videos/like_provinces/list.md

## douyin.videos.batch.get

Get authors and engagement for up to 20 posts, with an outcome per input. Pay per distinct post delivered, subject to a minimum. One object a call; up to 20 in one request with ids; $0.00115 per item returned, at least $0.0015 and at most $0.0230 a call. Errors and timeouts are not charged.

- Name: Douyin posts in bulk API
- Request: `POST /v1/douyin/videos/batch/get`
- Parameters: `ids` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/videos/batch/get.md

## douyin.users.batch.get

Get up to 20 creator profiles and follower counts with an outcome per input. Pay per distinct creator delivered, subject to a minimum. One object a call; up to 20 in one request with ids; $0.00115 per item returned, at least $0.0015 and at most $0.0230 a call. Errors and timeouts are not charged.

- Name: Douyin creator profiles in bulk API
- Request: `POST /v1/douyin/users/batch/get`
- Parameters: `ids` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/users/batch/get.md

## douyin.backup.users.videos.list

The backup of Douyin user videos, to call when the original cannot serve: the same parameters and result, at a higher price. About 20 items a call, 23 at most; $0.0300 per call. Errors and timeouts are not charged.

- Name: Douyin user videos (backup) API
- Request: `GET /v1/douyin/backup/users/videos/list`
- Parameters: `id`, `url`, `cursor`, `limit`, `view`, `fields`; give exactly one of id, url
- Whole contract: https://dataxapi.com/apis/douyin/backup/users/videos/list.md

## douyin.backup.videos.search

The backup of Douyin video search, to call when the original cannot serve: the same parameters and result, at a higher price. About 8 items a call, 20 at most; $0.0300 per call. Errors and timeouts are not charged.

- Name: Douyin video search (backup) API
- Request: `GET /v1/douyin/backup/videos/search`
- Parameters: `query` (required), `sort`, `published_within`, `cursor`, `limit`, `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/backup/videos/search.md

## douyin.xingtu.backup.creators.audience.get

The backup of Douyin Xingtu creator audience, to call when the original cannot serve: the same parameters and result, at a higher price. One object a call; $0.0400 per call. Errors and timeouts are not charged.

- Name: Douyin Xingtu creator audience (backup) API
- Request: `GET /v1/douyin/xingtu/backup/creators/audience/get`
- Parameters: `id` (required), `view`, `fields`
- Whole contract: https://dataxapi.com/apis/douyin/xingtu/backup/creators/audience/get.md

## How this differs from Douyin's official open platform

Douyin Open Platform is for organisations: companies, sole proprietors, government bodies, public institutions and social organisations can join, a company with its business licence. An individual can build only mini programs and mini games, not a mobile or website app. A website needs an ICP filing under the same organisation, each ability is applied for in the console and reviewed in 5 to 7 working days, and it comes with a default quota.

What it reads is the data of a Douyin user who authorises your app: scopes such as user_info, fans.data.bind and posting.behavior cover that user's own profile, fans and posts, and the fan list returns up to 5,000 fans. Its keyword search of videos (aweme.dy.video_search) is marked an experimental ability that is not open at present, with a daily average quota of 1,000 calls.

It is built for an app that signs people in with Douyin, works with their own account and helps them post. DataXAPI reads public Douyin data instead: videos by keyword, any account's profile and videos, and the comments under a video, by ID or link. There is no app to register or review, and no Douyin account of yours is used.

Read on 2026-10-29 in the platform's own documents:

- [Douyin Open Platform: joining as a developer](https://developer.open-douyin.com/docs/resource/zh-CN/developer/join/join-into-developer-platform)
- [Douyin Open Platform: publishing an app](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/app-mgmt/pub-app)
- [Douyin Open Platform: applying for abilities](https://developer.open-douyin.com/docs/resource/zh-CN/dop/ability/common-solution)
- [Douyin Open Platform: fan list](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/account-management/user-data/get-fans-list)
- [Douyin Open Platform: keyword search ability](https://developer.open-douyin.com/docs/resource/zh-CN/dop/ability/search-management/item-search)
- [Douyin Open Platform: video search](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search)

## Open-source tools on GitHub

- [Example code](https://github.com/data-x-api/douyin-api)
- [Export Douyin comments](https://github.com/data-x-api/douyin-comments-export)
- [Export a Douyin creator's videos and transcripts](https://github.com/data-x-api/douyin-user-videos-export)
- [Douyin keyword trends](https://github.com/data-x-api/douyin-index-api)
- [Export posts and comments by keyword](https://github.com/data-x-api/social-media-export)
- [Daily report on competitors' posts](https://github.com/data-x-api/social-media-monitor)
- [Bulk video transcripts](https://github.com/data-x-api/bulk-video-transcripts)
- [Find viral videos from small creators](https://github.com/data-x-api/viral-video-finder)
- [RedNote and Douyin influencer rates](https://github.com/data-x-api/xiaohongshu-douyin-influencer-rates)
- [Archive of China's hot search lists](https://github.com/data-x-api/hot-search-archive)
