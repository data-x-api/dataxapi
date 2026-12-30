# How do I export Xiaohongshu comments in bulk to find what users complain about?

Search notes on the topic, take each note's comments page by page, and give the table to your AI to sort by complaint. One page of search and 3 pages of comments under each of 20 notes are 61 calls at $0.02: $1.22, for about 600 comments. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of replies to a Xiaohongshu comment, by the comment's ID and its note's ID: text, replier, likes, time posted | [`xiaohongshu.comments.replies.list`](../apis/xiaohongshu/comments/replies/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How to do it

With an AI that has DataXAPI connected, say: “Search Xiaohongshu for this product, take 3 pages of comments under the top 20 notes, and list the complaints: what, how many times, and a line in the user's own words.”

Without an AI: `xiaohongshu.notes.search` gives the notes; `xiaohongshu.notes.comments.list` takes a note's ID or link and gives about 10 comments a page, newest first: text, commenter, likes, replies, time. Use `dataxapi call` with `--pages` and `--out` to write them to a file. The `dataxapi run comments` Skill writes a CSV, but a run is capped at $0.05, which is 2 pages here.

## Good to know

These are top-level comments. Replies are a separate call, `xiaohongshu.comments.replies.list`, about 5 a page at $0.02: take them only under comments that matter. Sort by likes first: a complaint many people agreed with counts for more than one that was repeated once.

Commenters' names are personal information: leave them out of what you analyse and share.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu comment replies, $0.02 a call
npx dataxapi call xiaohongshu.comments.replies.list 'id=6a9c5c160000000015022a5c' 'post_id=6a9c5884000000002b002d95'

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

## Read next

- [How do I spot complaints about my brand on Xiaohongshu at low cost?](spot-xiaohongshu-brand-complaints.md)
- [MediaCrawler gets blocked on Xiaohongshu with status 461: what do I switch to?](mediacrawler-alternative.md)
- [How do I connect Xiaohongshu data to Coze (扣子)?](xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](xiaohongshu-dify.md)
- [xiaohongshu-mcp says 300011 Account abnormal, or redirects to rednote abroad: what now?](xiaohongshu-mcp-300011.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/export-xiaohongshu-comments-pain-points/
