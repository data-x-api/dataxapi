# How to get a subreddit's top posts of all time or this year via API

1 call, 25 posts a page: reddit.subreddits.posts.list with the subreddit, sort=popular and a window: all, 365d, 30d, 7d or 24h (the default), at $0.002 a page, each post with its score, upvote ratio, comments and link. DataXAPI reads Reddit with 10+ endpoints, from $0.0008 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the posts of a Reddit community by its name, hot, newest or top score first | [`reddit.subreddits.posts.list`](../apis/reddit/subreddits/posts/list.md) | $0.002 a call |
| Get a page of comments on a Reddit post by ID or link: text, commenter, score, reply count, time posted, with the first levels of replies | [`reddit.posts.comments.list`](../apis/reddit/posts/comments/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How do I choose the period?

`window` goes with `sort=popular` only; without it the top is of the last 24 hours. For a community's classics use `all`, for this year's trends `365d`. 25 a page; pass `page.next_cursor` back as `cursor`. A failed call is not charged.

## And the comments?

Pass a post's ID to `reddit.posts.comments.list` for its comments, at $0.002 a page. The all-time top 100 of 10 subreddits is 40 calls.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Reddit community posts, $0.002 a call
npx dataxapi call reddit.subreddits.posts.list 'id=nasa'

# Reddit post comments, $0.002 a call
npx dataxapi call reddit.posts.comments.list 'id=t3_1nnrvkr'

# Reddit community posts: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call reddit.subreddits.posts.list 'id=nasa' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `reddit.subreddits.posts.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Comments | Posted (UTC) |
| --- | --- | --- | --- |
| FB marketplace Nasa Fi… | Z… | 30 | 2026-10-11 22:55 |
| NASA Artemis and CLPS lunar miss… | t… | 1 | 2026-10-12 12:59 |
| Vintage Apollo 11 phot… | O… | 4 | 2026-10-11 22:08 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> get the 100 all-time top posts of r/SaaS and r/Entrepreneur and sum up the pain points people raise again and again

## Read next

- [GummySearch for Reddit has closed: what to use for Reddit research now](gummysearch-alternative-reddit.md)
- [Social media data APIs for X, TikTok, Instagram, YouTube and Reddit: price per 1,000 posts across services](social-media-data-api-price-per-1000-posts.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/reddit-top-posts-all-time/
