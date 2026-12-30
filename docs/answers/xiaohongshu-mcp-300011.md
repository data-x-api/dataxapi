# xiaohongshu-mcp says 300011 Account abnormal, or redirects to rednote abroad: what now?

300011 Account abnormal came with a warning about third-party tools and scripts, one user of xiaohongshu-mcp reported in October 2026; since 2026-11-03, a logged-out request from abroad to a note page goes to rednote.com. To read public data without your account, DataXAPI takes a key and no cookie, from $0.02 a call. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What people have reported

Both come from the project's public issues, and neither has been confirmed by Xiaohongshu.

| What you see | What was reported | When |
| --- | --- | --- |
| 300011 Account abnormal | After logging in, a warning about third-party tools and scripts, and calls answered with this code | 2026-10-21 |
| A jump to www.rednote.com | From an IP abroad, logged out: explore, note and profile pages answer 302; the search page and the login page do not | 2026-11-03 |

## If you only need to read

An account that was warned is a matter for Xiaohongshu's own support. Reading public notes does not need that account: DataXAPI reads them on a key, so nothing logs in as you, and the server you call from does not matter.

Paste this to your agent: “Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call.” 20 notes in full cost 20 calls at $0.02: $0.40. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu note detail, $0.02 a call
npx dataxapi call xiaohongshu.notes.get 'id=6ac76250000000000a021233'

# Xiaohongshu note comments, $0.02 a call
npx dataxapi call xiaohongshu.notes.comments.list 'id=6a9c5884000000002b002d95'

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

What this page says of other services is from their own pages and documents, read on 2026-11-06.

- xiaohongshu-mcp issue 877
- xiaohongshu-mcp pull request 906

## Read next

- [How do I connect Xiaohongshu data to Coze (扣子)?](xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](xiaohongshu-dify.md)
- [How do I get Xiaohongshu data into n8n?](xiaohongshu-n8n.md)
- [Can Xiaohongshu's open platform read notes and comments?](xiaohongshu-open-platform-api.md)
- [How to find the Xiaohongshu notes of the last week with the most comments or saves, videos or image notes alone](xiaohongshu-search-most-comments-favorites.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-mcp-300011/
