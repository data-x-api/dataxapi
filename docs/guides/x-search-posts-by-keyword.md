# How to search X (Twitter) posts by keyword

One endpoint does it: X post search. The worked example below is 5 calls and costs $0.01 in all; a failed call is not charged.

You get the X (Twitter) posts that match your terms, most popular or newest first: text, author, time, and like, reply, retweet, bookmark and view counts. X's own search operators work in the terms, such as `from:handle`.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find X posts by search terms, most popular or newest first | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to search X for “weather forecast” with `sort` set to `latest`, get 100 posts (5 pages of 20), and tell me which accounts post about it most. Without `latest` the order is X's most popular, which mixes in older posts.

## What the recorded calls returned

- One page in the default order: 20 posts from 19 accounts, with a next page.
- Not all were recent: 3 were from before October 2026, the oldest from 2023-07-17.
- Views ran from 349 to 3,910,405; 3 posts had no replies and 8 had no quotes (`ext.quotes`).

## Step by step

### Step 1: X post search

Search with your terms as `query`; `sort` is `popular` (the default) or `latest`. For more posts, send `page.next_cursor` from one answer as `cursor` in the next call. ([X post search](../apis/x/posts/search.md), $0.002 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.x.posts.search(query="weather forecast")
print(result["data"]["items"])
```

## What the example costs

five pages of results, up to 100 posts

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [X post search](../apis/x/posts/search.md) | 5 | $0.002 | $0.01 |
| Total | 5 |  | $0.01 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- 20 posts a page; a cursor works for an hour.
- `metrics.comments` is replies, `metrics.favorites` is bookmarks and `metrics.reposts` is retweets; quotes are counted apart, in `ext.quotes`.
- X has no share count, so `metrics.shares` is not returned; nor are a title or whether a post is pinned.
- To read what people say under one of the posts, pass its `id` to the post replies endpoint.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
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

> Use DataXAPI to search X for “weather forecast”, newest first, get 100 posts, and tell me which accounts post about it most.

## Read next

- [How do I get X (Twitter) trends for a country?](../answers/how-to-get-x-trends-for-a-country.md)
- [Watching X (Twitter) accounts, and the official API costs too much: what now?](../answers/watch-x-accounts-official-api-too-expensive.md)
- [Twitter (X) API alternatives in 2026: price per 1,000 tweets compared](../answers/x-twitter-api-alternatives-price-per-1000-tweets.md)
- [Social media data APIs for X, TikTok, Instagram, YouTube and Reddit: price per 1,000 posts across services](../answers/social-media-data-api-price-per-1000-posts.md)
- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../answers/monitor-competitors-tiktok-instagram-youtube-x.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/x-search-posts-by-keyword/
