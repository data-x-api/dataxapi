# Social media data APIs for X, TikTok, Instagram, YouTube and Reddit: price per 1,000 posts across services

1,000 posts or videos from each of the five platforms come to $0.05 (a YouTube search) up to $0.168 (an Instagram account's posts) with DataXAPI, on one key, paid by the call with no subscription. Four examples on Apify’s free plan cost $1.15 to $4.00 per 1,000, Bright Data $1.50. The platforms' own APIs: X charges $5 per 1,000; YouTube is free within a daily quota; TikTok's, Instagram's and Reddit's take a review or are closed to commercial use (each read on its own pages on 2026-12-27). The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find X posts by search terms, most popular or newest first | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 a call |
| Search TikTok videos by keyword, 30 a page | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 a call |
| Get a page of what an Instagram user posted, by handle, 12 a page, or its reels only: caption, like, comment and play counts, time posted | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | $0.002 a call |
| Find YouTube videos by search terms, by relevance or by views, within a time window: title, channel, views, length | [`youtube.videos.search`](../apis/youtube/videos/search.md) | $0.001 a call |
| Get a page of the posts of a Reddit community by its name, hot, newest or top score first | [`reddit.subreddits.posts.list`](../apis/reddit/subreddits/posts/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What 1,000 posts or videos cost, platform by platform

Each figure is from the service's own pricing page or documents, read on 2026-12-27 and linked at the end. Apify figures use the listed programs’ base rates on Free and Business ($999 a month), excluding paid filters and downloads; EnsembleData is a monthly plan, given at its lowest ($100 a month) and highest ($1,400) tiers, assuming 30 days of full daily usage. It is not a ranking.

| Platform | Its own API | DataXAPI | Apify (free / Business) | Bright Data | EnsembleData |
| --- | --- | --- | --- | --- | --- |
| X | $5.00 ($0.005 a post, pay-per-use) | About $0.10 (search, 20 a call) | From $0.40, free demo limited to 5 runs a month, 10 posts each | $1.50 | Cannot be worked out: tweets a call not given |
| TikTok | Research API: non-commercial researchers only | About $0.068 (search, 30 a call) | $3.70 / $1.70 | $1.50 | $0.11 / $0.05 (keyword search) |
| Instagram | Professional accounts only, 30 hashtags a rolling week, after App Review; no price given | An account's posts about $0.168 (12 a call); a hashtag's about $0.134 (about 15 a call) | $2.70 / $1.50 | $1.50 | $2.22 / $0.93 (an account's posts) |
| YouTube | Free within a quota: 100 searches a day, 10,000 units a day for the rest | About $0.05 (search, about 20 a call) | $4.00 / $2.40 | $1.50 | $0.11 / $0.05 (search) |
| Reddit | Commercial use takes a separate agreement with Reddit; no public price | About $0.08 (a community's posts, 25 a call) | $1.15 / $0.60 plus $0.003 per run | $1.50 | $0.15 / $0.06 (a community's posts, counted as its pricing page says) |

## What was the cost per 1,000 after deduplication in a three-query sample?

On Dec 26, 2026, DataXAPI searched five platforms for `espresso machine`, `running shoes` and `portable projector`, up to two pages per term. **27 pages cost $0.048 for 607 results, or 596 after deduplication within each platform and query.** [Download all 15 groups (CSV)](https://dataxapi.com/samples/social-search-2026-12-26.csv)

Divide each platform’s bill by the sum of distinct IDs per term, then multiply by 1,000. For `portable projector` on TikTok, two pages cost $0.004 and returned 60 rows with 54 distinct IDs. The cost per 1,000 rose 11.1% from $0.0667 per 1,000 rows to $0.0741 per 1,000 distinct IDs.

Instagram Reels returned just 10 results per term and no next page. These small-sample rates do not guarantee 1,000 results. They cover keyword searches only, excluding account feeds, details, comments, downloads and analysis. Results and [prices](https://dataxapi.com/prices.json) can change.

We used default ordering with no time or region filters, retried rate-limited requests and counted each completed page once. We kept overlaps across terms and platforms and did no manual relevance screening.

| Search | Per page | Pages | Rows → distinct | Charged | Per 1,000 |
| --- | --- | --- | --- | --- | --- |
| X posts | $0.002 | 6 | 119 → 119 | $0.012 | $0.1008 |
| YouTube videos | $0.001 | 6 | 118 → 118 | $0.006 | $0.0508 |
| Instagram Reels | $0.002 | 3 | 30 → 30 | $0.006 | $0.20 |
| Reddit posts | $0.002 | 6 | 161 → 161 | $0.012 | $0.0745 |
| TikTok videos | $0.002 | 6 | 179 → 168 | $0.012 | $0.0714 |

Check the TikTok price per page with Node.js: 

```bash
npx --yes dataxapi show tiktok.videos.search
```

The command above only checks pricing. With `DATAXAPI_API_KEY` set, fetch up to two pages for at most $0.004 with `npx --yes dataxapi call tiktok.videos.search 'query=portable projector' --pages 2 --max-price 0.002 --max-spend 0.004 --json`.

## And per 1,000 comments?

Per-item rates can differ for comments and posts. Per-call costs depend on how many comments come back. EnsembleData lists different unit counts in its docs and pricing table for Instagram and YouTube comments, so we omit both estimates.

| Platform | DataXAPI | Apify (free / Business) | Bright Data | EnsembleData |
| --- | --- | --- | --- | --- |
| TikTok | $0.04 (50 a call) | $1.25 / $0.50 | $1.50 | $0.07 / $0.03 |
| Instagram | About $0.134 (about 15 a call) | $2.60 / $1.90 | $1.50 | Left out |
| YouTube | $0.10 (about 20 a call) | $2.00 / $0.90 | $1.50 | Left out |

## Which comes out cheaper for you?

**Small or uneven volumes**: paying by the call, with no monthly fee, comes out cheaper. A monthly plan's per-1,000 figure holds when its allowance is used in full; EnsembleData's units come by the day and lapse at midnight UTC, so unused days make each item dearer, and the month is paid either way.

**Apify's plan tiers**: the free plan includes $5 of use a month. Budget for the $999 monthly commitment when using Business rates.

**Several platforms**: marketing abroad usually watches a few at once. One key for all of them means no account and no balance per platform; DataXAPI's key also reads Douyin, Xiaohongshu and WeChat Official Accounts.

**The platforms' own APIs**: YouTube's free quota serves small jobs, 1,000 comments taking about 10 units; X's is open to commercial use at $5 per 1,000; TikTok's, Instagram's and Reddit's take a review or are closed to commercial use.

DataXAPI is a US-dollar balance, paid by Alipay in yuan or by card, from $10, and it never expires; a failed call is not charged, and every answer says what it cost.

X, service by service: [Twitter (X) API alternatives: price per 1,000 tweets compared](x-twitter-api-alternatives-price-per-1000-tweets.md); TikTok: [TikTok data API alternatives: price per 1,000 videos and comments](tiktok-data-api-alternatives-price-per-1000-videos.md); Instagram: [Instagram API pricing: what 1,000 posts, comments and profiles cost, service by service](instagram-api-pricing-per-1000-posts-comments-profiles.md).

## DataXAPI's common endpoints per call and per 1,000

All public data, with no platform account of yours. The 1,000 column is worked out from what a call gives, as each endpoint's recorded answers show.

| You want | Endpoint | A call | Per 1,000 |
| --- | --- | --- | --- |
| X: posts by keyword, about 20 a call | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 | 50 calls, $0.10 |
| TikTok: videos by keyword, 30 a call | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 | 34 calls, $0.068 |
| TikTok: a video's comments, 50 a call | [`tiktok.videos.comments.list`](../apis/tiktok/videos/comments/list.md) | $0.002 | 20 calls, $0.04 |
| Instagram: an account's posts, 12 a call | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | $0.002 | 84 calls, $0.168 |
| Instagram: a post's comments, about 15 a call | [`instagram.posts.comments.list`](../apis/instagram/posts/comments/list.md) | $0.002 | 67 calls, $0.134 |
| YouTube: videos by keyword, about 20 a call | [`youtube.videos.search`](../apis/youtube/videos/search.md) | $0.001 | 50 calls, $0.05 |
| YouTube: a video's comments, about 20 a call | [`youtube.videos.comments.list`](../apis/youtube/videos/comments/list.md) | $0.002 | 50 calls, $0.10 |
| Reddit: a community's posts, 25 a call | [`reddit.subreddits.posts.list`](../apis/reddit/subreddits/posts/list.md) | $0.002 | 40 calls, $0.08 |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# X post search, $0.002 a call
npx dataxapi call x.posts.search 'query=weather forecast'

# TikTok video search, $0.002 a call
npx dataxapi call tiktok.videos.search 'query=space station'

# Instagram user posts, $0.002 a call
npx dataxapi call instagram.users.posts.list 'username=nasa'

# X post search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call x.posts.search 'query=weather forecast' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `x.posts.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| Our Earth Atmosphere 🌐🌏 50 websi… | T… | 238 | 37 | 8,357 | 2026-10-12 00:44 |
| There is a… | 🆅… | 74 | 7 | 1,041 | 2026-10-05 14:02 |
| Today’s weather forecast … Extre… | 🏛… | 24,819 | 819 | 1,645,722 | 2026-03-18 19:03 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> search TikTok, the Instagram hashtag and YouTube for `camping gear`, 100 from each, in one table of platform, account, title or text, plays or likes, time and link, then count by platform how many passed 10,000 plays

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-27.

- [X: X API pay-per-usage pricing and credits](https://docs.x.com/x-api/getting-started/pricing)
- [TikTok: Research API FAQ](https://developers.tiktok.com/doc/research-api-faq)
- [Meta developer documents: Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery)
- [Meta developer documents: Hashtag Search](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search)
- YouTube Data API: quota costs
- YouTube Data API: quota and compliance audits
- Reddit: Data API Terms
- Apify: Tweet Scraper V2
- Apify: TikTok Scraper
- Apify: TikTok Comments Scraper
- Apify: Instagram Scraper
- Apify: Instagram Comments Scraper
- Apify: YouTube Scraper
- Apify: YouTube Comments Scraper
- Apify: Reddit Scraper (automation-lab)
- Apify pricing
- Bright Data: Scraper API pricing
- EnsembleData pricing
- EnsembleData API docs

## Read next

- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](monitor-competitors-tiktok-instagram-youtube-x.md)
- [How do I get X (Twitter) trends for a country?](how-to-get-x-trends-for-a-country.md)
- [How to get a subreddit's top posts of all time or this year via API](reddit-top-posts-all-time.md)
- [Can ChatGPT read TikTok?](can-chatgpt-read-tiktok.md)
- [How do I export TikTok comments to CSV?](export-tiktok-comments-csv.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/social-media-data-api-price-per-1000-posts/
