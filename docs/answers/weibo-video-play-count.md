# Weibo video plays by API

1 field: metrics.views is a Weibo video's plays on posts of the author's own, from weibo.posts.get ($0.002 a call), a user's posts and the search alike. On a repost of someone's video it is null, the count being the original's. DataXAPI reads Weibo with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Weibo post by ID: the whole text (of a long post too), author, likes, comments, reposts, reads (plays on a video post), pictures | [`weibo.posts.get`](../apis/weibo/posts/get.md) | $0.002 a call |
| Get a page of the posts on a Weibo user's profile (their own and their reposts) by user ID, newest first | [`weibo.users.posts.list`](../apis/weibo/users/posts/list.md) | $0.002 a call |
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Get a Weibo user's profile by user ID: name, bio, avatar, verification, follower and following counts, number of posts | [`weibo.users.get`](../apis/weibo/users/get.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## And the reads of other posts?

An ordinary post's reads come only from the post detail, `weibo.posts.get`, also as `metrics.views`; in lists and the search a post that is no video has null there. For one account's video plays in bulk, page through `weibo.users.posts.list`: every video post of its own carries its plays.

## What else comes with it?

The same post has likes, comments, reposts, topics, the IP location `ext.ip_location` and the ID of the post it reposts, `ext.reposted_id`. An account's interactions in all, as its profile shows, are `ext.interactions` of `weibo.users.get`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Weibo post detail, $0.002 a call
npx dataxapi call weibo.posts.get 'id=5352571897120856'

# Weibo user posts, $0.002 a call
npx dataxapi call weibo.users.posts.list 'id=2803301701'

# Weibo realtime search, $0.002 a call
npx dataxapi call weibo.posts.search 'query=新能源汽车'

# Weibo user posts: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call weibo.users.posts.list 'id=2803301701' --pages 5 --max-spend 0.01 --out result.json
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

For example:

> get the last 5 pages of this Weibo account's (a uid) posts, keep its own videos and rank the top 10 by plays

## Read next

- [Weibo MCP server for Claude and Cursor](weibo-mcp.md)
- [Weibo data API: posts, comments and trending](weibo-data-apis.md)
- [My Weibo scraper got blocked: what now?](weibo-scraper-blocked.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- [Social media API responses fill the AI's context and burn tokens: what to do](api-response-too-many-tokens.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/weibo-video-play-count/
