# China social data MCP for Claude and Cursor: Xiaohongshu, Douyin, WeChat

Yes. DataXAPI's MCP server has 500+ endpoints on one key for public data from Xiaohongshu, Douyin, WeChat Official Accounts and Channels, Bilibili, Kuaishou, Weibo and Zhihu, asked in a sentence in Claude, Cursor or ChatGPT, with no platform account or cookie of yours. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published | [`wechat_mp.accounts.articles.list`](../apis/wechat_mp/accounts/articles/list.md) | $0.02 a call |
| Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments | [`wechat_mp.articles.metrics`](../apis/wechat_mp/articles/metrics.md) | $0.02 a call |
| Get Weibo's current hot search list, 50 terms, with rank, heat and label (new, hot and the like) | [`weibo.trends.list`](../apis/weibo/trends/list.md) | $0.002 a call |
| Get Zhihu's hot list: the questions on it, their rank, heat (approximate), answer and follower counts, when each was asked | [`zhihu.trends.list`](../apis/zhihu/trends/list.md) | $0.002 a call |
| Get Bilibili's current hot search terms, up to 50, with rank, heat and the words the list shows for each | [`bilibili.trends.list`](../apis/bilibili/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What can I ask once it is connected?

Say what you want and the AI picks the endpoints. A few common asks:

| You say | What it calls |
| --- | --- |
| Recent Xiaohongshu notes on 露营装备, most liked first, 20 of them | `xiaohongshu.notes.search` |
| What people complain about under this Douyin video (a link) | `douyin.videos.comments.list` |
| The titles and reads of this Official Account's last 30 articles | `wechat_mp.accounts.articles.list`, `wechat_mp.articles.metrics` |
| The top 10 of today's Weibo, Zhihu and Bilibili hot lists | `weibo.trends.list`, `zhihu.trends.list`, `bilibili.trends.list` |

## How does it differ from an MCP that logs in with my account?

Most open-source platform MCPs use your own account: a QR login, a process you run, and a dropped session when the cookie expires or the account signs in elsewhere, with some risk to the account. DataXAPI's is a remote server that takes a key and reads public data only; it cannot post, like or comment. Paid per call; a failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Douyin video comments, $0.002 a call
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# WeChat Official Account articles, $0.02 a call
npx dataxapi call wechat_mp.accounts.articles.list 'id=gh_13c97ab93ce8'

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

- [Douyin, WeChat and Xiaohongshu data in Claude Code and Codex](claude-code-codex-china-social-data.md)
- [How does WorkBuddy get WeChat, Douyin and Xiaohongshu data? Connect one MCP server](workbuddy-social-media-data.md)
- [China trending API: Douyin, Weibo, Zhihu and Bilibili hot lists](china-trending-api.md)
- [Brand monitoring on Chinese social media: Weibo, Douyin, Xiaohongshu](chinese-social-media-brand-monitoring.md)
- [Is DataXAPI the same as Alibaba's DataX?](dataxapi-is-not-datax.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/china-social-data-mcp/
