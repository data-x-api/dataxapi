# How do I look up a Xiaohongshu keyword's search index? Can it be done in bulk?

2 places: by hand, one at a time, on Xiaohongshu PGY's (蒲公英) site; in bulk with DataXAPI's xiaohongshu.pgy.keywords.history, $0.04 a keyword, for its search index by day over about the last three months, with each day's related notes, impressions, reads and interactions. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a keyword's day-by-day search index on Xiaohongshu over about the last three months, from the platform's creator marketplace | [`xiaohongshu.pgy.keywords.history`](../apis/xiaohongshu/pgy/keywords/history.md) | $0.04 a call |
| Get what people search on Xiaohongshu before and after a keyword, from the platform's creator marketplace, each with its place by relevance | [`xiaohongshu.pgy.keywords.related`](../apis/xiaohongshu/pgy/keywords/related.md) | $0.04 a call |
| Get the suggestions Xiaohongshu's search box lists as a keyword is typed into it (autocomplete), in the order it lists them | [`xiaohongshu.keywords.related`](../apis/xiaohongshu/keywords/related.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What is the search index?

A heat score the platform works out, not a count of searches. Compare it only across days for one word, or across words on Xiaohongshu, never with the Douyin or WeChat index. The platform sets the period, about the last three months, which cannot be chosen; days are in China time.

## Which endpoint, in bulk?

Trends for 20 candidate words: 20 × $0.04, $0.80. A failed call is not charged.

| You want | Endpoint | Price |
| --- | --- | --- |
| A word's search index each day for three months, with related notes, impressions, reads, interactions | `xiaohongshu.pgy.keywords.history` | $0.04 a word |
| What people search before and after it, each with its index | `xiaohongshu.pgy.keywords.related` | $0.04 for about 98 words |
| The search box's suggestions, without an index | `xiaohongshu.keywords.related` | $0.02 for about 10 |
| The notes that come first for it | `xiaohongshu.notes.search` | $0.02 for about 20 |

## What is it for?

Topics: pick words whose index is rising while related notes are still few. Before a campaign: set candidate words side by side to see which is hotter and when each starts to rise. More words: the related words often hold long-tail ones you had not thought of. For Douyin as well, `douyin.index.keywords.history` takes up to 5 words for $0.006; compare each platform only with itself.

Once connected, say “look up ‘sunscreen’, ‘sunscreen spray’ and ‘mineral sunscreen’ on Xiaohongshu for the last three months, as a line chart, then each word's top 10 related words”.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY keyword search index, $0.04 a call
npx dataxapi call xiaohongshu.pgy.keywords.history 'keyword=面膜'

# Xiaohongshu PGY related keywords, $0.04 a call
npx dataxapi call xiaohongshu.pgy.keywords.related 'keyword=面膜'

# Xiaohongshu search suggestions, $0.02 a call
npx dataxapi call xiaohongshu.keywords.related 'keyword=露营'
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

- [Xiaohongshu PGY](https://pgy.xiaohongshu.com/)

## Read next

- [How do I check a keyword's heat on Douyin and Xiaohongshu before advertising?](douyin-xiaohongshu-keyword-heat.md)
- [Chinese social media alternative data for investment research](chinese-social-media-alternative-data.md)
- [How do I collect hit topic ideas on Xiaohongshu in bulk?](xiaohongshu-hit-topic-ideas.md)
- [Douyin and Xiaohongshu search box suggestions (autocomplete) by API, in bulk](douyin-xiaohongshu-search-suggestions-api.md)
- [Chinese social media marketing data tools: official tools and APIs](chinese-social-media-marketing-data-tools.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-keyword-search-index/
