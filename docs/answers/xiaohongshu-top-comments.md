# How to get a Xiaohongshu note's top comments, by likes, with IP locations

1 call a page: xiaohongshu.notes.comments.list with the note's ID or link and sort=popular puts the most liked comments first, at $0.02 a page, each with text, commenter, likes, replies and time; the full view adds the commenter's IP location. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get a page of replies to a Xiaohongshu comment, by the comment's ID and its note's ID: text, replier, likes, time posted | [`xiaohongshu.comments.replies.list`](../apis/xiaohongshu/comments/replies/list.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What to pass?

`id` is the 24 characters after explore/ in the note's link; with a link or shared text, pass it as `url`, xhslink.com short links included. `sort` is `latest` by default; `popular` for top comments. The IP location is `ext.ip_location`, in the full view (`view=full`), with the province written in English letters (the app shows it in Chinese).

The replies under a top comment come from `xiaohongshu.comments.replies.list` with the comment's `id` and the note's `post_id`, at $0.02 a page.

## How many calls for 20 notes?

The first page of top comments of each (about 10, at most 20) is 20 calls at $0.02; for every comment keep paging, each page charged on its own. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# Xiaohongshu comment replies, $0.02 a call
npx dataxapi call xiaohongshu.comments.replies.list 'id=6a9c5c160000000015022a5c' 'post_id=6a9c5884000000002b002d95'

# Xiaohongshu note detail, $0.02 a call
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# Xiaohongshu note comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `xiaohongshu.notes.comments.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Comment | Author | Likes | Replies | Posted (UTC) |
| --- | --- | --- | --- | --- |
| “胜利属于最坚韧的… | 茵… | 0 | 0 | 2026-10-11 13:28 |
| 今天我看了… | 王… | 0 | 0 | 2026-10-11 13:26 |
| 麻烦给郑钦文定制一双合脚的鞋，大家都要抵制你啦… | 大… | 0 | 0 | 2026-10-08 02:55 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> for these 20 Xiaohongshu notes (links), take the 20 most liked comments of each, count the commenters by province and sum up the three things people care about most

## Read next

- [How do I spot complaints about my brand on Xiaohongshu at low cost?](spot-xiaohongshu-brand-complaints.md)
- [How do I export Xiaohongshu comments in bulk to find what users complain about?](export-xiaohongshu-comments-pain-points.md)
- [MediaCrawler gets blocked on Xiaohongshu with status 461: what do I switch to?](mediacrawler-alternative.md)
- [How do I connect Xiaohongshu data to Coze (扣子)?](xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](xiaohongshu-dify.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-top-comments/
