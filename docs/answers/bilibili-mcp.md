# Bilibili MCP server for Claude and Cursor

DataXAPI's MCP server has 10+ Bilibili endpoints: video search, video details, comments and replies, uploaders and their videos, the popular list and hot searches. In Claude, Cursor or ChatGPT you ask in a sentence at $0.002 a call, with no account or wbi signature of yours. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Bilibili videos for search terms, by relevance, newest or most played: title, uploader, views, likes, saves, comments, length | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 a call |
| Get a page of comments on a Bilibili video by BV number, top or newest first: text, commenter and their level, likes, reply count | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 a call |
| Get a page of the videos a Bilibili user uploaded, newest first: title, description, views, comments, danmaku count, length, time published | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 a call |
| Get Bilibili's current hot search terms, up to 50, with rank, heat and the words the list shows for each | [`bilibili.trends.list`](../apis/bilibili/trends/list.md) | $0.002 a call |
| Get a page of Bilibili's popular videos: title, description, uploader, views, likes, coins, saves, danmaku count, length, section | [`bilibili.videos.trending`](../apis/bilibili/videos/trending.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What can I ask about Bilibili?

A video link, a b23.tv short link or a BV number will do.

| You say | What it calls |
| --- | --- |
| The 20 most played 机械键盘 review videos on Bilibili | `bilibili.videos.search` |
| What this video's top comments say | `bilibili.videos.comments.list` |
| Plays and danmaku of this uploader's last 30 videos | `bilibili.users.videos.list` |
| Bilibili's hot searches and popular list right now | `bilibili.trends.list`, `bilibili.videos.trending` |

## Good to know

It reads public data only; it cannot upload, comment or send danmaku. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Bilibili video search, $0.002 a call
npx dataxapi call bilibili.videos.search 'query=机械键盘'

# Bilibili video comments, $0.002 a call
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS'

# Bilibili user videos, $0.002 a call
npx dataxapi call bilibili.users.videos.list 'id=8047632'

# Bilibili video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call bilibili.videos.search 'query=机械键盘' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `bilibili.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 【2026年9月键盘推荐】万字爆肝！开学季千元内性价比键盘自费实… | 超… | 15,676 | 1,537 | 1,490,952 | 2026-09-03 03:15 |
| 谁的机械键盘放我这里了！为电竞而生，雷蛇v3竞技版键盘开箱… | 侵… | 0 | 1 | 0 | 2026-10-11 23:42 |
| — | 让… | 1,651 | 565 | 98,212 | 2026-09-16 07:15 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Bilibili API: videos, comments and uploader data](bilibili-data-apis.md)
- [How do I export Bilibili comments in bulk?](export-bilibili-comments.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- [China trending API: Douyin, Weibo, Zhihu and Bilibili hot lists](china-trending-api.md)
- [Bilibili video comments, newest first, by API](bilibili-comments-newest-first.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/bilibili-mcp/
