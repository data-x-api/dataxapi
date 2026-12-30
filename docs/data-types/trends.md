# Trending topics and keyword index APIs: hot lists of Weibo, Douyin, Zhihu, Bilibili, X and more

Read a platform's hot list as it is now, or a keyword's heat day by day: DataXAPI has 26 such endpoints on 10 platforms, from $0.002 a call. One key for all of them, no login to any platform, errors are not charged, and a new account has a free trial with no card. People use them to build a hot-topic table over several platforms, pick topics, and see whether a keyword is rising.

## All endpoints and prices

| Platform | Endpoint | ID | Price |
|---|---|---|---|
| Douyin | [Douyin trend-index brand trends](../apis/douyin/index/brands/history.md) | `douyin.index.brands.history` | $0.002 a call |
| Douyin | [Douyin trend-index brand comparison](../apis/douyin/index/brands/metrics.md) | `douyin.index.brands.metrics` | $0.002 a call |
| Douyin | [Douyin trend-index creator top videos](../apis/douyin/index/creators/videos/list.md) | `douyin.index.creators.videos.list` | $0.002 a call |
| Douyin | [Douyin trend-index creator follower profile](../apis/douyin/index/creators/audience/get.md) | `douyin.index.creators.audience.get` | $0.002 a call |
| Douyin | [Douyin trend-index creator core metrics](../apis/douyin/index/creators/metrics.md) | `douyin.index.creators.metrics` | $0.002 a call |
| Douyin | [Douyin trend-index keyword audience](../apis/douyin/index/keywords/audience/get.md) | `douyin.index.keywords.audience.get` | $0.002 a call |
| Douyin | [Douyin trend-index keyword trends](../apis/douyin/index/keywords/history.md) | `douyin.index.keywords.history` | $0.006 a call |
| Douyin | [Douyin trend-index related keywords](../apis/douyin/index/keywords/related.md) | `douyin.index.keywords.related` | $0.002 a call |
| Douyin | [Douyin trend-index live hot topics](../apis/douyin/index/trends/list.md) | `douyin.index.trends.list` | $0.002 a call |
| Douyin | [Douyin trend-index keyword hot videos](../apis/douyin/index/videos/search.md) | `douyin.index.videos.search` | $0.002 a call |
| Douyin | [Douyin hot search board](../apis/douyin/trends/list.md) | `douyin.trends.list` | $0.002 a call |
| Douyin | [Douyin trending videos](../apis/douyin/videos/trending.md) | `douyin.videos.trending` | $0.002 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY keyword search index](../apis/xiaohongshu/pgy/keywords/history.md) | `xiaohongshu.pgy.keywords.history` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY related keywords](../apis/xiaohongshu/pgy/keywords/related.md) | `xiaohongshu.pgy.keywords.related` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu trends](../apis/xiaohongshu/trends/list.md) | `xiaohongshu.trends.list` | $0.02 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY keyword overview](../apis/xiaohongshu/pgy/keywords/metrics.md) | `xiaohongshu.pgy.keywords.metrics` | $0.045 a call |
| Bilibili | [Bilibili hot searches](../apis/bilibili/trends/list.md) | `bilibili.trends.list` | $0.002 a call |
| Bilibili | [Bilibili popular videos](../apis/bilibili/videos/trending.md) | `bilibili.videos.trending` | $0.002 a call |
| Reddit | [Reddit popular posts](../apis/reddit/posts/trending.md) | `reddit.posts.trending` | $0.002 a call |
| Reddit | [Reddit trending searches](../apis/reddit/trends/list.md) | `reddit.trends.list` | $0.002 a call |
| Kuaishou | [Kuaishou hot list](../apis/kuaishou/trends/list.md) | `kuaishou.trends.list` | $0.002 a call |
| Weibo | [Weibo hot search board](../apis/weibo/trends/list.md) | `weibo.trends.list` | $0.002 a call |
| X (Twitter) | [X trends](../apis/x/trends/list.md) | `x.trends.list` | $0.009 a call |
| WeChat Official Accounts | [WeChat Official Account low-follower viral articles](../apis/wechat_mp/articles/trending.md) | `wechat_mp.articles.trending` | $0.06 a call |
| WeChat Search | [WeChat Index](../apis/wechat/index/keywords/history.md) | `wechat.index.keywords.history` | $0.1 a call |
| Zhihu | [Zhihu hot list](../apis/zhihu/trends/list.md) | `zhihu.trends.list` | $0.002 a call |

## What each one returns

- **Bilibili hot searches**: Get Bilibili's current hot search terms, up to 50, with rank, heat and the words the list shows for each.
- **Bilibili popular videos**: Get a page of Bilibili's popular videos: title, description, uploader, views, likes, coins, saves, danmaku count, length, section, IP location, why it is recommended.
- **Douyin trend-index brand trends**: Get a brand's day-by-day search, content and spread indexes on Douyin over a date range, from the platform's own index tool.
- **Douyin trend-index brand comparison**: Get the daily averages of a brand's search, content and spread indexes on Douyin over a date range, from the platform's own index tool, with the averages of every brand in its industry and of the industry's top 3, 5, 10, 15 and 30 to hold them against.
- **Douyin trend-index creator top videos**: Get the videos the platform's own index tool lists as a Douyin account's top videos for a span of up to 30 days, by the account's numeric ID: up to twenty, most liked first, each with caption, link, day published, its engagement counts and followers gained.
- **Douyin trend-index creator follower profile**: Get who follows a Douyin account from the platform's own index tool, by the account's numeric ID: the share of each segment by gender, age, province, city, city tier, phone brand and interest.
- **Douyin trend-index creator core metrics**: Get a Douyin creator's core figures from the platform's own index tool, by the account's numeric ID: new likes, shares and comments a day and the tool's own count of follows a day, on average over the last week and the last month, each as a ratio against the period before.
- **Douyin trend-index keyword audience**: Get who is behind a keyword on Douyin over a date range, from the platform's own keyword tool: the share and TGI of each age group, gender, province, city, city tier and interest.
- **Douyin trend-index keyword trends**: Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range, from 巨量算数 (the Douyin index), with the daily averages of the period, of the one before and of a year earlier.
- **Douyin trend-index related keywords**: Get the keywords related to a keyword on Douyin in one week, from the platform's own keyword tool: those searched together with it and those that appear with it in content, each with its relevance, its place by relevance, its search index and its composite index.
- **Douyin trend-index live hot topics**: Get the live topic board or the fastest-rising topic board of Douyin's index tool, about 30 entries each: place, name, topic index, number of related videos, their plays and a category.
- **Douyin trend-index keyword hot videos**: Get the roughly 20 high-index videos Douyin's index tool puts forward for a keyword: caption, link, author's display name, likes, video index and category.
- **Douyin hot search board**: Get a Douyin hot list: hot searches, rising topics, topic ranking, top search terms or the music chart, with rank and heat.
- **Douyin trending videos**: Get a Douyin video board for the last day: breakouts from small accounts, highest like rate, highest completion rate or highest follow rate, with plays, likes and the author's follower count.
- **Kuaishou hot list**: Get Kuaishou's hot list: 50 trending terms and whatever the platform pins above them, with rank and heat.
- **Weibo hot search board**: Get Weibo's current hot search list, 50 terms, with rank, heat and label (new, hot and the like).
- **X trends**: Get the top 30 of what is trending on X now, with rank: worldwide, or in one country.
- **Xiaohongshu PGY keyword search index**: Get a keyword's day-by-day search index on Xiaohongshu over about the last three months, from the platform's creator marketplace, with each day's notes about the keyword and how often they were shown, read and engaged with.
- **Xiaohongshu PGY related keywords**: Get what people search on Xiaohongshu before and after a keyword, from the platform's creator marketplace, each with its place by relevance, its search index, the notes about it and their reads: for expanding a seed keyword.
- **Xiaohongshu trends**: Get the hot topics Xiaohongshu suggests to creators: name and the platform's heat score.
- **WeChat Official Account low-follower viral articles**: Get the day's list of WeChat Official Account articles read far beyond their account's usual readership, from the last 3, 7 or 30 days, ranked, with reads, likes, recommends, shares, comments and how many times the usual reads they got.
- **WeChat Index**: Get a keyword's WeChat Index over the last 30 days, one figure a day.
- **Reddit popular posts**: Get a page of the posts on Reddit's Popular feed: title, text, author, community, score, comment count.
- **Reddit trending searches**: Get the searches trending on Reddit today, ranked in the order the platform lists them.
- **Zhihu hot list**: Get Zhihu's hot list: the questions on it, their rank, heat (approximate), answer and follower counts, when each was asked, its summary and picture.
- **Xiaohongshu PGY keyword overview**: Read search interest, searchers, note counts, impressions, reads and 30-day changes for one term.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# X trends, $0.009 a call
npx dataxapi call x.trends.list

# Reddit trending searches, $0.002 a call
npx dataxapi call reddit.trends.list

# Xiaohongshu PGY keyword overview, $0.045 a call
npx dataxapi call xiaohongshu.pgy.keywords.metrics 'keyword=防晒霜'
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

---

Prices as of 2026-12-30. All endpoints: [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-answers)
