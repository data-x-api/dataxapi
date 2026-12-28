# What does Bilibili's -352 error mean?

-352 is the code Bilibili's web API answers with beside the message 风控校验失败 (risk control check failed). We found no public explanation from Bilibili; open-source tools report it on an account's videos, tied to the IP and session. With a data API you do not handle it: a page of an account's videos is $0.002, and you send only your key and the user's number. DataXAPI reads Bilibili with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of the videos a Bilibili user uploaded, newest first: title, description, views, comments, danmaku count, length, time published | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 a call |
| Get a Bilibili user's profile by user number: name, bio, avatar, verification and what it says, follower and following counts | [`bilibili.users.get`](../apis/bilibili/users/get.md) | $0.002 a call |
| Get one Bilibili video by BV number or link: title, description, uploader, views, likes, coins, saves, danmaku count, length, tags, section | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 a call |
| Get a page of comments on a Bilibili video by BV number, top or newest first: text, commenter and their level, likes, reply count | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Why you run into it

It comes up when your own program reads Bilibili. In yutto issue 876, `/x/space/wbi/arc/search` returned `-352` from time to time with a `v_voucher` in the answer, and turned into HTTP 412 at somewhat higher rates; the report says this depended on the IP and session, not on which account was read. RSSHub issue 16979 shows the same message on its route for an account's videos. So a correct signature does not rule it out. How to get past it is not something we cover.

## If you would rather not deal with it

Each job is one call at $0.002: `bilibili.users.videos.list` for an account's videos, about 30 a page, where `id` is the user's number (mid); `bilibili.users.get` for the account; `bilibili.videos.get` and `bilibili.videos.comments.list` for a video. No signature, cookie or proxy of yours. 100 accounts checked once a week are 400 calls a month, $0.80. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Bilibili user videos, $0.002 a call
npx dataxapi call bilibili.users.videos.list 'id=8047632'

# Bilibili user profile, $0.002 a call
npx dataxapi call bilibili.users.get 'id=8047632'

# Bilibili video detail, $0.002 a call
npx dataxapi call bilibili.videos.get 'id=BV1ECeJ65EZS'

# Bilibili user videos: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call bilibili.users.videos.list 'id=8047632' --pages 5 --max-spend 0.01 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/bilibili/users/videos/list" \
  --data-urlencode "id=8047632" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `bilibili.users.videos.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Comments | Views | Posted (UTC) |
| --- | --- | --- | --- | --- |
| 影视飓风的直升机？怪东西分享9… | 影… | 2,707 | 2,166,840 | 2026-10-09 09:00 |
| 面具比命还重要？墨西哥摔跤手的生活，有多疯… | 影… | 3,700 | 4,974,461 | 2026-09-29 09:00 |
| 三个两亿像素？OPPO Find X10 Pro Max… | 影… | 1,544 | 1,266,614 | 2026-09-28 09:00 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- yutto issue 876: -352 and 412 on an account's videos
- RSSHub issue 16979: error code -352

## Read next

- [Bilibili API: videos, comments and uploader data](bilibili-data-apis.md)
- [How do I export Bilibili comments in bulk?](export-bilibili-comments.md)
- [Bilibili video comments, newest first, by API](bilibili-comments-newest-first.md)
- [Bilibili MCP server for Claude and Cursor](bilibili-mcp.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/bilibili-352-risk-control/
