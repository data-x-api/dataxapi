# How to get replies to an X (Twitter) post

2 endpoints do it: X post detail → X post replies. The worked example below is 4 calls and costs $0.0063 in all; a failed call is not charged.

You get the replies under one X (Twitter) post, page after page in X's order of relevance: text, author, time and counts, next to the post's own counts.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one X post by ID or link: text, author, time posted, and its like, reply, retweet, quote, bookmark and view counts | [`x.posts.get`](../apis/x/posts/get.md) | $0.0003 a call |
| Get a page of the replies under an X post by its ID, in the platform's order of relevance | [`x.posts.replies.list`](../apis/x/posts/replies/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Paste this to your AI assistant

With DataXAPI connected to Claude, ChatGPT or Cursor, paste:

> Use DataXAPI to get the replies to the X post 2108198226532708497, page after page until there are no more, and sort them into agreeing, disagreeing and questions. Leave out the replies by the post's own author, which continue the thread, and sort by `published_at` if you want them in time order.

## What the recorded calls returned

- The post: 10,638 views, 155 likes, 40 reposts and 7 replies.
- Its replies: 6, on one page with no next page, in X's order rather than by time.
- 2 of the 6 were by the post's own account, continuing the thread, and had the most views (1,419 and 1,391); the others had 3 to 19.

## Step by step

### Step 1: X post detail

Get the post by its ID, or by its link as `url` (an x.com or twitter.com link with /status/ in it). `metrics.comments` is its reply count; the next step takes its `id`. ([X post detail](../apis/x/posts/get.md), $0.0003 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.x.posts.get(id="2108198226532708497")
print(result["data"]["item"])
```

### Step 2: X post replies

Get the replies by the post's `id`. A reply on X is a post itself and comes as one. For the next page, send `page.next_cursor` as `cursor`; the last page comes without one. ([X post replies](../apis/x/posts/replies/list.md), $0.002 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.x.posts.replies.list(id="2108198226532708497")
print(result["data"]["items"])
```

## What the example costs

the post itself, then three pages of its replies

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [X post detail](../apis/x/posts/get.md) | 1 | $0.0003 | $0.0003 |
| [X post replies](../apis/x/posts/replies/list.md) | 3 | $0.002 | $0.006 |
| Total | 4 |  | $0.0063 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- About 35 replies a page, 60 at most; a cursor works for an hour.
- Each reply's `post_id` is the conversation's root post. Which reply it answers directly (`parent_id`), its author's follower count and its image addresses are not returned.
- The order is X's relevance, not time: sort by `published_at` yourself to read it by time.
- A post that does not exist is reported as an error that may be retried once and is not charged.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# X post detail, $0.0003 a call
npx dataxapi call x.posts.get 'id=2108198226532708497'

# X post replies, $0.002 a call
npx dataxapi call x.posts.replies.list 'id=2108198226532708497'

# X post replies: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call x.posts.replies.list 'id=2108198226532708497' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `x.posts.get` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Title or text | Human eyes and brains 🤝 Satellit… |
| Author | N… |
| Likes | 155 |
| Comments | 7 |
| Views | 10,638 |
| Posted (UTC) | 2026-10-08 14:10 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Use DataXAPI to get three pages of replies to the X post 2108198226532708497, and sort them into agreeing, disagreeing and questions.

## Read next

- [Watching X (Twitter) accounts, and the official API costs too much: what now?](../answers/watch-x-accounts-official-api-too-expensive.md)
- [Twitter (X) API alternatives in 2026: price per 1,000 tweets compared](../answers/x-twitter-api-alternatives-price-per-1000-tweets.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/x-post-replies/
