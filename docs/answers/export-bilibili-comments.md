# How do I export Bilibili comments in bulk?

1,000 comments come to about $0.10: page through bilibili.videos.comments.list with the video's BV number, 20 comments a page at $0.002, and write them to a table. Replies are a separate call. The count of danmaku comes too. DataXAPI reads Bilibili with 10+ endpoints, from $0.002 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of comments on a Bilibili video by BV number, top or newest first: text, commenter and their level, likes, reply count | [`bilibili.videos.comments.list`](../apis/bilibili/videos/comments/list.md) | $0.002 a call |
| Get a page of replies to a Bilibili comment, by the comment's ID and its video's BV number: text, replier, likes, what it answers | [`bilibili.comments.replies.list`](../apis/bilibili/comments/replies/list.md) | $0.002 a call |
| Get one Bilibili video by BV number or link: title, description, uploader, views, likes, coins, saves, danmaku count, length, tags, section | [`bilibili.videos.get`](../apis/bilibili/videos/get.md) | $0.002 a call |
| Get a page of the videos a Bilibili user uploaded, newest first: title, description, views, comments, danmaku count, length, time published | [`bilibili.users.videos.list`](../apis/bilibili/users/videos/list.md) | $0.002 a call |
| Get a page of Bilibili videos for search terms, by relevance, newest or most played: title, uploader, views, likes, saves, comments, length | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How to do it

With uv, one line does it: `uvx bilibili-comments-export BV_NUMBER --pages 50` writes a CSV, `--replies` adds the replies, and it quotes the price first. It is our open-source tool [bilibili-comments-export](https://github.com/data-x-api/bilibili-comments-export).

One video, up to 200 comments: `dataxapi run comments platform=bilibili id=BV_NUMBER pages=10 --out comments.csv` writes a table of comment ID, text, commenter, likes, replies and time, for $0.02. A run takes up to 10 pages.

More than that: `dataxapi call bilibili.videos.comments.list id=BV_NUMBER --pages 50 --max-spend 0.1 --out comments.json` takes about 1,000 for $0.10, as JSON, which a few lines of code or your AI turn into a CSV or an Excel file. In code, pass `page.next_cursor` back as `cursor` until `page.has_more` is false, within the hour a cursor is good for.

The comments endpoint takes the BV number, `BV1` and 12 characters in all, which is in the video's address. Only have a b23.tv short link? `bilibili.videos.get` takes the link and gives the number, at $0.002.

## Replies, and many videos

Comments come most liked first. Replies need the comment's `id` and its `post_id`, both in the comment list. To find the videos, use `bilibili.users.videos.list` for an uploader's, about 30 a page, or `bilibili.videos.search` for a topic's, about 20 a page.

| Job | Calls | Comes to |
| --- | --- | --- |
| 1,000 comments of one video | 50 × $0.002 | $0.10 |
| One page of replies under 50 comments | 50 × $0.002 | $0.10 |
| An uploader's 10 videos, 5 pages of comments each | 1 × $0.002 + 50 × $0.002 | $0.102 |

## Danmaku

The count of danmaku comes with `view=full`: `bilibili.users.videos.list` gives each video's in `ext.danmaku`, and so does `bilibili.videos.get`.

## Good to know

To go from the table to what people want or complain about, ask your AI to group the comments, with how many times each comes up and a line in their own words. Sort by likes first. Leave commenters' names out of what you share. DataXAPI reads public data only.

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

## Read next

- [Bilibili video comments, newest first, by API](bilibili-comments-newest-first.md)
- [Bilibili API: videos, comments and uploader data](bilibili-data-apis.md)
- [Bilibili MCP server for Claude and Cursor](bilibili-mcp.md)
- [How do I let my AI read Zhihu, Bilibili and Weibo?](ai-read-zhihu-bilibili-weibo.md)
- [How many tokens does a social media API response take in an AI? Every endpoint measured](social-media-api-token-benchmark.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/export-bilibili-comments/
