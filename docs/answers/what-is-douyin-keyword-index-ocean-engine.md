# What is the Douyin keyword index (Ocean Engine)?

It is the keyword index of Ocean Engine Trend Insight (巨量算数, Juliang Suanshu), a tool for how attention moves on Douyin and Toutiao. It scores a keyword day by day with a search index and a composite index: scores, not counts. DataXAPI returns them for Douyin, with related keywords, the audience behind a keyword and the tool's topic boards. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |
| Get the keywords related to a keyword on Douyin in one week, from the platform's own keyword tool | [`douyin.index.keywords.related`](../apis/douyin/index/keywords/related.md) | $0.002 a call |
| Get who is behind a keyword on Douyin over a date range, from the platform's own keyword tool: the share and TGI of each age group, gender | [`douyin.index.keywords.audience.get`](../apis/douyin/index/keywords/audience/get.md) | $0.002 a call |
| Get the live topic board or the fastest-rising topic board of Douyin's index tool, about 30 entries each: place, name, topic index | [`douyin.index.trends.list`](../apis/douyin/index/trends/list.md) | $0.002 a call |
| Get a brand's day-by-day search, content and spread indexes on Douyin over a date range, from the platform's own index tool | [`douyin.index.brands.history`](../apis/douyin/index/brands/history.md) | $0.002 a call |
| Get the roughly 20 high-index videos Douyin's index tool puts forward for a keyword: caption, link, author's display name, likes | [`douyin.index.videos.search`](../apis/douyin/index/videos/search.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What it is and who runs it

Its site, trendinsight.oceanengine.com, describes Trend Insight as the brand of Ocean Engine (巨量引擎) for insight into content-consumption trends, drawing on Toutiao, Douyin and Xigua Video, with tools such as its indexes and rankings. Its keyword index covers two apps, Douyin and Toutiao.

Looking a keyword up there shows no fee. What is paid for is asking it to start covering a new keyword: a new keyword has figures from the day it is added, for one year, with no history before it, and approval and first figures take 3 to 7 working days.

## What its figures mean

As its in-page help puts it: the **search index** is a weighted sum of the searches for a keyword and related content, and it says plainly that the search index does not equal the actual number of searches. The **composite index** is a weighted sum of related content, views and searches. The weights are not published.

For a group of keywords it adds them up after removing duplicates, from the day after the group is made, with no figures before. Its other scores are weighted sums too: a topic's heat from posts, views, likes, shares and comments; a video's from plays, likes, shares, comments and followers gained; a brand's from its content, ads, searches and live streams. Content relevance between two words is how often they appear together, over the sum of how often each appears.

## What you can get through DataXAPI

`douyin.index.keywords.history` gives a keyword's daily `search_index` and `composite_index` over the dates you set, up to five keywords a call. `douyin.index.keywords.related` gives the keywords searched with it or appearing with it in one week; `douyin.index.keywords.audience.get` the age, gender, province, city and interest of the people behind it.

`douyin.index.trends.list` gives the tool's live and fastest-rising topic boards, `douyin.index.brands.history` a brand's daily search, content and spread indexes, and `douyin.index.videos.search` the high-index videos it puts forward for a keyword. No Trend Insight account of yours is used.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin trend-index keyword trends, $0.006 a call
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

# Douyin trend-index related keywords, $0.002 a call
npx dataxapi call douyin.index.keywords.related 'keyword=露营' 'until=2026-10-04T00:00:00Z'

# Douyin trend-index keyword audience, $0.002 a call
npx dataxapi call douyin.index.keywords.audience.get 'keyword=咖啡' 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z'
```

## What comes back

What `douyin.index.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes |
| --- | --- | --- |
| 请你最好的朋友喝蒜蓉美式☕️… | 顺… | 14,723 |
| 一代人有一代人的破烂一代人有一代人的秋天… | 星… | 2,481,027 |
| 真心酸阿… | 6… | 307,818 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- [Trend-index (巨量算数): home page](https://trendinsight.oceanengine.com/)
- [Trend-index: keyword index page](https://trendinsight.oceanengine.com/arithmetic-index)
- Trend-index in-page help (index definitions)
- Trend-index in-page help (index definitions, continued)
- Trend-index in-page help (other indexes)
- Trend-index in-page help (relevance)

## Read next

- [Who searches a word on Douyin? Keyword audience by age, gender, region and TGI](douyin-keyword-audience.md)
- [How do I check a keyword's heat on Douyin and Xiaohongshu before advertising?](douyin-xiaohongshu-keyword-heat.md)
- [Is the Douyin search index a number of searches?](douyin-search-index-vs-search-count.md)
- [How do I pull Douyin's hot-topic data by program?](douyin-hot-topics-by-program.md)
- [Chinese social media alternative data for investment research](chinese-social-media-alternative-data.md)
- Every platform in one table: [Trending topics and keyword index APIs: hot lists of Weibo, Douyin, Zhihu, Bilibili, X and more](../data-types/trends.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/what-is-douyin-keyword-index-ocean-engine/
