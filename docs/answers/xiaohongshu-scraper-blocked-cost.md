# My Xiaohongshu scraper keeps getting blocked: what does keeping it up cost against paying per call?

30 keywords searched once a day come to $18 a month at $0.02 a page, with no account, cookie or proxy of yours. A scraper of your own has no fee per call: what it costs is accounts, proxies, a server and the hours of repair each time it is blocked. Add those up for a month and divide by the price, and you have the number of calls where the two meet. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Get a Xiaohongshu account by user ID or profile link: name, handle, bio, follower, following and note counts, verification | [`xiaohongshu.users.get`](../apis/xiaohongshu/users/get.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What each side pays for

Most of a scraper's cost is not on any invoice, which is why it is easy to count as free.

| Item | Your own scraper | Per call |
| --- | --- | --- |
| Accounts | Yours, and a blocked one has to be replaced | None of yours: one key |
| Proxies and a server | Yours to buy and run | None |
| Hours of repair | Yours, each time a request is stopped or the site changes | None: you get an error, and a failed call is not charged |
| Fee per call | None | $0.02 a page of search |
| What you can get | Whatever you write the code for | What the endpoint gives: no read counts on Xiaohongshu, for example |

## Work out your own figure

A month of your own scraper = hours of upkeep × what an hour costs you + accounts + proxies + the server. Divide that by the price of a call.

An example with made-up inputs, to be replaced by yours: 10 hours of upkeep a month at $30 an hour is $300, before accounts and proxies. At $0.02 a page, $300 is 15,000 pages, about 300,000 notes.

Calling less than that a month, paying per call costs less. If the job has a deadline, count what a lost day costs you too.

## What a month comes to per call

A page of search usually holds 20 notes with their numbers, so most jobs do not need a call per note. On the command line: `dataxapi call xiaohongshu.notes.search query=咖啡 sort=latest --pages 5 --max-spend 0.1 --out notes.json`.

| Job | Calls | Comes to |
| --- | --- | --- |
| 10 keywords, one page a day | 300 × $0.02 | $6 |
| 30 keywords, one page a day | 900 × $0.02 | $18 |
| The first page of comments under 300 notes | 300 × $0.02 | $6 |
| The whole text of 100 notes | 100 × $0.02 | $2 |

## Stay or switch

Keep your own if you want a few hundred notes once, for study; if you need something the endpoints do not give; or if someone already keeps it running with little effort. Switch if it runs on a schedule, sits inside a product, or someone is waiting on the results.

Before switching, know what search leaves out: `text` is the result card's excerpt, and there are no read counts or follower counts. `xiaohongshu.notes.get` has the whole text and `xiaohongshu.users.get` the followers, at $0.02 a call. It reads public data only and cannot post. How to keep a scraper from being blocked is not something this page covers.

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

## Read next

- [How do I connect Xiaohongshu data to Coze (扣子)?](xiaohongshu-coze.md)
- [How do I connect Xiaohongshu data to Dify? (MCP)](xiaohongshu-dify.md)
- [xiaohongshu-mcp says 300011 Account abnormal, or redirects to rednote abroad: what now?](xiaohongshu-mcp-300011.md)
- [How do I get Xiaohongshu data into n8n?](xiaohongshu-n8n.md)
- [Can Xiaohongshu's open platform read notes and comments?](xiaohongshu-open-platform-api.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-scraper-blocked-cost/
