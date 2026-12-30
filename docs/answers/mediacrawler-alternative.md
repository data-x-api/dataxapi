# MediaCrawler gets blocked on Xiaohongshu with status 461: what do I switch to?

461 is what Xiaohongshu returns when it stops a request; MediaCrawler's author says it generally means you were blocked, so a newer version may not fix it. To run on a schedule or inside a product, switch to a data API: no account, cookie or proxy, at $0.02 a page of search. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get a page of replies to a Xiaohongshu comment, by the comment's ID and its note's ID: text, replier, likes, time posted | [`xiaohongshu.comments.replies.list`](../apis/xiaohongshu/comments/replies/list.md) | $0.02 a call |
| Get a Xiaohongshu account by user ID or profile link: name, handle, bio, follower, following and note counts, verification | [`xiaohongshu.users.get`](../apis/xiaohongshu/users/get.md) | $0.02 a call |
| Get a page of the notes a Xiaohongshu account posted, by user ID or profile link: title, text, engagement counts, images, whether pinned | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What each one takes

They suit different jobs. MediaCrawler's own licence limits it to learning and research.

| Compare | MediaCrawler | A data API (DataXAPI) |
| --- | --- | --- |
| Account | Your own: scan to log in, and it reuses the browser's login | None of yours: one key |
| To run it | Python and a browser on your machine | An HTTP call, or MCP in an AI client |
| When a request is stopped | It is yours to look into | You get an error; a failed call is not charged |
| Cost | Your accounts, proxies and time | Per call, from your balance |
| Commercial use | Needs the copyright owner's written consent, under its licence | Allowed for lawful uses you have the rights for, under our acceptable use policy |

## What it comes to

A page of search usually holds 20 notes, with their text and numbers, so most jobs do not need a call per note.

| Job | Calls | Comes to |
| --- | --- | --- |
| 5 keywords, 5 pages each: about 500 notes | 25 at $0.02 | $0.50 |
| The first page of comments on 100 notes | 100 at $0.02 | $2 |
| 30 keywords, one page each, every day for a month | 900 at $0.02 | $18 |

## What our own runs look like

From November 27 to December 23, 2026 we ran the same kind of job ourselves on Xiaohongshu: 2,199 search calls for more than 1,100 different terms brought back 37,551 notes. Half of the pages held 19 or more notes, and half of the calls answered within about 5 seconds.

Then come the details: 650 calls for single notes and 267 pages of comments, a full page of which holds 15. We used no Xiaohongshu account in any of it. For research we mostly search by relevance, then sort by the most comments to find notes that started a discussion.

## Which endpoint does what it did

Keyword search is `xiaohongshu.notes.search`. A given note is `xiaohongshu.notes.get`. Comments and second-level comments are `xiaohongshu.notes.comments.list` and `xiaohongshu.comments.replies.list`. A creator's page is `xiaohongshu.users.get` and `xiaohongshu.users.notes.list`.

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

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- MediaCrawler's README
- MediaCrawler's licence
- MediaCrawler issue 284: what 461 is
- MediaCrawler issue 757: status 461 on search

## Read next

- [Which Xiaohongshu data API? The official platform, third-party APIs or your own scraper](best-xiaohongshu-data-api.md)
- [How do Claude Code, Cursor and Codex read Xiaohongshu without cookies?](claude-code-cursor-codex-read-xiaohongshu.md)
- [How do I spot complaints about my brand on Xiaohongshu at low cost?](spot-xiaohongshu-brand-complaints.md)
- [xiaohongshu-mcp keeps losing its login: is there a Xiaohongshu MCP that needs no login?](xiaohongshu-mcp-without-login.md)
- [My Xiaohongshu scraper keeps getting blocked: what does keeping it up cost against paying per call?](xiaohongshu-scraper-blocked-cost.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/mediacrawler-alternative/
