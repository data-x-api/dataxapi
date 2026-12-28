# Who searches a word on Douyin? Keyword audience by age, gender, region and TGI

1 call at $0.002: douyin.index.keywords.audience.get with a keyword and a date range gives the people following that word on Douyin (Ocean Engine Index), grouped by age, gender, province, city, city tier and interest, each group with its share and TGI; douyin.index.keywords.history gives the word's heat over the same days. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get who is behind a keyword on Douyin over a date range, from the platform's own keyword tool: the share and TGI of each age group, gender | [`douyin.index.keywords.audience.get`](../apis/douyin/index/keywords/audience/get.md) | $0.002 a call |
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |
| Get the keywords related to a keyword on Douyin in one week, from the platform's own keyword tool | [`douyin.index.keywords.related`](../apis/douyin/index/keywords/related.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What comes back?

`age`, `gender`, `province`, `city`, `city_tier` and `interest` are groups, each entry with a `label` (the platform's words), a `share` from 0 to 1 and a `tgi`. TGI is the group's leaning to the word: 100 is the platform's average and above it is more. Cities are the top few, so their shares sum below 1; interests do not sum to 1 either.

`since` and `until` are calendar days in China time, both included; the platform's figures usually come a day or two late.

## How does it fit market or product research?

First compare 1 to 5 words' daily search and composite index with `douyin.index.keywords.history` ($0.006 a call) to see which is rising; then take the audience of the rising ones, to see which ages and provinces search them; `douyin.index.keywords.related` gives related words for the next round.

A month's audience for 10 words is 10 calls. The index is the platform's heat score, not a count of searches.

## And Xiaohongshu keyword audiences?

Not at present. On Xiaohongshu what can be had is a PGY keyword's daily search index and related words, and creators' audiences.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin trend-index keyword audience, $0.002 a call
npx dataxapi call douyin.index.keywords.audience.get 'keyword=咖啡' 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z'

# Douyin trend-index keyword trends, $0.006 a call
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

# Douyin trend-index related keywords, $0.002 a call
npx dataxapi call douyin.index.keywords.related 'keyword=露营' 'until=2026-10-04T00:00:00Z'
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> compare Douyin's search index for 露营, 飞盘 and 骑行 over the last three months, then take last month's audience for the fastest-rising one and say which ages and provinces search it

## Read next

- [How do I check a keyword's heat on Douyin and Xiaohongshu before advertising?](douyin-xiaohongshu-keyword-heat.md)
- [Is the Douyin search index a number of searches?](douyin-search-index-vs-search-count.md)
- [I don't write code: how do I get my AI to fetch Official Account, Xiaohongshu and Douyin data?](get-social-data-with-ai-no-code.md)
- [How do I export Douyin data?](export-douyin-data.md)
- [How do I pull Douyin's hot-topic data by program?](douyin-hot-topics-by-program.md)
- Every platform in one table: [Trending topics and keyword index APIs: hot lists of Weibo, Douyin, Zhihu, Bilibili, X and more](../data-types/trends.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-keyword-audience/
