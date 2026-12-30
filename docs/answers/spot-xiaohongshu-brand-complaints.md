# How do I spot complaints about my brand on Xiaohongshu at low cost?

1 brand comes to about $0.32 a day, $9.60 a month: search xiaohongshu.notes.search for your name with words like 避雷 and 差评, newest first, read the comments under the new notes with xiaohongshu.notes.comments.list, and let your AI pick out the complaints. Each call is $0.02. It reads public data only. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get a page of replies to a Xiaohongshu comment, by the comment's ID and its note's ID: text, replier, likes, time posted | [`xiaohongshu.comments.replies.list`](../apis/xiaohongshu/comments/replies/list.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which words to search

People rarely write “complaint”; they write what happened. Put your brand or product name in front of each, and change the list to fit your trade. Call with `sort=latest`, and keep the note IDs you have seen, so each day you read only what is new.

| Kind | Words to add |
| --- | --- |
| General | 避雷, 踩雷, 差评, 翻车, 别买 |
| After the sale | 退货, 售后, 客服, 假货 |
| Skin care and food | 过敏, 烂脸, 拉肚子, 变质 |

## A daily round

1. Search 6 word pairs: 6 × $0.02, $0.12. A page is about 20 notes, with title, text, author, likes, saves, comments, shares and a link.

2. Read comments under the 10 that matter, new ones or your own recent notes: 10 × $0.02, $0.20. About 10 comments a page, newest first. Replies are a separate call, `xiaohongshu.comments.replies.list`, at $0.02.

3. Sort. Say to your AI: “Keep only what is really about this brand. Group it by product, delivery or service, and order it by likes. For each, give the link and a line in the person's own words, without names.” Send what is left to the group that handles it.

4. Follow a note that is growing: `xiaohongshu.notes.get` reads its counts again, at $0.02, to see whether it is still spreading.

## What to do next

Treat it as a cheap early signal. What you do next is yours: fix the product, fix how service handles it, answer in public.

The same round on other platforms goes through the `brand-mentions` Skill, which takes a brand word across the platforms you name.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

# Xiaohongshu comment replies, $0.02 a call
npx dataxapi call xiaohongshu.comments.replies.list 'id=6a9c5c160000000015022a5c' 'post_id=6a9c5884000000002b002d95'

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

- [How do I export Xiaohongshu comments in bulk to find what users complain about?](export-xiaohongshu-comments-pain-points.md)
- [How do I connect Xiaohongshu data to Coze (扣子)?](xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](xiaohongshu-dify.md)
- [xiaohongshu-mcp says 300011 Account abnormal, or redirects to rednote abroad: what now?](xiaohongshu-mcp-300011.md)
- [How do I get Xiaohongshu data into n8n?](xiaohongshu-n8n.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/spot-xiaohongshu-brand-complaints/
