# Is the Douyin search index a number of searches?

No. The trend-index (巨量算数) says in its own help that the search index is not the actual number of searches: it is a weighted sum the platform works out from searches for the keyword and related content. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |
| Get the keywords related to a keyword on Douyin in one week, from the platform's own keyword tool | [`douyin.index.keywords.related`](../apis/douyin/index/keywords/related.md) | $0.002 a call |
| Get the live topic board or the fastest-rising topic board of Douyin's index tool, about 30 entries each: place, name, topic index | [`douyin.index.trends.list`](../apis/douyin/index/trends/list.md) | $0.002 a call |
| Get a Douyin hot list: hot searches, rising topics, topic ranking, top search terms or the music chart, with rank and heat | [`douyin.trends.list`](../apis/douyin/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## The two keyword indexes

Its in-page help gives two keyword indexes, for overall volume and for search heat. The **composite index** is a weighted sum of related content, views and searches; the **search index** a weighted sum of the searches for the keyword and related content. The weights are not published.

So an index tells you how a keyword moves against its own past, or against another keyword on Douyin. It does not tell you how many people searched, and it is not on one scale with another platform's index.

## Other figures with similar names

The trend-index's own topic boards have a topic index; DataXAPI's `douyin.index.trends.list` returns it as `heat`. Douyin's hot lists in the app have a heat value of their own; `douyin.trends.list` returns that as `heat`, read from another field of another board. Nothing published puts the two on one scale.

## Getting the indexes

`douyin.index.keywords.history` takes `keyword`, or up to five as `keywords`, with `since` and `until`, and returns `points`, one a day, each with `search_index` and `composite_index`. Days are calendar days in China time (UTC+8), and a day's figure usually comes a day or two late.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin trend-index keyword trends, $0.006 a call
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

# Douyin trend-index related keywords, $0.002 a call
npx dataxapi call douyin.index.keywords.related 'keyword=露营' 'until=2026-10-04T00:00:00Z'

# Douyin trend-index live hot topics, $0.002 a call
npx dataxapi call douyin.index.trends.list
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- [Trend-index (巨量算数): keyword index page](https://trendinsight.oceanengine.com/arithmetic-index)
- Trend-index in-page help (index definitions)
- Trend-index in-page help (index definitions, continued)

## Read next

- [How do I pull Douyin's hot-topic data by program?](douyin-hot-topics-by-program.md)
- [Who searches a word on Douyin? Keyword audience by age, gender, region and TGI](douyin-keyword-audience.md)
- [How to get Douyin's trending background music every day: the Douyin music chart API](douyin-trending-bgm.md)
- [How do I check a keyword's heat on Douyin and Xiaohongshu before advertising?](douyin-xiaohongshu-keyword-heat.md)
- [Chinese social media marketing data tools: official tools and APIs](chinese-social-media-marketing-data-tools.md)
- Every platform in one table: [Trending topics and keyword index APIs: hot lists of Weibo, Douyin, Zhihu, Bilibili, X and more](../data-types/trends.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-search-index-vs-search-count/
