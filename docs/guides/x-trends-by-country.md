# How to get X (Twitter) trending topics by country

2 endpoints do it: X trends → X post search. The worked example below is 3 calls and costs $0.02 in all; a failed call is not charged.

You get the top 30 trending topics on X (Twitter) with their rank, worldwide or for one of ten countries, and the posts behind any of them.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the top 30 of what is trending on X now, with rank: worldwide, or in one country | [`x.trends.list`](../apis/x/trends/list.md) | $0.009 a call |
| Find X posts by search terms, most popular or newest first | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to get the current X trends for the US (`region` `US`) and worldwide (no `region`), and tell me which topics are on both lists. A trend is only a name and a rank, so match the names, and say when each list was taken (`meta.fetched_at`).

## What the recorded calls returned

- The worldwide list: 30 trends, ranked 1 to 30, on one page with no next page.
- Each trend had a name and a rank and nothing else: no count of posts and no ID.
- Searching posts on a trend gives 20 posts a page, with a next page.

## Step by step

### Step 1: X trends

Leave `region` out for the worldwide list, or give a country's two-letter code: US, GB, CA, AU, IN, JP, DE, FR, BR or MX. Each item has `name` and `rank`; the next step takes a `name`. ([X trends](../apis/x/trends/list.md), $0.009 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.x.trends.list()
print(result["data"]["items"])
```

### Step 2: X post search

Search posts with a trend's `name` as `query` to see what is being said about it. ([X post search](../apis/x/posts/search.md), $0.002 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.x.posts.search(query="weather forecast")
print(result["data"]["items"])
```

## What the example costs

the worldwide list and the US list, then one page of posts on one trend

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [X trends](../apis/x/trends/list.md) | 2 | $0.009 | $0.018 |
| [X post search](../apis/x/posts/search.md) | 1 | $0.002 | $0.002 |
| Total | 3 |  | $0.02 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- A list is a snapshot refreshed every five minutes, and `meta.fetched_at` says when it was taken.
- A trend has a name and a rank only: no count of posts, no heat and no ID.
- Only these ten countries and worldwide are offered; any other code is refused as an invalid parameter and not run.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# X trends, $0.009 a call
npx dataxapi call x.trends.list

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

For example:

> Use DataXAPI to get the current X trends in the US and worldwide, and tell me which topics are on both lists.

## Read next

- [How do I get X (Twitter) trends for a country?](../answers/how-to-get-x-trends-for-a-country.md)
- [Watching X (Twitter) accounts, and the official API costs too much: what now?](../answers/watch-x-accounts-official-api-too-expensive.md)
- [Twitter (X) API alternatives in 2026: price per 1,000 tweets compared](../answers/x-twitter-api-alternatives-price-per-1000-tweets.md)
- [Social media data APIs for X, TikTok, Instagram, YouTube and Reddit: price per 1,000 posts across services](../answers/social-media-data-api-price-per-1000-posts.md)
- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../answers/monitor-competitors-tiktok-instagram-youtube-x.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Every platform in one table: [Trending topics and keyword index APIs: hot lists of Weibo, Douyin, Zhihu, Bilibili, X and more](../data-types/trends.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/x-trends-by-country/
