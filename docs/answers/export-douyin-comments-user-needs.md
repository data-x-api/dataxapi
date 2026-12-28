# How do I export Douyin comments in bulk to find what users want?

List the videos, take each one's comments page by page, and give the table to your AI to sort by need. One page of an account's videos and 5 pages of comments under each of its 20 videos are 101 calls at $0.002: $0.202, for about 2,000 comments. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Get a page of the videos a Douyin account has posted, newest first: caption, engagement counts, time posted | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of the replies under a Douyin comment, by the comment's ID and its video's ID: text, replier, likes, time posted | [`douyin.comments.replies.list`](../apis/douyin/comments/replies/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How to do it

Pick the videos: `douyin.users.videos.list` for an account's, or `douyin.videos.search` at $0.02 a page, about 8 videos, for a topic's. Then, for each video: `dataxapi run comments platform=douyin id=VIDEO_ID pages=5 --out comments.csv` writes a table of comment ID, text, commenter, likes, replies and time. A run takes up to 10 pages.

Then ask your AI: “Read these comments. List what people ask for or wish existed, such as ‘is there one that’, ‘where can I buy’, ‘can it’, with how many times each comes up and a line in their own words.” With DataXAPI connected, one sentence can do the whole thing.

## Good to know

Each page is one call. Replies are separate, through `douyin.comments.replies.list`, at $0.002 for about 20. A failed call is not charged. Commenters' names are personal information: leave them out of what you share.

## A sample for a topic: one page of search, the most liked videos, a few pages each

To hear what people say about a topic rather than one account: search M wordings of it with `douyin.videos.search`, the wording as `query`, one page each. Put the videos together, keep each `id` once, skip any whose `metrics.comments` is 0, and keep the N with the most `metrics.likes` in what the search gave. Then take K pages of comments under each with `douyin.videos.comments.list`: the video's ID as `id`, and for the next page `page.next_cursor` as `cursor`. A page holds about 20.

At most it is M + N × K calls, and the most it comes to is M × $0.02 a search page plus N × K × $0.002 a comment page; stopping early costs less. One wording, the top 5 videos and 2 pages each are at most 11 calls, $0.04, for about 200 comments at about 20 a page; three wordings, at most 13 calls, $0.08.

Where to stop: move to the next video once you have K pages of it, `page.has_more` is false, or a page comes back with no comments; stop when N videos are done. If the search gave fewer than N videos with comments, deliver what there is rather than paging the search to make up the number. To cap the batch, open a run with `POST /v1/runs`: `max_amount` the most it comes to, as a decimal string such as `0.04`, `max_calls` M + N × K (a retried call counts again, so leave room if you retry), and `task_id` and `task_revision` as two labels of your own that start with a letter or digit, such as `douyin-sample` and `2026-12-18`. Send the `data.run_id` it answers as `X-Run-Id` on each call; a run lasts an hour unless `ttl_seconds` says longer. `X-Max-Price` caps a single call.

Removing repeats: a video by its `id`, a comment by its own `id`, both kept as text: they are longer than a spreadsheet or JavaScript number holds exactly. Put the video ID and the time read on each row; next time on the same topic, add only the comment IDs the table does not have yet.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video comments, $0.002 a call
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014'

# Douyin user videos, $0.002 a call
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Douyin video comments: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.comments.list 'id=7694940173372575014' --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `douyin.videos.comments.list` returned, recorded on 2026-10-16. The figures and dates are real; names and text are masked:

| Comment | Author | Likes | Replies | Posted (UTC) |
| --- | --- | --- | --- | --- |
| …终于有人能懂我设计的意义 | 酒… | 11,209 | 1 | 2026-10-10 07:45 |
| 好聪明呀，瞬间赋予了灵魂… | 🎻… | 2,656 | 1 | 2026-10-10 07:43 |
| 此时的设计师：你看，终于有人能懂… | 浩… | 2,937 | 1 | 2026-10-10 07:44 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [How do I export Douyin data?](export-douyin-data.md)
- [Which Douyin API should I use for search, accounts and comments?](which-douyin-api-to-use.md)
- [Douyin MCP server for Claude and Cursor](douyin-mcp.md)
- [How do I collect Douyin data? The creator center, the open platform, scrapers and data APIs](how-to-collect-douyin-data.md)
- [How do I add a Xiaohongshu or Douyin Skill to my AI?](xiaohongshu-douyin-skill.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/export-douyin-comments-user-needs/
