# Twitter (X) API alternatives in 2026: price per 1,000 tweets compared

X's own API charges $5 for 1,000 tweets ($0.005 a post read). With DataXAPI a search, or an account's latest posts, is $0.002 a call of about 20, so 1,000 tweets come to about $0.10, with no subscription and no X developer account. The other services' public prices run from $0.10 to $1.50 per 1,000, some after a monthly plan (each read on its pricing page on 2026-12-03). The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find X posts by search terms, most popular or newest first | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 a call |
| Get a page of the posts on an X user's profile by handle, newest first | [`x.users.posts.list`](../apis/x/users/posts/list.md) | $0.002 a call |
| Get a page of the replies under an X post by its ID, in the platform's order of relevance | [`x.posts.replies.list`](../apis/x/posts/replies/list.md) | $0.002 a call |
| Get a page of the posts that mention an X user, newest first | [`x.users.mentions.list`](../apis/x/users/mentions/list.md) | $0.0003 an item |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What 1,000 tweets cost, service by service

Each figure is from the service's own pricing page or documents, read on 2026-12-03 and linked at the end. It is not a ranking: what a call returns and what is counted differ, and the next section says how to compare them.

| Service | How it charges | Per 1,000 tweets | Before the first call |
| --- | --- | --- | --- |
| X API (pay-per-use) | $0.005 a post read; at most 3 million post reads a billing month, Enterprise above that | $5.00 | Credits bought first; $20 of credit when you save your first payment card |
| Apify: Tweet Scraper V2 | By result; each query must return at least 50 tweets | From $0.40 | A paid Apify plan to call it by API |
| Bright Data: X/Twitter Scraper API | By record, paid for the ones that succeed | $1.50; $1.30 beyond the 384,000 records of the $499 a month plan | 5,000 free credits a month, not carried over |
| Data365 | A monthly plan of credits; its guide says a post is 1 credit | €0.60, when the 500,000 credits of the €300 a month plan are all used | €300 a month and up; a 14-day trial |
| SociaVault | Credit packs; 1 credit a request, at most 20 tweets a request | $0.10 to $0.24 by pack ($29 for 6,000 credits up to $399 for 200,000) | 50 free credits |
| SocialData | $0.0002 for each tweet or profile returned | $0.20 | A prepaid balance |
| EnsembleData | A monthly plan of units a day; an account's tweets are 4 units a call | Cannot be worked out: its pages do not say how many tweets a call returns | From $100 a month (1,500 units a day); a free plan of 50 units a day |
| DataXAPI | By the call: a search or an account's latest posts is $0.002, about 20 posts | About $0.10 | $0.10 on sign-up; a balance from $10 that never expires |

## What the price per 1,000 leaves out

**What is counted**: X and SocialData charge by the tweet returned; SociaVault, EnsembleData and these two DataXAPI endpoints by the request, its size set by the endpoint; Bright Data by the record; Data365 by the credit. Bring each to the same thing before comparing: the 1,000 posts you want.

**Monthly plans**: where there is a subscription, the per-1,000 figure is for a plan used in full; used less, each tweet costs more, and the month is paid either way.

**What it takes to start**: some need a platform plan before the API works, some a least number of tweets a query, and X's own API caps the reads in a month.

DataXAPI has no monthly fee, a failed call is not charged, and every answer says what it cost.

## What we really paid per 1,000 tweets

The per-1,000 figure above assumes full pages of 20; real use comes to a little more, since a narrow search that does not fill its page is still one call. From November 27 to December 23, 2026 we ran 1,426 searches of our own with more than 900 different queries and got 24,711 tweets for $2.852: 17 a call, or about $0.12 per 1,000.

The way to spend less is to put the conditions in the query and ask once: `min_faves:100` leaves out posts nobody read, `since:` sets the date, `lang:en` the language, and `from:handle -filter:replies` keeps one account's own posts. More on these and our figures: [X post search API](../apis/x/posts/search.md).

## What DataXAPI's X endpoints cost, per call and per 1,000

All public data, on one key, with no X account of yours. For the endpoints priced by the call, the 1,000 column is worked out from what a call gives; for those priced by the item, it is the price times 1,000.

Every X endpoint's price: [X API pricing](https://dataxapi.com/pricing/x/?ref=gh-answers).

| You want | Endpoint | A call | Per 1,000 |
| --- | --- | --- | --- |
| Posts by keyword or X's own search operators (`from:handle`, `since:`), about 20 a call | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 | 50 calls, $0.10 |
| An account's latest posts, about 20 a call | [`x.users.posts.list`](../apis/x/users/posts/list.md) | $0.002 | 50 calls, $0.10 |
| The replies under a post, about 35 a call | [`x.posts.replies.list`](../apis/x/posts/replies/list.md) | $0.002 | 29 calls, $0.058 |
| Posts that mention an account, priced by the post | [`x.users.mentions.list`](../apis/x/users/mentions/list.md) | $0.0003 | $0.30 |
| Posts that quote a post, priced by the post | [`x.posts.quotes.list`](../apis/x/posts/quotes/list.md) | $0.0003 | $0.30 |
| One post, by its ID or link | [`x.posts.get`](../apis/x/posts/get.md) | $0.0003 | $0.30 |
| An account's followers, priced by the account | [`x.users.followers.list`](../apis/x/users/followers/list.md) | $0.0001 | $0.10 |
| An account's profile: bio, followers, following, post count | [`x.users.get`](../apis/x/users/get.md) | $0.0004 | $0.40 |

## What does one search give?

In one recorded call, `weather forecast` gave 20 posts and a `next_cursor` for the next page. Each post has its ID, link, text, language and time; the author's handle, name, verification and followers; likes, replies, reposts, bookmarks and views; and its pictures, hashtags and mentions.

If the X API you were calling has shut down: [endpoint map, drop-in code and field names](https://dataxapi.com/answers/twitterapi-io-alternative/?ref=gh-answers).

To price a month of watching accounts, mentions and keywords: [Watching X accounts when the official API costs too much](watch-x-accounts-official-api-too-expensive.md).

X, TikTok, Instagram, YouTube and Reddit side by side: [Social media data APIs: price per 1,000 posts across services](social-media-data-api-price-per-1000-posts.md).

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# X post search, $0.002 a call
npx dataxapi call x.posts.search 'query=weather forecast'

# X user posts, $0.002 a call
npx dataxapi call x.users.posts.list 'username=NASA'

# X post replies, $0.002 a call
npx dataxapi call x.posts.replies.list 'id=2108198226532708497'

# X post search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call x.posts.search 'query=weather forecast' --pages 5 --max-spend 0.01 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/x/posts/search" \
  --data-urlencode "query=weather forecast" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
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

> search X for posts mentioning `your brand` in the last week, 1,000 of them, as a table of time, account, text, likes, views and link, sorted by views

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-03.

- [X: X API pay-per-usage pricing and credits](https://docs.x.com/x-api/getting-started/pricing)
- Apify: Tweet Scraper V2
- Bright Data: X/Twitter Scraper API
- Data365 pricing
- Data365: Twitter API limitations and pricing
- SociaVault pricing
- SociaVault docs: User Tweets All
- SocialData docs: Pricing
- EnsembleData pricing

## Read next

- [Watching X (Twitter) accounts, and the official API costs too much: what now?](watch-x-accounts-official-api-too-expensive.md)
- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](monitor-competitors-tiktok-instagram-youtube-x.md)
- [How to get only an X account's own posts, without retweets](x-own-posts-without-retweets.md)
- [How do I get X (Twitter) trends for a country?](how-to-get-x-trends-for-a-country.md)
- [Social media data APIs for X, TikTok, Instagram, YouTube and Reddit: price per 1,000 posts across services](social-media-data-api-price-per-1000-posts.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/x-twitter-api-alternatives-price-per-1000-tweets/
