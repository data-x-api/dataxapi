# Xiaohongshu trending notes: getting the viral notes by API

Call xiaohongshu.pgy.notes.trending for the trending notes of PGY's content square, 34 a call at $0.04, with no ID needed: 8 boards (Xiaohongshu hot, product seeding, e-commerce promotion, PGY sponsored and more), the whole board or one keyword's notes, over the last 3, 7, 14 or 30 days, each with reads, likes, saves, comments and the creator. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the trending notes of PGY's content square: eight boards such as Xiaohongshu hot, product seeding | [`xiaohongshu.pgy.notes.trending`](../apis/xiaohongshu/pgy/notes/trending.md) | $0.04 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |
| Get the hot topics Xiaohongshu suggests to creators: name and the platform's heat score | [`xiaohongshu.trends.list`](../apis/xiaohongshu/trends/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How do I choose the board and range?

Every parameter may be left out: by default the Xiaohongshu hot board, the last 7 days, image and video notes alike. A board holds its first 100 notes, so three pages reach the end.

| Parameter | Values |
| --- | --- |
| `board` | `hot`, `seeding` (product seeding), `shop_promo` (e-commerce promotion), `pgy` (PGY sponsored), `leads` (lead collection), `shop_hot` (e-commerce hot), `direct_seeding`, `app_promo` |
| `query` | Only the notes about these words, such as “coffee”, matched against a note's whole text, so a title need not hold them (of 34 notes for “coffee”, 15 had it in the title when we tried) |
| `window` | `3d`, `7d`, `14d`, `30d` |
| `type` | `image` or `video` only |

## What is it good for?

Topics and what works: the titles of the most read notes in your field over the last 7 days. Competitors' seeding: search a brand on the product seeding or PGY sponsored board. Creators: the creator ID of a note on a board goes straight to the PGY creator endpoints for rates and audience.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY trending notes, $0.04 a call
npx dataxapi call xiaohongshu.pgy.notes.trending

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Xiaohongshu PGY creator detail, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY trending notes: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.notes.trending --pages 5 --max-spend 0.2 --out result.json
```

## What comes back

What `xiaohongshu.pgy.notes.trending` returned, recorded on 2026-11-07. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 出差摸鱼，路上路过服装店，看到这个… | 7… | 7,175 | 2,836 | 1,966,848 | 2026-10-30 00:54 |
| 茶商早上醒来发现自己成大毒枭了… | 科… | 302,598 | 1,030 | 6,458,147 | 2026-10-30 04:07 |
| 遇到这种情况怎么啊！难得点到333的靓号…… | 盒… | 28,251 | 793 | 5,947,650 | 2026-10-27 10:39 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> look at the trending Xiaohongshu notes about camping over the last 7 days, sum up what their titles and covers share, and give me 10 topics

## Read next

- [How do I rank the hottest content for a keyword? Douyin and Xiaohongshu by likes, WeChat Channels by hottest (API)](keyword-viral-content-ranking-api.md)
- [Which creators has a competitor paid on Xiaohongshu? Working back from reported sponsored notes](xiaohongshu-competitor-sponsored-creators.md)
- [How do I collect hit topic ideas on Xiaohongshu in bulk?](xiaohongshu-hit-topic-ideas.md)
- [Which values do PGY's creator filters take for category, feature, persona and location? The full list](xiaohongshu-pgy-filter-values.md)
- [How do I check Xiaohongshu note search rankings in bulk?](xiaohongshu-search-rank-tracking.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-trending-notes-api/
