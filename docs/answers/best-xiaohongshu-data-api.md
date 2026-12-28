# Which Xiaohongshu data API? The official platform, third-party APIs or your own scraper

Xiaohongshu's open platform currently opens only basic user information; reading notes is listed as planned. So for public notes and comments there are two ways: scrape them yourself, or use a third-party API. DataXAPI has 30 Xiaohongshu endpoints on one key, with no account or cookie of yours. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get one Xiaohongshu note by ID or link: title, text, author, engagement counts, images | [`xiaohongshu.notes.get`](../apis/xiaohongshu/notes/get.md) | $0.02 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |
| Get a page of the notes a Xiaohongshu account posted, by user ID or profile link: title, text, engagement counts, images, whether pinned | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## The three ways

Checked against each one's own documentation on the date below.

| Way | What you get | What it takes |
| --- | --- | --- |
| The open platform | A user who authorised your app: nickname, avatar | An app, a review, the user's consent |
| Your own scraper | Whatever you can keep working | Accounts, signatures, proxies, and repairs when it breaks |
| A third-party API | Notes, comments, creators | A key, paid per call |

## What to check in a third-party API

Four things: whether it covers what you need beyond search (comments, creators, PGY), how it charges and whether the price is public before you pay, whether it needs your account, and whether it can be plugged into your AI.

DataXAPI's Xiaohongshu endpoints cover note search and detail, comments and replies, users and their notes, and PGY creators and keywords. Every price is public, and the charge is written in each response.

## Which third-party Xiaohongshu APIs list comments and PGY?

DataXAPI lists all three of note search, comments and PGY, with 14 PGY endpoints, the most of the seven services read on their own pages on 2026-11-20. RedFox marks its PGY endpoints offline and its note search T+1; SocialCrawl, SocQ and Xmedi list no PGY.

We make DataXAPI. Eight services across Douyin, Xiaohongshu and WeChat: [Best Chinese social media data APIs](../compare/best-chinese-social-media-data-apis.md).

| Service | Note search | Comments | PGY creators | How fresh, as it states |
| --- | --- | --- | --- | --- |
| **DataXAPI** | Yes | Yes, with replies | 14 endpoints | Read at the call; `meta.fetched_at` |
| Qovia | Yes | Yes, with replies | 12 endpoints | Not stated |
| SocQ | Yes | Yes, with replies | Not listed | Not stated |
| RedFox (红狐) | Yes | Top-level comments, in two steps | Marked offline | Marked T+1 |
| SocialCrawl | Yes | Yes | Not listed | Shared cache: searches about 2 minutes |
| Xmedi (极媒数据) | Yes | Yes, with replies | Not listed | Each answer carries `meta.observed_at` and `meta.basis`, saying whether it was fetched now or reused |
| Apify Store | Third-party Actors | Third-party Actors | Third-party Actors | Varies by Actor |

## Since then: the files of a note

Two endpoints give a note's files without watermark: `xiaohongshu.notes.media.get`, each picture of an image note at its largest size with its live photo video, and `xiaohongshu.videos.media.get`, each quality of a video note and its subtitle files. They are not among the endpoints counted above.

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

- [Xiaohongshu open platform: scopes](https://openaccount.xiaohongshu.com/docs/scope)
- [Xiaohongshu open platform: API reference](https://openaccount.xiaohongshu.com/docs/api-reference)
- Qovia API reference (read 2026-11-20)
- SocQ llms.txt (read 2026-12-08)
- RedFox Xiaohongshu documents (read 2026-11-20)
- SocialCrawl Xiaohongshu endpoints (read 2026-11-20)
- Xmedi Xiaohongshu catalog (read 2026-12-08)
- Apify Store search (read 2026-11-20)

## Read next

- [How do Claude Code, Cursor and Codex read Xiaohongshu without cookies?](claude-code-cursor-codex-read-xiaohongshu.md)
- [xiaohongshu-mcp keeps losing its login: is there a Xiaohongshu MCP that needs no login?](xiaohongshu-mcp-without-login.md)
- [How do I export Xiaohongshu (RedNote) data?](export-xiaohongshu-data.md)
- [How do I collect Xiaohongshu data? The official back ends, plugins, scrapers and data APIs](how-to-collect-xiaohongshu-data.md)
- [How do I connect Xiaohongshu data to Coze (扣子)?](xiaohongshu-coze.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/best-xiaohongshu-data-api/
