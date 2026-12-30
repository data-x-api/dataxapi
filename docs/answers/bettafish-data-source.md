# BettaFish has no data: how do I feed it public Xiaohongshu and Douyin data?

About $0.92 a topic with DataXAPI, using no account of yours: BettaFish's Insight Agent reads its own database, which its MindSpider crawler is meant to fill, with a scan to log in on each platform the first time. If you would rather not keep accounts for it, write public notes, videos and comments from a data API into the same tables. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What it needs

Its README says data crawling is run separately: `python main.py --deep-sentiment --platforms xhs dy wb` in `MindSpider`. The content goes to tables such as `xhs_note`, `xhs_note_comment`, `douyin_aweme` and `douyin_aweme_comment`, in PostgreSQL by default or MySQL. You still need the model keys it asks for: data does not replace them. MindSpider's README also says it is for study and reference, with no commercial use.

## Which field goes where

Try a few rows first. `xhs_note.time` and `douyin_aweme.create_time` are compared as millisecond timestamps in its search code. `topic_id` and `crawling_task_id` can be left empty. Xiaohongshu search gives an excerpt: `xiaohongshu.notes.get` has the whole text, at $0.02 a note.

| From DataXAPI | `xhs_note` | `douyin_aweme` |
| --- | --- | --- |
| `id` | `note_id` | `aweme_id` |
| `title`, `text` | `title`, `desc` | `title`, `desc` |
| `published_at` | `time` | `create_time` |
| `author.id`, `author.name` | `user_id`, `nickname` | `user_id`, `nickname` |
| `metrics.likes`, `.favorites` | `liked_count`, `collected_count` | `liked_count`, `collected_count` |
| `metrics.comments`, `.shares` | `comment_count`, `share_count` | `comment_count`, `share_count` |
| `url` | `note_url` | `aweme_url` |
| The search word | `source_keyword` | `source_keyword` |

## Comments, and what a topic comes to

A comment's `id`, `post_id`, `text`, `published_at`, `metrics.likes`, `metrics.comments` and `parent_id` go to `comment_id`, `note_id` or `aweme_id`, `content`, `create_time`, `like_count`, `sub_comment_count` and `parent_comment_id`.

One topic. Xiaohongshu: one search at $0.02, then 2 pages of comments under 20 notes at $0.02: $0.82. Douyin: one search at $0.02, then 5 pages of comments under 8 videos at $0.002: $0.10. So $0.92 for about 1,200 comments.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# Xiaohongshu note detail, $0.02 a call
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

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

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- BettaFish's README
- MindSpider's README
- BettaFish's table definitions

## Read next

- [How do I connect Xiaohongshu data to Coze (扣子)?](xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](xiaohongshu-dify.md)
- [xiaohongshu-mcp says 300011 Account abnormal, or redirects to rednote abroad: what now?](xiaohongshu-mcp-300011.md)
- [How do I get Xiaohongshu data into n8n?](xiaohongshu-n8n.md)
- [Can Xiaohongshu's open platform read notes and comments?](xiaohongshu-open-platform-api.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/bettafish-data-source/
