# How do I export Xiaohongshu (RedNote) data?

Take it page by page with DataXAPI's Xiaohongshu endpoints: note search and details, a creator's notes, comments and replies, and PGY creator data all come back in one JSON shape. Without code, the command line writes results to a file, and Skills turn comments and keyword searches straight into a CSV table. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get a page of the notes a Xiaohongshu account posted, by user ID or profile link: title, text, engagement counts, images, whether pinned | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What you can export

Notes found by keyword, a note's whole text, hashtags and images, a creator's notes, the comments and replies under a note, Xiaohongshu's trending list, PGY creators' rates, performance and audiences, and products with their reviews. All of it is publicly visible data; you never sign in to Xiaohongshu.

## Three ways to export

**In code**: each call returns one page, with the list in `data.items`; pass `page.next_cursor` back as `cursor` for the next page, within the hour the cursor is good for. Every page is a call charged on its own.

**On the command line**: `dataxapi call` with `--pages` walks several pages, `--max-spend` caps the cost, and `--out` writes the result to a JSON file. **With a Skill**: `dataxapi run comments` takes a note's comments and `dataxapi run mentions` searches a page of notes by keyword; `--out` writes either as a CSV.

## Before you export

The text in search results is the excerpt on the card, not the whole note: get the whole text from the note endpoint by ID. A note ID is 24 hexadecimal characters; the note endpoint also takes the note's web link, the share text the app copies and xhslink.com short links.

Search results come with each note's text, author and counts.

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

## Read next

- [How do I collect Xiaohongshu data? The official back ends, plugins, scrapers and data APIs](how-to-collect-xiaohongshu-data.md)
- [Which Xiaohongshu data API? The official platform, third-party APIs or your own scraper](best-xiaohongshu-data-api.md)
- [Can ChatGPT read Xiaohongshu (RedNote)?](can-chatgpt-read-xiaohongshu.md)
- [How do Claude Code, Cursor and Codex read Xiaohongshu without cookies?](claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp keeps losing its login: is there a Xiaohongshu MCP that needs no login?](xiaohongshu-mcp-without-login.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/export-xiaohongshu-data/
