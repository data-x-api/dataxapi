# Chinese social media marketing data tools: official tools and APIs

Each platform has its own data tools: Ocean Engine's index and Xingtu for Douyin, PGY for Xiaohongshu, WeChat Index for WeChat, and each platform's hot lists. They serve well by hand on the web; for bulk, schedules, programs or an AI, DataXAPI reads most of what they show on one key. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get the day-by-day search index and composite index of a keyword, or of one to five keywords at once, on Douyin over a date range | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 a call |
| Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 a call |
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |
| Get a keyword's day-by-day search index on Xiaohongshu over about the last three months, from the platform's creator marketplace | [`xiaohongshu.pgy.keywords.history`](../apis/xiaohongshu/pgy/keywords/history.md) | $0.04 a call |
| Get a keyword's WeChat Index over the last 30 days, one figure a day | [`wechat.index.keywords.history`](../apis/wechat/index/keywords/history.md) | $0.10 a call |
| Get a Douyin hot list: hot searches, rising topics, topic ranking, top search terms or the music chart, with rank and heat | [`douyin.trends.list`](../apis/douyin/trends/list.md) | $0.002 a call |
| Get Weibo's current hot search list, 50 terms, with rank, heat and label (new, hot and the like) | [`weibo.trends.list`](../apis/weibo/trends/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## The official tools, and the endpoints for each

Each tool is the platform's own, linked at the end; the right column is the DataXAPI endpoint for the same data.

| Tool | Shows | Takes | Endpoint |
| --- | --- | --- | --- |
| [Ocean Engine index API](../apis/douyin/index/keywords/history.md) · [lookup](https://dataxapi.com/tools/douyin-index/?ref=gh-answers) | Keyword heat, related words, audiences, brand index | A login | `douyin.index.keywords.history` and others, from $0.006 |
| Xingtu | Douyin creators' rates, audiences, reach | A brand or agency account | `douyin.xingtu.creators.rates.get` and others |
| Xiaohongshu PGY | Creators' rates, audiences, keyword search index | A brand account | `xiaohongshu.pgy.creators.get`, `xiaohongshu.pgy.keywords.history` |
| [WeChat Index API](../apis/wechat/index/keywords/history.md) · [lookup in Chinese](https://dataxapi.com/zh/tools/wechat-index/) | A keyword's heat over 30 days | Looked up inside WeChat | `wechat.index.keywords.history`, $0.10 |
| Douyin hot spots | Douyin's hot and rising topics | A login | `douyin.trends.list`, `douyin.index.trends.list` |
| Weibo, Zhihu and Bilibili hot lists | What is hot now | Open to all | `weibo.trends.list`, `zhihu.trends.list`, `bilibili.trends.list` |

## When does an API make sense?

For dozens or hundreds of words and creators at once, a daily check, a spreadsheet, or an AI doing the looking, an API saves the logins to each back office: one key, paid per call, nothing charged for a failure.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin trend-index keyword trends, $0.006 a call
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

# Douyin Xingtu creator rate card, $0.04 a call
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# Xiaohongshu PGY creator detail, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-06.

- [Ocean Engine index](https://trendinsight.oceanengine.com/)
- [Xingtu](https://www.xingtu.cn/)
- [Xiaohongshu PGY](https://pgy.xiaohongshu.com/)
- [WeChat Index](https://index.weixin.qq.com/)
- [Douyin hot spots](https://douhot.douyin.com/)

## Read next

- [Chinese social media alternative data for investment research](chinese-social-media-alternative-data.md)
- [Is the Douyin search index a number of searches?](douyin-search-index-vs-search-count.md)
- [How do I pull Douyin's hot-topic data by program?](douyin-hot-topics-by-program.md)
- [How do I look up a Xiaohongshu keyword's search index? Can it be done in bulk?](xiaohongshu-keyword-search-index.md)
- [Douyin MCP server for Claude and Cursor](douyin-mcp.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/chinese-social-media-marketing-data-tools/
