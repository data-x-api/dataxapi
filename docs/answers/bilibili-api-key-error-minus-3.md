# What does Bilibili's API校验密匙错误 (code -3) mean?

-3 is the code that comes with Bilibili's message API校验密匙错误 (API key check failed). We found no public explanation from Bilibili, and the reports we read come from third-party clients. If you only use such a client, update it or ask its author. To read Bilibili data from a program, a data API asks for no Bilibili app key: a page of search is $0.002. DataXAPI reads Bilibili with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Bilibili videos for search terms, by relevance, newest or most played: title, uploader, views, likes, saves, comments, length | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 a call |
| Get one Bilibili video by BV number or link: title, description, uploader, views, likes, coins, saves, danmaku count, length, tags, section | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 a call |
| Get a page of comments on a Bilibili video by BV number, top or newest first: text, commenter and their level, likes, reply count | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 a call |
| Get a page of the videos a Bilibili user uploaded, newest first: title, description, views, comments, danmaku count, length, time published | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Where it shows up

In these cases it looks tied to how the client sends its request, not to a ban on your account. That is our reading, not Bilibili's. How a request's `sign` is worked out is not something we cover.

| Where | What was reported |
| --- | --- |
| BiliRoaming-Rust-Server issue 102 | A request carrying `appkey` and `sign` was answered with `code` -3 |
| downkyicore issue 504 | Logging in by scan failed with it. One user saw it on the international version and not on the China version; the author could not reproduce it |
| PiliNara issue 55 | Searching live streams with a space in the words gave it; the author found the cause and fixed it in the next version |

## If you are reading data from a program

Each job is one call at $0.002: `bilibili.videos.search` with a keyword, about 20 a page; `bilibili.videos.get` with a video's link; `bilibili.videos.comments.list` for its comments; `bilibili.users.videos.list` for an account's videos. You send your DataXAPI key and no `appkey`, `sign` or cookie. A failed call is not charged, and 1,000 calls come to $2.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Bilibili video search, $0.002 a call
npx dataxapi call bilibili.videos.search 'query=机械键盘'

# Bilibili video detail, $0.002 a call
npx dataxapi call bilibili.videos.get 'id=BV1ECeJ65EZS'

# Bilibili video comments, $0.002 a call
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS'

# Bilibili video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call bilibili.videos.search 'query=机械键盘' --pages 5 --max-spend 0.01 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/bilibili/videos/search" \
  --data-urlencode "query=机械键盘" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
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

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- BiliRoaming-Rust-Server issue 102: code -3
- downkyicore issue 504
- PiliNara issue 55

## Read next

- [How do I export Bilibili comments in bulk?](export-bilibili-comments.md)
- [Bilibili API: videos, comments and uploader data](bilibili-data-apis.md)
- [Bilibili MCP server for Claude and Cursor](bilibili-mcp.md)
- [Bilibili video comments, newest first, by API](bilibili-comments-newest-first.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/bilibili-api-key-error-minus-3/
