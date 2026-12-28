# How do I pull Douyin's hot-topic data by program?

3 endpoints at $0.002 a call: douyin.trends.list for hot searches and rising topics, douyin.index.trends.list for the live and fastest-rising topics of Douyin's index tool, and douyin.videos.trending for the last day's video boards. One page of all 11 boards once an hour comes to $15.84 a month. To look by hand, 热点宝's address is douhot.douyin.com, which asks you to scan in with a Douyin account. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a Douyin hot list: hot searches, rising topics, topic ranking, top search terms or the music chart, with rank and heat | [`douyin.trends.list`](../apis/douyin/trends/list.md) | $0.002 a call |
| Get the live topic board or the fastest-rising topic board of Douyin's index tool, about 30 entries each: place, name, topic index | [`douyin.index.trends.list`](../apis/douyin/index/trends/list.md) | $0.002 a call |
| Get a Douyin video board for the last day: breakouts from small accounts, highest like rate, highest completion rate or highest follow rate | [`douyin.videos.trending`](../apis/douyin/videos/trending.md) | $0.002 a call |
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Looking by hand, or keeping a table

Opening douhot.douyin.com on 2026-11-04 led to a page asking you to scan in with a Douyin account, and that page names the service 生活服务热点中心 (a hot-topic centre for local services). We did not log in, so what is inside is not described here. The endpoints below are for a table kept on a schedule, with one key and no Douyin account of yours.

## Which board gives what

`board` picks the list. Each `heat` is the platform's own score, not a count of searches.

| Endpoint | `board` | What comes back |
| --- | --- | --- |
| `douyin.trends.list` | `hot_search` | About 50 at once, with name, rank and heat. `view=full` adds `ext.videos` and `ext.views` |
| `douyin.trends.list` | `rising`, `topics` | 10 a page, charged by the page, with name, rank and heat. `view=full` adds `ext.videos`, and `ext.views` on `topics` |
| `douyin.trends.list` | `searches` | 10 top search terms a page, with heat, without rank |
| `douyin.trends.list` | `music` | The music chart, without rank; `view=full` adds `ext.artist` |
| `douyin.index.trends.list` | `topics`, `rising` | About 30 with name, rank and topic index. `view=full` adds `ext.views`, `ext.videos` and `ext.category` |
| `douyin.videos.trending` | `low_fan`, `high_like`, `high_completion`, `high_follow` | About 9 videos a page: text, link, author's name and followers, plays, likes. `view=full` adds `ext.new_followers`, `ext.like_rate` and `ext.follow_rate` |

## Keeping a history

Each answer is the board as it stands, refreshed every 10 minutes, and `meta.fetched_at` says when it was taken. Asking more often gives the same reading. To see what is climbing, store each reading with its time and compare places.

In one go, `dataxapi run trends platforms=douyin,weibo,bilibili --out trends.csv` writes each platform's default board to one table: 3 calls, $0.006. To check whether a word on a board has lasted, `douyin.index.keywords.history` reads its daily index, at $0.006.

| A month | Calls | Comes to |
| --- | --- | --- |
| Hot searches, once an hour | 720 × $0.002 | $1.44 |
| Hot searches, rising topics and the index tool's rising topics, once an hour | 2,160 × $0.002 | $4.32 |
| All 11 boards, once an hour | 7,920 × $0.002 | $15.84 |
| All 11 boards, once a day | 330 × $0.002 | $0.66 |

## From a board to ideas

With an AI that has DataXAPI connected: “Read Douyin's hot searches and rising topics, drop what has nothing to do with skin care, and give me 3 angles for each that is left.” That is 2 calls: $0.004. The topics come as words: to see the videos, search a word with `douyin.videos.search`, at $0.02.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin hot search board, $0.002 a call
npx dataxapi call douyin.trends.list

# Douyin trend-index live hot topics, $0.002 a call
npx dataxapi call douyin.index.trends.list

# Douyin trending videos, $0.002 a call
npx dataxapi call douyin.videos.trending

# Douyin hot search board: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.trends.list --pages 5 --max-spend 0.01 --out result.json
```

## What comes back

What `douyin.videos.trending` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Views | Posted (UTC) |
| --- | --- | --- | --- | --- |
| 对抗路选手… | 小… | 3,791,034 | 107,542,051 | 2026-10-10 12:20 |
| 谁的小时候还没有个八音盒的生日礼物了 八音盒pro plus m… | 大… | 1,133,508 | 27,009,178 | 2026-10-05 10:09 |
| 日常“挂壁” 不是在八卦 就是在八卦的… | 牛… | 1,962,890 | 36,065,853 | 2026-10-08 13:39 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [douhot.douyin.com (it leads to Douyin's log-in page)](https://douhot.douyin.com/)

## Read next

- [Is the Douyin search index a number of searches?](douyin-search-index-vs-search-count.md)
- [Douyin API for developers: third-party Douyin data APIs and what they return](douyin-third-party-data-apis.md)
- [How do I export Douyin data?](export-douyin-data.md)
- [How do I find Douyin videos that took off from small accounts, and can I pull them in bulk?](douyin-low-fan-viral-videos.md)
- [Douyin MCP server for Claude and Cursor](douyin-mcp.md)
- Every platform in one table: [Trending topics and keyword index APIs: hot lists of Weibo, Douyin, Zhihu, Bilibili, X and more](../data-types/trends.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-hot-topics-by-program/
