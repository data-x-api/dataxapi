# What does status 432 mean on Weibo?

432 is the HTTP status people report from Weibo's mobile API at m.weibo.cn, shown as 432 Client Error. We found no public explanation from Weibo; the author of weibo-crawler reads it as a limit for a while, or a cookie problem. With a data API you do not deal with it: a page of an account's posts is $0.002, with no cookie of yours. DataXAPI reads Weibo with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the posts on a Weibo user's profile (their own and their reposts) by user ID, newest first | [`weibo.users.posts.list`](../apis/weibo/users/posts/list.md) | $0.002 a call |
| Get a Weibo user's profile by user ID: name, bio, avatar, verification, follower and following counts, number of posts | [`weibo.users.get`](../apis/weibo/users/get.md) | $0.002 a call |
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Get a page of comments on a Weibo post by post ID: text, commenter, likes, reply count, time posted, IP location | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 a call |
| Get one Weibo post by ID: the whole text (of a long post too), author, likes, comments, reposts, reads (plays on a video post), pictures | [`weibo.posts.get`](../apis/weibo/posts/get.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Why you run into it

It comes up when your own program reads `m.weibo.cn/api/container/getIndex`. weibo-crawler's issues hold many reports. In issue 565 the author says it is probably a limit for a while that usually lifts by itself. In issue 578 he thinks it is a cookie problem, and one user gets it even in a browser. Users report it both with and without a cookie, so no one cause explains all of them. How to get past it is not something we cover.

## If you would rather not deal with it

Each job is one call at $0.002: `weibo.users.posts.list` for an account's posts, about 20 a page, by its user ID; `weibo.users.get` for the account; `weibo.posts.search` for a keyword, about 10 a page; `weibo.posts.comments.list` for comments. No cookie or account of yours. 50 accounts checked once a day are 1,500 calls a month, $3. A long post is cut short in the list: use `weibo.posts.get` for the ones that matter. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Weibo user posts, $0.002 a call
npx dataxapi call weibo.users.posts.list 'id=2803301701'

# Weibo user profile, $0.002 a call
npx dataxapi call weibo.users.get 'id=2803301701'

# Weibo realtime search, $0.002 a call
npx dataxapi call weibo.posts.search 'query=新能源汽车'

# Weibo user posts: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call weibo.users.posts.list 'id=2803301701' --pages 5 --max-spend 0.01 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/weibo/users/posts/list" \
  --data-urlencode "id=2803301701" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `weibo.users.posts.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Posted (UTC) |
| --- | --- | --- | --- | --- |
| 全新… | 小… | 452 | 235 | 2026-09-23 12:01 |
| — | 小… | 72 | 8 | 2026-10-12 08:00 |
| 来看博主… | 小… | 54 | 3 | 2026-10-12 07:09 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- weibo-crawler issue 565: the author on 432
- weibo-crawler issue 578: 432 and cookies
- weibo-crawler issue 530: 432 on getIndex

## Read next

- [Weibo MCP server for Claude and Cursor](weibo-mcp.md)
- [Weibo video plays by API](weibo-video-play-count.md)
- [Weibo data API: posts, comments and trending](weibo-data-apis.md)
- [My Weibo scraper got blocked: what now?](weibo-scraper-blocked.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/weibo-432-client-error/
