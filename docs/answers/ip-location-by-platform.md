# How to read the IP location of accounts and comments in bulk: 28 endpoints on 8 platforms

28 endpoints give the IP location, as ext.ip_location in the full view (ask with view=full): accounts or comments on Douyin, Xiaohongshu, WeChat Official Accounts, Channels, Weibo, Zhihu and Kuaishou, and Bilibili videos, as the platform shows it, a province or a country abroad. The table names the endpoint on each platform. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Get a Douyin user's profile by account ID or profile link: name, handle, bio, follower, following and post counts, total likes, verification | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get a Xiaohongshu account by user ID or profile link: name, handle, bio, follower, following and note counts, verification | [`xiaohongshu.users.get`](../apis/xiaohongshu/users/get.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get a page of the featured comments on a WeChat Official Account article by its link: text, commenter, likes, reply count, time posted | [`wechat_mp.articles.comments.list`](../apis/wechat_mp/articles/comments/list.md) | $0.02 a call |
| Get a WeChat Channels account by its ID: name, signature, avatar, IP location, number of videos | [`wechat_channels.users.get`](../apis/wechat_channels/users/get.md) | $0.02 a call |
| Get a page of top-level comments on a WeChat Channels video by its ID: text, commenter, likes, time posted, IP location | [`wechat_channels.videos.comments.list`](../apis/wechat_channels/videos/comments/list.md) | $0.02 a call |
| Get a page of comments on a Weibo post by post ID: text, commenter, likes, reply count, time posted, IP location | [`weibo.posts.comments.list`](../apis/weibo/posts/comments/list.md) | $0.002 a call |
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Get a Zhihu user's profile by the handle in its address: name, headline, follower count, answer and article counts | [`zhihu.users.get`](../apis/zhihu/users/get.md) | $0.002 a call |
| Get a page of comments on a Zhihu answer: text, commenter, likes, reply count, time posted, IP location | [`zhihu.answers.comments.list`](../apis/zhihu/answers/comments/list.md) | $0.002 a call |

Errors and timeouts are not charged. Twelve of them are listed here. Each ID opens its parameters and fields.

## Which endpoints have it?

27 are in the table; the other is the backup version of the Channels account profile.

| Platform | Accounts | Posts and comments |
| --- | --- | --- |
| Douyin | `douyin.users.get` | `douyin.videos.comments.list`, `douyin.comments.replies.list` |
| Xiaohongshu | `xiaohongshu.users.get` | `xiaohongshu.notes.get`, `xiaohongshu.videos.get`, `xiaohongshu.notes.comments.list` |
| WeChat Official Accounts | `wechat_mp.accounts.get` | `wechat_mp.articles.get` (where it was posted from), `wechat_mp.articles.comments.list`, `wechat_mp.comments.replies.list` |
| WeChat Channels | `wechat_channels.users.get` | `wechat_channels.videos.comments.list`, `wechat_channels.comments.replies.list` |
| Weibo | — | `weibo.posts.get`, `weibo.posts.search`, `weibo.users.posts.list`, `weibo.posts.comments.list`, `weibo.comments.replies.list` |
| Zhihu | `zhihu.users.get` | `zhihu.answers.comments.list`, `zhihu.comments.replies.list` |
| Kuaishou | `kuaishou.users.get` | `kuaishou.videos.comments.list`, `kuaishou.comments.replies.list` |
| Bilibili | — | `bilibili.videos.get`, `bilibili.videos.trending` |

## How is it written?

As the platform shows it: mostly a province in China, a country abroad. Xiaohongshu gives it in English letters (the app shows Chinese); a Douyin account's has the 「IP属地：」 label taken off. An account that shows none, or a Zhihu comment from before Zhihu showed them, has null. Cities are not shown and cannot be had.

## How do I count them in bulk?

A comments endpoint is one call a page: page through and count by `ext.ip_location`; an account endpoint is one call an account. Douyin comments are $0.002 a page and Xiaohongshu's $0.02; a failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video comments, $0.002 a call
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# Douyin user profile, $0.002 a call
npx dataxapi call douyin.users.get 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# Douyin video comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `douyin.videos.comments.list` returned, recorded on 2026-10-16. The figures and dates are real; names and text are masked:

| Comment | Author | Likes | Replies | Posted (UTC) |
| --- | --- | --- | --- | --- |
| …终于有人能懂我设计的意义 | 酒… | 11,209 | 1 | 2026-10-10 07:45 |
| 好聪明呀，瞬间赋予了灵魂… | 🎻… | 2,656 | 1 | 2026-10-10 07:43 |
| 此时的设计师：你看，终于有人能懂… | 浩… | 2,937 | 1 | 2026-10-10 07:44 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> for this brand topic, take the first 300 comments on each of Douyin, Xiaohongshu and Weibo, count commenters by IP location, and set the three side by side

## Read next

- [Brand monitoring on Chinese social media: Weibo, Douyin, Xiaohongshu](chinese-social-media-brand-monitoring.md)
- [WeChat MCP server: Official Accounts and Channels in Claude and Cursor](wechat-mcp.md)
- [Where are a Douyin video's commenters? Exporting and counting comment IP locations](douyin-comment-ip-location-stats.md)
- [Can Douyin's open platform read other people's videos and comments?](douyin-open-platform-api.md)
- [My Xiaohongshu scraper keeps getting blocked: what does keeping it up cost against paying per call?](xiaohongshu-scraper-blocked-cost.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/ip-location-by-platform/
