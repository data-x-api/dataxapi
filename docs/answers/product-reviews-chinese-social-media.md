# Product reviews and comments from Chinese social media in bulk

Word of mouth sits in three places: Xiaohongshu notes and their comments, comments under Douyin videos, and buyers' reviews in the Xiaohongshu shop. DataXAPI reads all three on one key: a page of Xiaohongshu comments is $0.02, Douyin comments $0.002, shop reviews $0.02; hand them to an AI to sort. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Get a page of comments on a Douyin video: text, commenter, likes, reply count, time posted | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 a call |
| Search the products of Xiaohongshu's shop by terms: title, current and original price in yuan, units sold, picture, shop | [`xiaohongshu.shop.products.search`](../apis/xiaohongshu/shop/products/search.md) | $0.02 a call |
| Get the first page of buyers' reviews of a product of Xiaohongshu's shop by the product's ID: text, rating, variant bought, pictures, likes | [`xiaohongshu.shop.products.reviews.list`](../apis/xiaohongshu/shop/products/reviews/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Where from, with which endpoint?

Search posts or products for the product's name, then read the comments or reviews.

| Source | Search with | Then read |
| --- | --- | --- |
| Xiaohongshu notes | `xiaohongshu.notes.search` | `xiaohongshu.notes.comments.list` |
| Douyin videos | `douyin.videos.search` | `douyin.videos.comments.list` |
| Xiaohongshu shop | `xiaohongshu.shop.products.search` | `xiaohongshu.shop.products.reviews.list`: rating, variant, photos |

## How much for one product?

Xiaohongshu: a page of search and a page of comments under 20 notes, $0.42. Douyin: a page of search and 2 pages of comments under 20 videos, $0.10. Shop: a page of search and a page of reviews for 5 products, $0.12. $0.64 for about 1,000 comments and reviews. A failed call is not charged.

## How do I analyse them?

Connected to Claude or ChatGPT, say: “Get the Xiaohongshu and Douyin comments about this product, sort them into results, price, packaging and service, with 3 quotes each.”

## A research round you can trace back: the rules to fix first

For a round of research that someone else can check, write four things down before you fetch: the Chinese search term and its English name, the time window, how the sample is chosen and which rows do not count. The table shows how they stood in one round of DataXAPI's own test on Xiaohongshu on 2026-12-15 (the first round, from the keyword): the rules in the first four rows were fixed before fetching, and what follows “Result” is what came of them; the last row, rows that do not count, was sorted by hand after. For your own research, write the sorting rules down before fetching too.

Search with the words Chinese users use; the English name is for the report, not the search. Write the rules before fetching rather than after seeing the results; a changed rule is a new round, fetched again.

| Rule | As set in that round |
| --- | --- |
| Term and English name | 通勤双肩包 = commuter backpack; to be chosen, a note's title or text must contain 双肩包 (backpack) or 通勤 (commute) |
| Time window | Whatever was there when fetched, with no range of posting dates; this path fetched on 2026-12-15, 09:34–09:37 (UTC+8). Result: the comments in the sample were posted from 2026-03-17 to 2026-12-09 |
| Notes | Chosen beforehand from a page searched by relevance: the first 3 in the order returned with a 24-character note ID, one of the words above in the title or text and at least 40 comments shown, their links kept; this round searched the keyword again. Result: the same 3 were on its first page |
| Comments | Top-level comments most liked first, page 1 and up to 2 more a note; replies under the first one in each note that shows replies, at most 2 pages |
| Rows that do not count (sorted by hand after) | About the creator's looks or clothes, only emoji, a place name or a tagged friend; asking for the buying link, counted apart and not as feedback; unclear whether about the bag or the person, marked unclear |

## What the feedback table looks like, and what the round cost

One row a comment, with columns for an excerpt of the original, an English translation, the theme, where it sits under its note, which comment sees it differently, and why something is missing or left out. Where it sits is the note's and comment's IDs, a reply joined to its top-level comment and to the row it answers; the table below uses the aliases of the de-identified sample from DataXAPI's Xiaohongshu test of 2026-12-15 instead, and your own table should keep the real IDs so any row can be checked against the note. Long comments are cut to a few words, short ones are given whole; no names, IDs or links.

In DataXAPI's Xiaohongshu test of 2026-12-15, the first round's path from the keyword 通勤双肩包 gave 119 usable comments (with an ID, text and a time, joined to their note). As sorted by hand for this round: 46 counted as discussion of the product, 17 asked for the link, 53 were about the creator or otherwise not about the product (emoji, a place name, a tagged friend), 1 was unclear and 2 were only a thank-you or an OK. None of the 44 under one of the notes counted as product feedback: a note that ranks for the term need not have comments about the product.

This path (DataXAPI's Xiaohongshu test of 2026-12-15, first round, from the keyword) at that day's public price of $0.02 a call: 1 page of search $0.02, the 3 notes' text $0.06, 8 pages of top-level comments $0.16, and a page of replies under each of 3 comments $0.06: 15 charged calls, $0.30 in all; a failed call is not charged. The search that chose the notes beforehand was another $0.02, not included. That is $2.52 per 1,000 usable comments, or about $6.52 per 1,000 counting only the 46 about the product.

DataXAPI's round of 2026-12-15 covers 3 Xiaohongshu notes: a small sample, for what commenters say and how they say it. It does not stand for market share, nor for the mix of comments overall. Only Xiaohongshu was tested here; another platform needs a round of its own before drawing anything from it.

| Excerpt | English | Theme | Where it sits | Sees it differently | Missing or left out |
| --- | --- | --- | --- | --- | --- |
| 能装下15.6英寸的电脑吗 | Can it fit a 15.6-inch laptop? | Laptop fit | Note 1 · top-level, comment 2 | — | Shows 6 replies; the sample got 5 |
| 能 | Yes. | Laptop fit | Note 1 · reply, comment 79 → 2 | Comment 81 (depends on the laptop) | — |
| 长度能放下但是宽度放不下 | Fits lengthwise but not in width [said of a 15.6-inch gaming laptop] | Laptop fit | Note 1 · reply, comment 81 → 2 | Comment 79 (depends on the laptop) | — |
| 质感真的超出预期 | The feel really beats expectations | Look and feel | Note 3 · top-level, comment 36 | Comment 65 | — |
| 太丑了吧... | Way too ugly... | Look and feel | Note 3 · top-level, comment 65 | Comment 36 | — |
| 拉链很容易坏 | The zip breaks easily | Build | Note 3 · top-level, comment 39 | — | — |
| 还是蛮实用的。就是雨伞都没地方放。 | Quite practical. Just nowhere to put an umbrella. | Pockets | Note 3 · top-level, comment 68 | — | — |
| 求链接 | Link, please | Link requests (grouped) | Note 1 · 17 top-level comments | — | Counted apart, not as feedback |
| 很好看 | Looks great | — | Note 3 · top-level, comment 111 | — | Unclear: the bag or the person |
| — | — | — | Note 2 · 44 comments (grouped) | — | None counted as product feedback: the creator, emoji, a place name and the like |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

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

## Read next

- [BettaFish has no data: how do I feed it public Xiaohongshu and Douyin data?](bettafish-data-source.md)
- [How do I add a Xiaohongshu or Douyin Skill to my AI?](xiaohongshu-douyin-skill.md)
- [How do I research products to sell on Xiaohongshu: what sells and what buyers say?](xiaohongshu-product-research.md)
- [How does QwenWork get Xiaohongshu, Douyin and WeChat data? Add one connector](qwenwork-social-media-data.md)
- [Which social media data MCP can an AI agent use? One that WorkBuddy, Doubao, QwenWork, Coze and Dify all take](social-media-data-mcp-for-ai-agents.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/product-reviews-chinese-social-media/
