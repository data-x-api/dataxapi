# Watching X (Twitter) accounts, and the official API costs too much: what now?

20 accounts checked once a day come to $1.20 a month with DataXAPI: x.users.posts.list reads an account's latest posts by its handle, about 20 for $0.002 a call, with no X developer account. X's own API charges by what it returns: $0.005 for each post read, as its pricing page said on 2026-11-04. DataXAPI reads X (Twitter) with 20+ endpoints, from $0.0003 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the posts on an X user's profile by handle, newest first | [`x.users.posts.list`](../apis/x/users/posts/list.md) | $0.002 a call |
| Find X posts by search terms, most popular or newest first | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 a call |
| Get a page of the posts that mention an X user, newest first | [`x.users.mentions.list`](../apis/x/users/mentions/list.md) | $0.0003 an item |
| Get a page of the replies under an X post by its ID, in the platform's order of relevance | [`x.posts.replies.list`](../apis/x/posts/replies/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How X's own API charges

Its pricing page describes pay-per-use with no subscription: you buy credits first, and each read is charged by the resource returned. Posts: Read is $0.005 each, so 1,000 posts are $5; User: Read is $0.01. The same resource read again within a UTC day is charged once, which it calls a soft guarantee. Reads are capped at 3 million posts a billing month, above which it points to Enterprise.

Your own account's data is priced apart, at $0.001 per resource. Its page says prices can change, and the Developer Console has the current ones.

What 1,000 tweets come to at other services, side by side: [Twitter (X) API alternatives in 2026: price per 1,000 tweets compared](x-twitter-api-alternatives-price-per-1000-tweets.md).

## What each kind of watching takes

All of it is public data, read with one key. No X account of yours is used.

| To watch | Endpoint | Each |
| --- | --- | --- |
| What an account posts; `tab` picks posts, replies or media | `x.users.posts.list` | $0.002 a call, about 20 posts |
| Who mentions an account, newest first | `x.users.mentions.list` | $0.0003 a post, about 20 a page |
| A keyword, or X's own operators such as `from:handle`; `sort=latest` for newest | `x.posts.search` | $0.002 a call, about 20 posts |
| The replies under a post | `x.posts.replies.list` | $0.002 a call, about 35 replies |

## What a month comes to

On a schedule, call for each account and compare each item's `id` with what you stored: new ones are the updates, to send wherever you read them. The three lines together come to $2.70. An AI client that runs scheduled tasks can do this with DataXAPI connected, and its model costs extra.

| Job | Calls | A month |
| --- | --- | --- |
| 20 accounts' posts, once a day | 600 × $0.002 | $1.20 |
| 5 accounts' mentions, one page of 20 a day | 3,000 posts × $0.0003 | $0.90 |
| 10 keywords, once a day | 300 × $0.002 | $0.60 |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# X user posts, $0.002 a call
npx dataxapi call x.users.posts.list 'username=NASA'

# X post search, $0.002 a call
npx dataxapi call x.posts.search 'query=weather forecast'

# X user mentions, $0.0003 an item
npx dataxapi call x.users.mentions.list 'username=NASA'

# X user posts: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call x.users.posts.list 'username=NASA' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `x.users.posts.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| RT… | B… | 0 | 0 | 4 | 2025-11-19 11:31 |
| RT… | B… | 0 | 0 | 11 | 2024-05-01 16:05 |
| RT… | B… | 0 | 0 | 10 | 2024-04-22 18:38 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [X: X API pay-per-usage pricing and credits](https://docs.x.com/x-api/getting-started/pricing)

## Read next

- [Twitter (X) API alternatives in 2026: price per 1,000 tweets compared](x-twitter-api-alternatives-price-per-1000-tweets.md)
- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](monitor-competitors-tiktok-instagram-youtube-x.md)
- [How to get only an X account's own posts, without retweets](x-own-posts-without-retweets.md)
- [How do I get X (Twitter) trends for a country?](how-to-get-x-trends-for-a-country.md)
- [Social media data APIs for X, TikTok, Instagram, YouTube and Reddit: price per 1,000 posts across services](social-media-data-api-price-per-1000-posts.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/watch-x-accounts-official-api-too-expensive/
