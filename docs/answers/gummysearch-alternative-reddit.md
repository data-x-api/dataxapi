# GummySearch for Reddit has closed: what to use for Reddit research now

GummySearch for Reddit closed on 2025-11-30, and its last lifetime-deal access ended on 2026-11-30 (its site, checked 2026-12-02). To go on, you can read Reddit's public posts and comments with DataXAPI and have your own AI do the analysis, from $0.002 a call. DataXAPI reads Reddit with 10+ endpoints, from $0.0008 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Reddit posts matching a search, by relevance, newest or top score, optionally within a period | [`reddit.posts.search`](../apis/reddit/posts/search.md) | $0.002 a call |
| Get a page of the posts of a Reddit community by its name, hot, newest or top score first | [`reddit.subreddits.posts.list`](../apis/reddit/subreddits/posts/list.md) | $0.002 a call |
| Get a page of comments on a Reddit post by ID or link: text, commenter, score, reply count, time posted, with the first levels of replies | [`reddit.posts.comments.list`](../apis/reddit/posts/comments/list.md) | $0.002 a call |
| Get a Reddit community by its name: description, members, users active and contributions made in the last week, when it was created | [`reddit.subreddits.get`](../apis/reddit/subreddits/get.md) | $0.002 a call |
| Get the searches trending on Reddit today, ranked in the order the platform lists them | [`reddit.trends.list`](../apis/reddit/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Why it closed

Its founder says GummySearch relied on Reddit's Data API, tried to get a commercial licence and could not reach an agreement, so it closed rather than run without one. That is GummySearch's account of its own case.

DataXAPI reads what is publicly visible.

## What each job takes

You get the posts and comments, and your own AI sorts them.

| Job | Endpoint | A page |
| --- | --- | --- |
| Search posts on a topic, by time and score | `reddit.posts.search` | About 7, up to 25 |
| Read a community's posts | `reddit.subreddits.posts.list` | About 25 |
| Read a post's comments | `reddit.posts.comments.list` | About 8, up to 200 |
| Size up a community: members; weekly active users with `view=full` | `reddit.subreddits.get` | One |
| See what is trending today | `reddit.trends.list` | About 6 |

## What a round comes to

All at $0.002 a call: 10 communities × 2 pages, 20 searches and the comments of 50 posts are 90 calls, $0.18. Ask your AI: “Read what r/skincare and these searches say about sunscreen, and list the complaints, with how many times each comes up and a quote.” A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Reddit post search, $0.002 a call
npx dataxapi call reddit.posts.search 'query=saturn rings'

# Reddit community posts, $0.002 a call
npx dataxapi call reddit.subreddits.posts.list 'id=nasa'

# Reddit post comments, $0.002 a call
npx dataxapi call reddit.posts.comments.list 'id=t3_1nnrvkr'

# Reddit post search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call reddit.posts.search 'query=saturn rings' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `reddit.posts.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Comments | Posted (UTC) |
| --- | --- | --- | --- |
| The James Webb telescope recentl… | T… | 213 | 2024-11-22 01:25 |
| The James Webb Telescope discove… | P… | 1,291 | 2022-07-08 18:30 |
| Do we live inside a massive blac… | T… | 71 | 2026-10-08 11:10 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-12-02.

- GummySearch: The Final Chapter
- GummySearch: closed for business

## Read next

- [How to get a subreddit's top posts of all time or this year via API](reddit-top-posts-all-time.md)
- [Social media data APIs for X, TikTok, Instagram, YouTube and Reddit: price per 1,000 posts across services](social-media-data-api-price-per-1000-posts.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/gummysearch-alternative-reddit/
