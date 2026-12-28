# Bilibili video comments, newest first, by API

1 parameter: sort=latest makes bilibili.videos.comments.list page back from the newest comment, at $0.002 a page. The default, popular, orders by popularity. Both orders give about 20 a page. DataXAPI reads Bilibili with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of comments on a Bilibili video by BV number, top or newest first: text, commenter and their level, likes, reply count | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 a call |
| Get a page of replies to a Bilibili comment, by the comment's ID and its video's BV number: text, replier, likes, what it answers | [`bilibili.comments.replies.list`](../apis/bilibili/comments/replies/list.md) | $0.002 a call |
| Get one Bilibili video by BV number or link: title, description, uploader, views, likes, coins, saves, danmaku count, length, tags, section | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Do pages repeat?

No. Recorded newest first, the second page was all older than the first and repeated none of it. To page, pass the previous page's `page.next_cursor` back as it is. Each comment has its text, the commenter and their level, `ext.author_level`, likes, replies and time.

## When newest, when popular?

To follow reactions to a new video or monitor on a schedule, use `latest` and stop at the comment you saw last time; for the views most people agree with, `popular`. Replies under a comment are `bilibili.comments.replies.list`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Bilibili video comments, $0.002 a call
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS'

# Bilibili comment replies, $0.002 a call
npx dataxapi call bilibili.comments.replies.list 'id=316663705296' 'post_id=BV1iWtR6pEFP'

# Bilibili video detail, $0.002 a call
npx dataxapi call bilibili.videos.get 'id=BV1ECeJ65EZS'

# Bilibili video comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call bilibili.videos.comments.list 'id=BV1ECeJ65EZS' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `bilibili.videos.comments.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Comment | Author | Likes | Replies | Posted (UTC) |
| --- | --- | --- | --- | --- |
| 贵公司财务真是一个充满挑战性的岗位… | 碎… | 730 | 16 | 2026-10-09 09:14 |
| tim,和lks一起出一期互相锐评对方的图一乐！这个点子怎么样？… | 头… | 231 | 4 | 2026-10-09 10:13 |
| 强烈建议Tim去搞个自动炒菜机，上次关注这个行业已经是五六年前了… | 怪… | 692 | 60 | 2026-10-09 09:19 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> get the 50 newest comments of this Bilibili video (a BV ID) and sum up what people complain about

## Read next

- [How do I export Bilibili comments in bulk?](export-bilibili-comments.md)
- [Bilibili API: videos, comments and uploader data](bilibili-data-apis.md)
- [Bilibili MCP server for Claude and Cursor](bilibili-mcp.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- [Chinese social media data API FAQ, platform by platform](social-media-data-api-faq.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/bilibili-comments-newest-first/
