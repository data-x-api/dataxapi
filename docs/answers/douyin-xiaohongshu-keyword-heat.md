# How do I check a keyword's heat on Douyin and Xiaohongshu before advertising?

2 official indexes answer it: on Douyin, the trend index (巨量算数); on Xiaohongshu, the search index in PGY (蒲公英). Both can be looked up by hand on their own sites. For dozens of keywords or a regular check, DataXAPI reads both on one key, at $0.006 for up to 5 Douyin keywords and $0.04 for one Xiaohongshu keyword. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |
| Get a keyword's day-by-day search index on Xiaohongshu over about the last three months, from the platform's creator marketplace | [`xiaohongshu.pgy.keywords.history`](../apis/xiaohongshu/pgy/keywords/history.md) | $0.04 a call |
| Get the keywords related to a keyword on Douyin in one week, from the platform's own keyword tool | [`douyin.index.keywords.related`](../apis/douyin/index/keywords/related.md) | $0.002 a call |
| Get what people search on Xiaohongshu before and after a keyword, from the platform's creator marketplace, each with its place by relevance | [`xiaohongshu.pgy.keywords.related`](../apis/xiaohongshu/pgy/keywords/related.md) | $0.04 a call |
| Get who is behind a keyword on Douyin over a date range, from the platform's own keyword tool: the share and TGI of each age group, gender | [`douyin.index.keywords.audience.get`](../apis/douyin/index/keywords/audience/get.md) | $0.002 a call |
| Get the roughly 20 high-index videos Douyin's index tool puts forward for a keyword: caption, link, author's display name, likes | [`douyin.index.videos.search`](../apis/douyin/index/videos/search.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What to read, and what it tells you

Both figures are scores the platform works out, not numbers of searches. The two platforms score separately, so compare a keyword over time or against others on the same platform, not Douyin against Xiaohongshu.

| You want | Douyin | Xiaohongshu |
| --- | --- | --- |
| Is it rising? | `douyin.index.keywords.history`: daily index for dates you pick, with the last period and a year ago | `xiaohongshu.pgy.keywords.history`: about the last three months, daily, with notes, impressions, reads and engagement |
| Which words go with it? | `douyin.index.keywords.related`: related words of a week | `xiaohongshu.pgy.keywords.related`: what people search before and after it |
| Who cares about it? | `douyin.index.keywords.audience.get`: age, gender, region, interests | Not by keyword |

## Three industries, the same steps

Put your own words in. These are examples of what to query, not results.

One industry with 5 words comes to about $0.25. Douyin: one history call at $0.006, one related call at $0.002 and one audience call at $0.002, $0.01. Xiaohongshu: 5 histories and one related call at $0.04 each, $0.24.

| Industry | Words to try | Ask yourself |
| --- | --- | --- |
| Beauty | 防晒霜, 粉底液, 口红 | Which product word is rising this season against a year ago |
| Medical aesthetics | 水光针, 热玛吉, 光子嫩肤 | Which treatment words have related words you had not thought of |
| Camping | 露营装备, 天幕, 露营车 | When the rise starts, so the money goes in before it |

## Good to know

Douyin's figures usually come a day or two late. Its related words come by the week. A word the index does not cover is left out of the answer. On Xiaohongshu the three-month range is set by the platform and cannot be chosen.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin trend-index keyword trends, $0.006 a call
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

# Xiaohongshu PGY keyword search index, $0.04 a call
npx dataxapi call xiaohongshu.pgy.keywords.history 'keyword=面膜'

# Douyin trend-index related keywords, $0.002 a call
npx dataxapi call douyin.index.keywords.related 'keyword=露营' 'until=2026-10-04T00:00:00Z'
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

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [Douyin's trend index (巨量算数)](https://trendinsight.oceanengine.com/)
- [Xiaohongshu PGY (蒲公英)](https://pgy.xiaohongshu.com/)

## Read next

- [Who searches a word on Douyin? Keyword audience by age, gender, region and TGI](douyin-keyword-audience.md)
- [How do I look up a Xiaohongshu keyword's search index? Can it be done in bulk?](xiaohongshu-keyword-search-index.md)
- [Is the Douyin search index a number of searches?](douyin-search-index-vs-search-count.md)
- [Douyin and Xiaohongshu search box suggestions (autocomplete) by API, in bulk](douyin-xiaohongshu-search-suggestions-api.md)
- [Chinese social media alternative data for investment research](chinese-social-media-alternative-data.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-xiaohongshu-keyword-heat/
