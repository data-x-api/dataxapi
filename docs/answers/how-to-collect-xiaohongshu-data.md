# How do I collect Xiaohongshu data? The official back ends, plugins, scrapers and data APIs

5 ways, depending on whose data you want and how much: your own account's numbers are in Xiaohongshu's creator platform, and a campaign's sponsored notes in PGY (蒲公英); for other people's public notes, comments and creators, copy a few dozen by hand or with a plugin, and for many, or on a schedule, write a scraper or use a data API. With DataXAPI a note search is $0.02 (about 20 notes a page), with no Xiaohongshu account of yours. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of the notes a Xiaohongshu account posted, by user ID or profile link: title, text, engagement counts, images, whether pinned | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each way get?

Xiaohongshu's open platform currently opens only an authorising user's basic information, not notes or comments, so it is not below.

| Way | What you get | What it takes | For |
| --- | --- | --- | --- |
| The creator platform | Your own notes' impressions, reads, interactions and new followers | Your own account | Reviewing your own account |
| PGY (蒲公英) | Sponsored notes' results, creators' rates and audiences | A brand or agency account | Brands' campaigns |
| By hand, or a browser plugin | What the page shows: title, text, likes, saves, comments | Your own account, page by page | A few dozen |
| Your own scraper | Whatever you can keep working | Accounts, signatures, proxies; errors such as 461 and 300011, and repairs when the site changes | A developer and much data |
| A data API (DataXAPI) | Notes, comments, creators and PGY data, in one shape | A key, paid per call | Much data, on a schedule, or for an AI |

## What does an API get, at what price?

For 1,000 notes: 50 pages of search come to $1.00, and the whole text of each to $20.00 more. A failed call is not charged, and each response says what it cost.

| You want | Endpoint | Price |
| --- | --- | --- |
| Notes for a keyword, newest, most liked, most commented or most saved first | `xiaohongshu.notes.search` | $0.02 for about 20 |
| All of a creator's notes | `xiaohongshu.users.notes.list` | $0.02 for about 20; 500 notes about $0.50 |
| A note's whole text and numbers | `xiaohongshu.notes.get` | $0.02 a note |
| A note's comments | `xiaohongshu.notes.comments.list` | $0.02 for about 10 |
| PGY creators' rates and median reads and interactions | `xiaohongshu.pgy.creators.search` | $0.04 a call |

## And without code?

Once connected, say “search ‘camping gear’ for the 100 most-liked notes of the past week, as a table: title, author, likes, saves, comments, link”. Feishu Base, Coze, Dify and n8n can be connected too.

## What to watch

Collect only what is public. Copying by hand, a plugin and a scraper all sign in with your own Xiaohongshu account, and going fast or taking much gets it limited, at worst banned; a data API uses no account of yours. Being able to read something is not a right to republish it: keep to the law and the author's rights, and take more care where personal information is in it.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu user notes, $0.02 a call
npx dataxapi call xiaohongshu.users.notes.list 'id=63bed214000000002702b862'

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

What this page says of other services is from their own pages and documents, read on 2026-11-15.

- [Xiaohongshu creator platform](https://creator.xiaohongshu.com/)
- [Xiaohongshu PGY](https://pgy.xiaohongshu.com/)
- [Xiaohongshu open platform: scopes](https://openaccount.xiaohongshu.com/docs/scope)

## Read next

- [How do I export Xiaohongshu (RedNote) data?](export-xiaohongshu-data.md)
- [Which Xiaohongshu data API? The official platform, third-party APIs or your own scraper](best-xiaohongshu-data-api.md)
- [Can ChatGPT read Xiaohongshu (RedNote)?](can-chatgpt-read-xiaohongshu.md)
- [How do Claude Code, Cursor and Codex read Xiaohongshu without cookies?](claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp keeps losing its login: is there a Xiaohongshu MCP that needs no login?](xiaohongshu-mcp-without-login.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/how-to-collect-xiaohongshu-data/
