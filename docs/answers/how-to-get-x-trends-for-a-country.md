# How do I get X (Twitter) trends for a country?

Call DataXAPI's X (Twitter) trends with the country's two-letter code as region, and you get its top 30 trends with their rank. Ten countries are covered: US, GB, CA, AU, IN, JP, DE, FR, BR and MX; without region the list is worldwide. DataXAPI reads X (Twitter) with 20+ endpoints, from $0.0003 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the top 30 of what is trending on X now, with rank: worldwide, or in one country | [`x.trends.list`](../apis/x/trends/list.md) | $0.009 a call |
| Find X posts by search terms, most popular or newest first | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What a list has

Each trend has its `name` and `rank`, and nothing else: no count of posts, no heat, no ID. A list is a snapshot refreshed every five minutes, and `meta.fetched_at` says when it was taken.

To see what is behind a trend, search X posts with its name.

## Countries not on the list

Only these ten countries and worldwide are offered. Any other code is refused as an invalid parameter and not run.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# X trends, $0.009 a call
npx dataxapi call x.trends.list 'region=JP'

# X post search, $0.002 a call
npx dataxapi call x.posts.search 'query=weather forecast'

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

## Read next

- [Watching X (Twitter) accounts, and the official API costs too much: what now?](watch-x-accounts-official-api-too-expensive.md)
- [Twitter (X) API alternatives in 2026: price per 1,000 tweets compared](x-twitter-api-alternatives-price-per-1000-tweets.md)
- [Social media data APIs for X, TikTok, Instagram, YouTube and Reddit: price per 1,000 posts across services](social-media-data-api-price-per-1000-posts.md)
- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](monitor-competitors-tiktok-instagram-youtube-x.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Every platform in one table: [Trending topics and keyword index APIs: hot lists of Weibo, Douyin, Zhihu, Bilibili, X and more](../data-types/trends.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/how-to-get-x-trends-for-a-country/
