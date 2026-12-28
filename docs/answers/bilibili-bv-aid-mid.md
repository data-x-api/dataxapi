# What are Bilibili BV ids, aids and mids?

A BV id names a video: 12 characters starting with BV1, right after bilibili.com/video/ in its link; an aid is the same video's older number; a mid is a user's number, the digits after space.bilibili.com/. DataXAPI reads a video by BV id (or its link or b23.tv short link pasted as it is) and an uploader by mid, at $0.002 a call. DataXAPI reads Bilibili with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get one Bilibili video by BV number or link: title, description, uploader, views, likes, coins, saves, danmaku count, length, tags, section | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 a call |
| Get a Bilibili user's profile by user number: name, bio, avatar, verification and what it says, follower and following counts | [`bilibili.users.get`](../apis/bilibili/users/get.md) | $0.002 a call |
| Get a page of the videos a Bilibili user uploaded, newest first: title, description, views, comments, danmaku count, length, time published | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 a call |
| Get a page of comments on a Bilibili video by BV number, top or newest first: text, commenter and their level, likes, reply count | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 a call |
| Get a page of replies to a Bilibili comment, by the comment's ID and its video's BV number: text, replier, likes, what it answers | [`bilibili.comments.replies.list`](../apis/bilibili/comments/replies/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How do I read them off a link?

The app shares a b23.tv short link; give it to the endpoint as it is, and it is opened once to see which video it leads to.

| ID | Looks like | Where |
| --- | --- | --- |
| BV id | `BV1ECeJ65EZS` | `bilibili.com/video/BV…` |
| aid | Digits | Old links, `bilibili.com/video/av…` |
| mid (user number) | `8047632` | `space.bilibili.com/8047632` |
| Comment ID | Digits | The `id` the comment endpoint returns, passed with the BV id for replies |

## Which endpoint takes which ID?

`bilibili.videos.get` and `bilibili.videos.comments.list` take a BV id; `bilibili.users.get` and `bilibili.users.videos.list` a mid; `bilibili.comments.replies.list` a comment ID with the BV id. In video details and search results, `author.id` is the uploader's mid.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Bilibili video detail, $0.002 a call
npx dataxapi call bilibili.videos.get 'id=BV1ECeJ65EZS'

# Bilibili user profile, $0.002 a call
npx dataxapi call bilibili.users.get 'id=8047632'

# Bilibili user videos, $0.002 a call
npx dataxapi call bilibili.users.videos.list 'id=8047632'

# Bilibili user videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call bilibili.users.videos.list 'id=8047632' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `bilibili.videos.get` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Title or text | 影视飓风的直升机？怪东西分享9… |
| Author | 影… |
| Likes | 140,338 |
| Comments | 2,707 |
| Shares | 4,696 |
| Views | 2,166,787 |
| Posted (UTC) | 2026-10-09 09:00 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [How do I export Bilibili comments in bulk?](export-bilibili-comments.md)
- [Bilibili video comments, newest first, by API](bilibili-comments-newest-first.md)
- [Bilibili API: videos, comments and uploader data](bilibili-data-apis.md)
- [Bilibili MCP server for Claude and Cursor](bilibili-mcp.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/bilibili-bv-aid-mid/
