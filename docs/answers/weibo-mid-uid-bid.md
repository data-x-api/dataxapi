# What are Weibo mid, uid and bid?

A uid is a user's number, the digits after weibo.com/u/ (for example 2803301701); a mid is one post's number; a bid is the same post written in letters and digits in its desktop link, the part after weibo.com/uid/. DataXAPI reads a post by its number, or any of its links pasted into url as it is, at $0.002 a call. DataXAPI reads Weibo with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Weibo post by ID: the whole text (of a long post too), author, likes, comments, reposts, reads (plays on a video post), pictures | [`weibo.posts.get`](../apis/weibo/posts/get.md) | $0.002 a call |
| Get a page of comments on a Weibo post by post ID: text, commenter, likes, reply count, time posted, IP location | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 a call |
| Get a Weibo user's profile by user ID: name, bio, avatar, verification, follower and following counts, number of posts | [`weibo.users.get`](../apis/weibo/users/get.md) | $0.002 a call |
| Get a page of the posts on a Weibo user's profile (their own and their reposts) by user ID, newest first | [`weibo.users.posts.list`](../apis/weibo/users/posts/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Where each sits in a link

In a phone link, the part after m.weibo.cn/detail/ or /status/ is usually the mid.

| ID | Example | Where |
| --- | --- | --- |
| uid (user) | `2803301701` | `weibo.com/u/2803301701` |
| mid (post, digits) | `5352571897120856` | Phone links; the `id` endpoints return |
| bid (post, letters and digits) | About 9 letters and digits | The last part of a desktop link, `weibo.com/uid/…` |

## What if I don't want to convert?

There is no need. `weibo.posts.get` and `weibo.posts.comments.list` take `url`: a desktop link ending in digits or letters, a phone link, or the whole share text. In the answer, `id` is the mid and `author.id` the uid, ready for the next call.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Weibo post detail, $0.002 a call
npx dataxapi call weibo.posts.get 'id=5352571897120856'

# Weibo post comments, $0.002 a call
npx dataxapi call weibo.posts.comments.list 'id=5352434046339577'

# Weibo user profile, $0.002 a call
npx dataxapi call weibo.users.get 'id=2803301701'

# Weibo post comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call weibo.posts.comments.list 'id=5352434046339577' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `weibo.posts.get` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Title or text | 全新… |
| Author | 小… |
| Likes | 452 |
| Comments | 235 |
| Posted (UTC) | 2026-09-23 12:01 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Weibo MCP server for Claude and Cursor](weibo-mcp.md)
- [Weibo video plays by API](weibo-video-play-count.md)
- [Weibo data API: posts, comments and trending](weibo-data-apis.md)
- [My Weibo scraper got blocked: what now?](weibo-scraper-blocked.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/weibo-mid-uid-bid/
