# What are Bilibili's 412 error and wbi?

They are two things. 412 is an HTTP status that open-source tools report as Bilibili's risk control stopping a request. wbi is a signature on some of Bilibili's web requests, seen in addresses like /x/space/wbi/arc/search. With a data API you handle neither: a page of search is $0.002, and you send only your key and a keyword. DataXAPI reads Bilibili with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of Bilibili videos for search terms, by relevance, newest or most played: title, uploader, views, likes, saves, comments, length | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 a call |
| Get one Bilibili video by BV number or link: title, description, uploader, views, likes, coins, saves, danmaku count, length, tags, section | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 a call |
| Get a page of comments on a Bilibili video by BV number, top or newest first: text, commenter and their level, likes, reply count | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 a call |
| Get a page of the videos a Bilibili user uploaded, newest first: title, description, views, comments, danmaku count, length, time published | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Why you run into them

They come up when your own program reads Bilibili. The yutto project's issues show both sides: one reports 412 on a video-details address that did not happen on the `wbi` one, and another reports `-352` and then 412 on an account's videos at somewhat higher rates, depending on the IP and the session rather than on which account was read. So a correct signature alone does not rule out a 412. How the signature is worked out is not something we cover.

## If you would rather not deal with them

Each job is one call at $0.002: `bilibili.videos.search`, `bilibili.videos.get`, `bilibili.videos.comments.list` and `bilibili.users.videos.list`. No signature, cookie or proxy of yours. A failed call is not charged, and 1,000 calls come to $2.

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

- yutto issue 866: 412 on the video details address
- yutto issue 876: -352 and 412 on an account's videos
- MediaCrawler: Bilibili request signing

## Read next

- [How do I export Bilibili comments in bulk?](export-bilibili-comments.md)
- [Bilibili API: videos, comments and uploader data](bilibili-data-apis.md)
- [Bilibili MCP server for Claude and Cursor](bilibili-mcp.md)
- [Bilibili video comments, newest first, by API](bilibili-comments-newest-first.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/bilibili-412-wbi/
