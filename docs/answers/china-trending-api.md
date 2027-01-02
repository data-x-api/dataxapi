# China trending API: Douyin, Weibo, Zhihu and Bilibili hot lists

One endpoint a platform, each returning the whole list: Weibo's 50 hot searches, Zhihu's hot list, Bilibili's hot searches and popular list, Douyin's hot search list, Kuaishou's hot list and Xiaohongshu's trending topics. Xiaohongshu offers creator inspiration only. Its search list (hot_search) is suspended because the content has not changed for an extended period. Calls cost $0.002 a call on Weibo, Zhihu, Bilibili, Douyin and Kuaishou; without code, the site's free hot list pages show the time of the last reading. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get Weibo's current hot search list, 50 terms, with rank, heat and label (new, hot and the like) | [`weibo.trends.list`](../apis/weibo/trends/list.md) | $0.002 a call |
| Get Zhihu's hot list: the questions on it, their rank, heat (approximate), answer and follower counts, when each was asked | [`zhihu.trends.list`](../apis/zhihu/trends/list.md) | $0.002 a call |
| Get Bilibili's current hot search terms, up to 50, with rank, heat and the words the list shows for each | [`bilibili.trends.list`](../apis/bilibili/trends/list.md) | $0.002 a call |
| Get a page of Bilibili's popular videos: title, description, uploader, views, likes, coins, saves, danmaku count, length, section | [`bilibili.videos.trending`](../apis/bilibili/videos/trending.md) | $0.002 a call |
| Get a Douyin hot list: hot searches, rising topics, topic ranking, top search terms or the music chart, with rank and heat | [`douyin.trends.list`](../apis/douyin/trends/list.md) | $0.002 a call |
| Get Kuaishou's hot list: 50 trending terms and whatever the platform pins above them, with rank and heat | [`kuaishou.trends.list`](../apis/kuaishou/trends/list.md) | $0.002 a call |
| Get the hot topics Xiaohongshu suggests to creators: name and the platform's heat score | [`xiaohongshu.trends.list`](../apis/xiaohongshu/trends/list.md) | $0.02 a call |
| Get the first 20 answers to a Zhihu question by ID or link, in Zhihu's own order: text, author, upvotes, comment and save counts | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which endpoint for each platform?

Most give rank and heat; Xiaohongshu trending topics have heat but no rank, and Bilibili's popular list gives videos with their view counts. Heat is the platform's own score and does not compare across platforms.

| List | Endpoint | Price |
| --- | --- | --- |
| Weibo hot searches | `weibo.trends.list` | $0.002 |
| Zhihu hot list | `zhihu.trends.list` | $0.002 |
| Bilibili hot searches, popular | `bilibili.trends.list`, `bilibili.videos.trending` | $0.002 |
| Douyin hot searches; `board` switches to rising, topics or music | `douyin.trends.list` | $0.002 |
| Kuaishou hot list | `kuaishou.trends.list` | $0.002 |
| Xiaohongshu creator inspiration | `xiaohongshu.trends.list` | $0.02 |
| Toutiao hot list | `toutiao.trends.list` | $0.03 |

## What does one real run return?

At 20:12 China time on 2026-12-23 we read six lists in one go: 51 rows from Douyin, 50 from Weibo, 30 from Zhihu, 50 from Bilibili, 51 from Kuaishou and 20 from Xiaohongshu, 252 rows for $0.03. We omitted the stale Xiaohongshu search results. A few rows of the run at 21:02:

| Platform | Rank | Title | Heat |
| --- | --- | --- | --- |
| Douyin | 2 | LPL联盟之夜 | 11,299,723 |
| Weibo | 7 | 微博时尚盛典红毯 | 496,001 |
| Bilibili | 1 | BLG全员当选年度最佳阵容 | 2,178,709 |
| Kuaishou | 5 | 2026这一年的你辛苦了 | 11,698,547 |

## What to watch when saving it?

Douyin and Kuaishou pin one entry that has no rank (`rank` is null), which is why each gave 51 rows. Keep the order returned and the platform's rank as two columns, and do not use the rank as a row number.

Each call reads the list as it is now, so to compare over time, start storing it today. For days already gone, see the site's free [daily hot-search archive](https://dataxapi.com/tools/hot-search/?ref=gh-answers).

## What does hourly cost?

Calls are prepaid with no subscription. The [status page](https://dataxapi.com/status/?ref=gh-answers) is public. The [terms](https://dataxapi.com/terms/?ref=gh-answers) offer no SLA credits. Five lists (Weibo, Zhihu, Bilibili, Douyin, Kuaishou) once an hour are 3,600 calls a month at $0.002, $7.20. Twice a day is $0.60. A failed call is not charged.

## After the list?

A list gives terms and heat. For the posts under each, search by the term, for example with `weibo.posts.search` or `douyin.videos.search`; a Zhihu list item's ID goes straight into `zhihu.questions.answers.list` for its answers.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Weibo hot search board, $0.002 a call
npx dataxapi call weibo.trends.list

# Zhihu hot list, $0.002 a call
npx dataxapi call zhihu.trends.list

# Bilibili hot searches, $0.002 a call
npx dataxapi call bilibili.trends.list
```

## What comes back

What `bilibili.videos.trending` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Views | Posted (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| 跟着AI教学能否实现薯条自… | 蚊… | 42,209 | 586 | 1,059 | 536,856 | 2026-10-12 03:00 |
| 【A2O】A2O LITE 'NEON' Official Vi… | A… | 31,751 | 5,340 | 8,816 | 344,011 | 2026-10-12 12:30 |
| deepseek 翻唱《人是猫》真完整版，大肥鱼觉得人和猫一样可… | 星… | 81,122 | 1,741 | 5,204 | 539,071 | 2026-10-11 14:17 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-06.

- [Weibo hot search list](https://s.weibo.com/top/summary)
- [Bilibili popular list](https://www.bilibili.com/v/popular/all)
- [Douyin hot spots](https://douhot.douyin.com/)

## Read next

- [China social data MCP for Claude and Cursor: Xiaohongshu, Douyin, WeChat](china-social-data-mcp.md)
- [Zhihu MCP server for Claude and Cursor](zhihu-mcp.md)
- [Bilibili MCP server for Claude and Cursor](bilibili-mcp.md)
- [Bilibili API: videos, comments and uploader data](bilibili-data-apis.md)
- [Chinese social media marketing data tools: official tools and APIs](chinese-social-media-marketing-data-tools.md)
- Every platform in one table: [Trending topics and keyword index APIs: hot lists of Weibo, Douyin, Zhihu, Bilibili, X and more](../data-types/trends.md)

---

Prices as of 2027-01-02. The same page on the site: https://dataxapi.com/answers/china-trending-api/
