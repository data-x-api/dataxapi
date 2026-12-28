# TikTok data API alternatives in 2026: price per 1,000 videos and comments compared

TikTok's own Research API is for non-commercial researchers only: creators, advertisers and commercial users cannot get it. With DataXAPI a keyword search is $0.002 for 30 videos, about $0.068 for 1,000, and a video's comments come 50 a call, $0.04 for 1,000, with no subscription and no TikTok account. The other services' public prices for 1,000 videos run from about $0.05 to $3.70, by plan and by whether a monthly allowance is used in full (each read on its pricing page on 2026-12-03). The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search TikTok videos by keyword, 30 a page | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 a call |
| Get a page of comments on a TikTok video by ID or link, 50 a page: text, commenter, likes, reply count, time posted | [`tiktok.videos.comments.list`](../apis/tiktok/videos/comments/list.md) | $0.002 a call |
| Get a page of the videos a TikTok user posted, by handle, 10 a page: caption, engagement counts, time posted, cover and play address | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 a call |
| Get a page of the TikTok videos under a hashtag, by its name, about 20 a page: caption, author, engagement counts, cover and play address | [`tiktok.hashtags.videos.list`](../apis/tiktok/hashtags/videos/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Can you use TikTok's own API?

TikTok's developer platform has three sets of APIs that read data. Each takes an application, and none states a price.

| API | What it gives | Who gets it |
| --- | --- | --- |
| Research API | Public videos, comments and accounts; 1,000 requests and up to 100,000 records a day, 100 a request for videos and comments | Academic institutions in the U.S., EEA, UK, Canada or Switzerland, not-for-profit or independent research bodies in the EU and others, independent of commercial interests; its FAQ says creators, advertisers and commercial users are not eligible |
| Display API | The profile and videos of a creator who authorizes your app, to display them in your product | A developer app, with each user's authorization; it does not read other accounts' public data |
| Commercial Content API | Ads and advertiser data, at present from EU countries only | By application, once approved |

## What 1,000 videos and 1,000 comments cost, service by service

Each figure is from the service's own pricing page or documents, read on 2026-12-03 and linked at the end. It is not a ranking: what a call returns and what is counted differ, and the next section says how to compare them. “Cannot be worked out” means its pages do not say how many a call returns.

| Service | How it charges | Per 1,000 videos | Per 1,000 comments | Before the first call |
| --- | --- | --- | --- | --- |
| Apify: TikTok Scraper and TikTok Comments Scraper | By result, cheaper on higher Apify plans; $0.001 more each run | $3.70 on the free plan, $3.00 Starter, $2.30 Scale, $1.70 Business | $1.25 on the free plan, $1.00 Starter, $0.75 Scale, $0.50 Business | The free plan includes $5 of use a month, the API included |
| Bright Data: TikTok Scraper API | By record, paid for the ones that succeed; a video or a comment is a record | $1.50; $1.30 on the $499 a month plan (384,000 records) | $1.50; $1.30 on that plan | 5,000 free records a month, no card needed |
| Data365 | A monthly plan of credits; a post is 1 credit, a search 7 | €0.60, when the 500,000 credits of the €300 a month plan are all used | Cannot be worked out: “a post with comments” is 5 credits, for a number of comments it does not give | €300 a month and up; a 14-day trial |
| SociaVault | Credit packs; 1 credit a request, $0.002 to $0.0048 by pack | Cannot be worked out | Cannot be worked out | 50 free credits; credits never expire |
| EnsembleData | A monthly plan of units a day, reset each day; a keyword search is 1 unit for up to 20 posts, comments 1 unit for 30 | $0.11 on the $100 a month plan to $0.05 on the $1,400 plan, each with every day's units used | $0.07 to $0.03, on the same terms | From $100 a month; a free plan of 50 units a day |
| DataXAPI | By the call: a video search is $0.002 for 30; comments $0.002 for 50 | About $0.068 | $0.04 | $0.10 on sign-up; a balance from $10 that never expires |

## What the price per 1,000 leaves out

**What is counted**: Apify and Bright Data charge by the item returned; SociaVault, EnsembleData and DataXAPI by the request, its size set by the endpoint; Data365 by the credit. Bring each to the same thing before comparing: the 1,000 videos or comments you want.

**Monthly plans**: where there is a subscription, the per-1,000 figure is for an allowance used in full; EnsembleData's units come by the day and lapse at midnight UTC, so a day not used in full makes each item dearer, and the month is paid either way.

**Plan tiers**: the “from” price on Apify's store page is a higher plan's; on the free plan each result costs more than twice as much.

DataXAPI has no monthly fee and no tiers, a failed call is not charged, and every answer says what it cost.

## What DataXAPI's TikTok endpoints cost, per call and per 1,000

All public data, on one key, with no TikTok account of yours. The 1,000 column is worked out from what a call gives, as each endpoint's recorded answers show.

Every TikTok endpoint's price: [TikTok API pricing](https://dataxapi.com/pricing/tiktok/?ref=gh-answers).

| You want | Endpoint | A call | Per 1,000 |
| --- | --- | --- | --- |
| Videos by keyword, 30 a call | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 | 34 calls, $0.068 |
| Videos under a hashtag, about 20 a call | [`tiktok.hashtags.videos.list`](../apis/tiktok/hashtags/videos/list.md) | $0.002 | 50 calls, $0.10 |
| An account's videos, 10 a call | [`tiktok.users.videos.list`](../apis/tiktok/users/videos/list.md) | $0.002 | 100 calls, $0.20 |
| A video's comments, 50 a call, each with the commenter's country or region | [`tiktok.videos.comments.list`](../apis/tiktok/videos/comments/list.md) | $0.002 | 20 calls, $0.04 |
| The replies to a comment, about 20 a call | [`tiktok.comments.replies.list`](../apis/tiktok/comments/replies/list.md) | $0.002 | 50 calls, $0.10 |
| An account's followers, about 50 a call | [`tiktok.users.followers.list`](../apis/tiktok/users/followers/list.md) | $0.002 | 20 calls, $0.04 |
| One video's details: plays, likes, comments, shares, saves | [`tiktok.videos.get`](../apis/tiktok/videos/get.md) | $0.002 | 1,000 videos, $2.00 |
| An account's profile: bio, followers, following, video count | [`tiktok.users.get`](../apis/tiktok/users/get.md) | $0.002 | 1,000 accounts, $2.00 |

## What does one search give?

In one recorded call, `james webb telescope` gave 30 videos and a `next_cursor` for the next page. Each has its ID, link, description and time; the author's handle, name and followers; and its plays, likes, comments, shares and saves.

To take the comments under a topic's videos, page by page, in Python: [How to get TikTok comments with Python](../guides/tiktok-comments-python.md).

X, TikTok, Instagram, YouTube and Reddit side by side: [Social media data APIs: price per 1,000 posts across services](social-media-data-api-price-per-1000-posts.md).

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok video search, $0.002 a call
npx dataxapi call tiktok.videos.search 'query=space station'

# TikTok video comments, $0.002 a call
npx dataxapi call tiktok.videos.comments.list 'id=7665840565958872333'

# TikTok user videos, $0.002 a call
npx dataxapi call tiktok.users.videos.list 'username=nasa'

# TikTok video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call tiktok.videos.search 'query=space station' --pages 5 --max-spend 0.01 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/tiktok/videos/search" \
  --data-urlencode "query=space station" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `tiktok.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| What if the stars you're watchin… | C… | 353 | 11 | 19 | 7,561 | 2026-10-11 23:17 |
| Into the Eye of a Dying Star 🌌 J… | C… | 1,511 | 30 | 33 | 36,055 | 2026-09-29 16:12 |
| Zooming Into a Young Star’s Cosm… | C… | 3,202 | 54 | 95 | 70,498 | 2026-09-14 14:23 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> search TikTok for `protein coffee`, 300 videos, as a table of time, account, description, plays, likes, comments and link, then 100 comments under each of the 10 most played

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-03.

- [TikTok: Research API](https://developers.tiktok.com/products/research-api/)
- [TikTok: Research API FAQ](https://developers.tiktok.com/doc/research-api-faq)
- [TikTok: Display API overview](https://developers.tiktok.com/doc/display-api-overview)
- [TikTok: Commercial Content API](https://developers.tiktok.com/products/commercial-content-api/)
- Apify: TikTok Scraper
- Apify: TikTok Comments Scraper
- Apify pricing
- Bright Data: TikTok Scraper API
- Data365 pricing
- SociaVault pricing
- EnsembleData pricing
- EnsembleData API docs

## Read next

- [Can ChatGPT read TikTok?](can-chatgpt-read-tiktok.md)
- [How do I export TikTok comments to CSV?](export-tiktok-comments-csv.md)
- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](monitor-competitors-tiktok-instagram-youtube-x.md)
- [How to look up TikTok creators' followers and video stats in bulk: followers, likes and recent views](tiktok-creators-followers-video-stats-bulk.md)
- [Social media API responses fill the AI's context and burn tokens: what to do](api-response-too-many-tokens.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Guide: [How to get YouTube and TikTok transcripts in bulk: a list of links, or a whole channel](../guides/bulk-youtube-tiktok-transcripts.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/tiktok-data-api-alternatives-price-per-1000-videos/
