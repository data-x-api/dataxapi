# Which Douyin API should I use for search, accounts and comments?

3 endpoints cover the usual jobs: with a keyword, douyin.videos.search at $0.02; with an account's link, douyin.users.videos.list at $0.002; with a video, douyin.videos.comments.list at $0.002. Choose Douyin's open platform when your own users sign in and authorise your app. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Search Douyin accounts by terms, a page at a time: account ID, display name, avatar, follower count, post count, total likes | [`douyin.users.search`](../apis/douyin/users/search.md) | $0.002 a call |
| Get a Douyin user's profile by account ID or profile link: name, handle, bio, follower, following and post counts, total likes, verification | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 a call |
| Get one Douyin video or image post by ID or link: caption, author, engagement counts, time posted | [`douyin.videos.get`](../apis/douyin/videos/get.md) | $0.002 a call |
| Get a Douyin video's counts as of now, by its ID: plays and likes | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 a call |
| Get a page of the replies under a Douyin comment, by the comment's ID and its video's ID: text, replier, likes, time posted | [`douyin.comments.replies.list`](../apis/douyin/comments/replies/list.md) | $0.002 a call |
| Get a Douyin hot list: hot searches, rising topics, topic ranking, top search terms or the music chart, with rank and heat | [`douyin.trends.list`](../apis/douyin/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Choose by what you have

For play counts, use [douyin.videos.metrics](../apis/douyin/videos/metrics.md). `douyin.videos.get` returns details and interactions but omits views. Links can be pasted as they are: web links, phone share links, v.douyin.com short links and a whole share text all work where an endpoint takes `url`.

| You have | You want | Endpoint | Each |
| --- | --- | --- | --- |
| A keyword | Videos, about 8 a page; newest or most liked, and by time posted | `douyin.videos.search` | $0.02 |
| A keyword | Accounts, about 30 a page | `douyin.users.search` | $0.002 |
| An account's link | Its profile: followers, posts; total likes with `view=full` | `douyin.users.get` | $0.002 |
| An account's link | Its videos, newest first, about 20 a page | `douyin.users.videos.list` | $0.002 |
| A video's link | Caption, author, likes, comments, shares, saves | `douyin.videos.get` | $0.002 |
| A video's link | Plays and likes | `douyin.videos.metrics` | $0.002 |
| A video's link | Comments, about 20 a page | `douyin.videos.comments.list` | $0.002 |
| A comment's ID and its video's ID | Replies, about 20 a page | `douyin.comments.replies.list` | $0.002 |
| Nothing yet | A hot list, about 50 with rank and heat | `douyin.trends.list` | $0.002 |

## How it differs from Douyin's open platform

The open platform's joining page is mainly for companies, sole proprietors, government bodies, public institutions and social organisations, each with papers to show. Its OpenAPI list starts from an `access_token`, described as the credential for what a user has authorised. Its page on video search says that ability is experimental and not open at present.

It is built for an app that signs people in with Douyin and works with their own accounts. DataXAPI reads public videos, accounts and comments with one key, with no app to register and no account of yours.

## What a study comes to

10 keywords at $0.02 a page give about 80 videos, for $0.20. 5 pages of comments under 20 of them are 100 calls at $0.002, $0.20, for about 2,000 comments. So $0.40. The latest page of 20 competitors' videos adds 20 × $0.002, $0.04.

Search results, account lists and video details have no plays: read them with `douyin.videos.metrics` for the videos that matter.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Douyin user videos, $0.002 a call
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# Douyin video comments, $0.002 a call
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# Douyin video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `douyin.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 露营猝不及防遇上大暴雨，全员挤在一顶帐篷里避雨。外面狂风大雨，帐… | 大… | 96,505 | 2,219 | 60,467 | 2026-09-11 01:32 |
| 沉浸式床车电车雪地露营⛺️零下60度精致女生户外蒸… | 玛… | 148,755 | 6,201 | 51,879 | 2026-01-17 12:01 |
| 沉浸式露营车解压生活，改装车雨中露营，户外暴雨宿营… | 林… | 435 | 15 | 49 | 2026-09-12 12:55 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [Douyin open platform: joining as a developer](https://developer.open-douyin.com/docs/resource/zh-CN/developer/join/join-into-developer-platform)
- [Douyin open platform: OpenAPI list](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/list)
- [Douyin open platform: search ability](https://developer.open-douyin.com/docs/resource/zh-CN/dop/ability/search-management/item-search)

## Read next

- [Douyin API for developers: third-party Douyin data APIs and what they return](douyin-third-party-data-apis.md)
- [Can Douyin's open platform read other people's videos and comments?](douyin-open-platform-api.md)
- [How do I export Douyin comments in bulk to find what users want?](export-douyin-comments-user-needs.md)
- [How do I find Douyin videos that took off from small accounts, and can I pull them in bulk?](douyin-low-fan-viral-videos.md)
- [How do I collect Douyin data? The creator center, the open platform, scrapers and data APIs](how-to-collect-douyin-data.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/which-douyin-api-to-use/
