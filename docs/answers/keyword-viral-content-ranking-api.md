# How do I rank the hottest content for a keyword? Douyin and Xiaohongshu by likes, WeChat Channels by hottest (API)

1 search a page: Douyin's douyin.videos.search with sort=popular ranks by likes ($0.02), Xiaohongshu's xiaohongshu.notes.search by most liked, commented or saved ($0.02), WeChat Channels' wechat_channels.videos.search by hottest ($0.02), each narrowed to a day, a week or half a year. DataXAPI reads Xiaohongshu (RedNote) with 30+ endpoints, from $0.02 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of WeChat Channels videos for search terms through WeChat Search, by relevance, newest or hottest, filtered by time posted | [`wechat_channels.videos.search`](../apis/wechat_channels/videos/search.md) | $0.02 a call |
| Get the trending notes of PGY's content square: eight boards such as Xiaohongshu hot, product seeding | [`xiaohongshu.pgy.notes.trending`](../apis/xiaohongshu/pgy/notes/trending.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which parameters?

Douyin does not serve `popular` with `day` (most liked within a day) itself: that page is fetched in the default order within a day and only that page is put in order of likes, not a ranking of the whole day on the platform; `popular` with `week` or `half_year` is the platform's own most-liked order. Hottest first within a period keeps failing for some words: drop `published_within`, or sort by `relevance`.

For a chart with reads, Xiaohongshu PGY's content square, `xiaohongshu.pgy.notes.trending`, lists the hottest notes for a word over 3, 7, 14 or 30 days, each with reads, likes, saves, comments and the creator's followers, at $0.04 a page.

| Endpoint | Order `sort` | Period `published_within` |
| --- | --- | --- |
| `douyin.videos.search` | `popular` most liked, `latest` newest | `day`, `week`, `half_year` |
| `xiaohongshu.notes.search` | `popular` most liked, `most_comments`, `most_favorites` | `day`, `week`, `half_year`; `type` `video` or `image` only |
| `wechat_channels.videos.search` | `popular` hottest, `latest` newest | `day`, `week`, `half_year` |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# WeChat Channels video search, $0.02 a call
npx dataxapi call wechat_channels.videos.search 'query=露营装备推荐'

# Douyin video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `douyin.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 露营猝不及防遇上大暴雨，全员挤在一顶帐篷里避雨。外面狂风大雨，帐… | 大… | 96,505 | 2,219 | 60,467 | 2026-09-11 01:32 |
| 沉浸式床车电车雪地露营⛺️零下60度精致女生户外蒸… | 玛… | 148,755 | 6,201 | 51,879 | 2026-01-17 12:01 |
| 沉浸式露营车解压生活，改装车雨中露营，户外暴雨宿营… | 林… | 435 | 15 | 49 | 2026-09-12 12:55 |

## Have your AI do it

Connect DataXAPI to your assistant once: [what to fill in, for Claude, ChatGPT, Cursor, Codex, Dify, n8n and others](../integrations/README.md). Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> search ‘portable coffee machine’, take the 20 most-liked from Douyin and from Xiaohongshu this week, one table ranked by likes

## Read next

- [Is DataXAPI the same as Alibaba's DataX?](dataxapi-is-not-datax.md)
- [Can DeepSeek get Douyin, Xiaohongshu and WeChat data? Two ways to have it call the endpoints](deepseek-social-media-data.md)
- [Can Doubao get Douyin, Xiaohongshu and WeChat data? Add a custom plugin in its desktop app](doubao-social-media-data.md)
- [Is DataXAPI legit and reliable? What you can check yourself](is-dataxapi-reliable.md)
- [Will using a data API get my Xiaohongshu or Douyin account banned?](will-data-api-get-my-account-banned.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-26. The same page on the site: https://dataxapi.com/answers/keyword-viral-content-ranking-api/
