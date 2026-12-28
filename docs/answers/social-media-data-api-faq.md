# Chinese social media data API FAQ, platform by platform

DataXAPI's 500+ endpoints read what each platform shows publicly; they do not log in to your account, cannot post, like or comment, and read no private messages or back-office data. Below, platform by platform, is what it can and cannot get, with the questions most asked about charging, accounts and compliance. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get one WeChat Channels video by its ID, a search result's export/ ID or its share link: description, author, time published, likes | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 a call |
| Get one Bilibili video by BV number or link: title, description, uploader, views, likes, coins, saves, danmaku count, length, tags, section | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 a call |
| Get one Kuaishou video by ID or link: caption, author, play and engagement counts, time posted | [`kuaishou.videos.get`](../apis/kuaishou/videos/get.md) | $0.002 a call |
| Get one Weibo post by ID: the whole text (of a long post too), author, likes, comments, reposts, reads (plays on a video post), pictures | [`weibo.posts.get`](../apis/weibo/posts/get.md) | $0.002 a call |
| Get one Zhihu answer by ID or link: its question, text, author, time posted | [`zhihu.answers.get`](../apis/zhihu/answers/get.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What can and can't I get on each platform?

What it cannot get is what the platform keeps private or shows only to the account's owner.

| Platform | Can get | Cannot get |
| --- | --- | --- |
| Xiaohongshu | Notes, comments and replies, users, topics, trends, shop products and reviews, PGY creators and keyword indexes | Note view counts (not public) |
| Douyin | Videos, comments and replies, users and their videos, hot lists, play counts, Ocean Engine indexes, Xingtu creators | An account's back-office fan details and earnings |
| WeChat Official Accounts | Whole articles, article lists, reads, likes and other counts, featured comments and replies, account details and owner | Comments that were not featured |
| WeChat Channels | Videos, comments and replies, accounts and collections, live replays, videos in WeChat Search | Play counts |
| Bilibili | Videos, comments and replies, uploaders and their videos, popular, hot searches | Danmaku text |
| Kuaishou | Videos, comments and replies, users and their videos, hot list | Live room data |
| Weibo | Whole posts, comments and replies, likers, users and followers, hot searches | Posts visible to followers only |
| Zhihu | Answers and articles, questions, comments and replies, columns, pins, users and followers, hot list | Paid content in full |

## How is it charged?

Per call with no subscription; each endpoint has its own price, never charged for a failure. The trial includes $0.10 in credit with no card; after that, top-ups start at $10, by Alipay or card.

## Do I need a platform account or cookie?

No. You hold one DataXAPI key: no platform login, no cookie, no device to keep alive, so nothing touches your own accounts.

## Is the data live?

Yes. Each call fetches from the platform at that moment, and `meta.fetched_at` says when; hot lists are snapshots refreshed every few minutes.

## Is using this data compliant?

It reads publicly visible data only. What you do with it is yours to judge: personal information falls under China's Personal Information Protection Law, and the data should not be used to harass people, repost content or do what the platforms forbid.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# WeChat Official Account article detail, $0.02 a call
npx dataxapi call wechat_mp.articles.get 'url=https://mp.weixin.qq.com/s?__biz=MjM5MjAxNDM4MA==&mid=2667038683&idx=1&sn=0422127e651acd7f6cf6ef7e1cff04bc'

# Xiaohongshu note search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.notes.search 'query=咖啡' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `xiaohongshu.notes.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [How many tokens does a social media API response take in an AI? Every endpoint measured](social-media-api-token-benchmark.md)
- [How does WorkBuddy get WeChat, Douyin and Xiaohongshu data? Connect one MCP server](workbuddy-social-media-data.md)
- [Is DataXAPI the same as Alibaba's DataX?](dataxapi-is-not-datax.md)
- [Can DeepSeek get Douyin, Xiaohongshu and WeChat data? Two ways to have it call the endpoints](deepseek-social-media-data.md)
- [Can Doubao get Douyin, Xiaohongshu and WeChat data? Add a custom plugin in its desktop app](doubao-social-media-data.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/social-media-data-api-faq/
