# How to shortlist Xiaohongshu tech and gadget creators in bulk

1 search, 20 creators a page: xiaohongshu.pgy.creators.search with category=科技数码 (or 移动数码, 玩机攻略), industry=electronics and ranges of followers and rate, at $0.04 a page. 数码 alone is not one of PGY's categories and is refused with a 400. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Get a page of a Xiaohongshu creator's notes by PGY creator ID (PGY's note cases), with the figures PGY gives for each: reads, likes, saves | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 a call |
| Get who follows a Xiaohongshu creator, by PGY creator ID: the share of each segment by gender, age, province, city, interest and device | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which values fit tech?

Category (`category`): 科技数码, 移动数码, 玩机攻略, 数码科技其他. Content features (`feature_tag`) that go with them: 测评, 开箱, 教程. Personas (`persona`): 数码爱好者, 程序员, 工程师. Recent industry: `industry=electronics`. Add `type=video` for video creators; `rate_min`, `rate_max`, `cpm_min` and `cpm_max` then count video notes.

## What to check after?

`xiaohongshu.pgy.creators.notes.list` with `tab=sponsored` shows the brands a creator has worked for, to skip those who just worked for a competitor; `xiaohongshu.pgy.creators.audience.get` gives the followers' gender and age, at $0.04 a call. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search 'category=科技数码' 'view=full'

# Xiaohongshu PGY creator notes, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator audience profile, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.audience.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.search 'category=科技数码' 'view=full' --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> find PGY tech creators who mostly post video, with 50,000 to 500,000 followers and recent electronics work; take 50 and list their video rate, followers' gender split and latest brands

## Read next

- [How do I export Xiaohongshu PGY creators in bulk?](export-xiaohongshu-pgy-creators.md)
- [Where a Xiaohongshu creator's notes get their traffic: explore, search, following](xiaohongshu-note-traffic-sources.md)
- [Organic and promoted traffic on PGY notes: how to read organic reads alone](xiaohongshu-pgy-organic-vs-promoted-reads.md)
- [How do I export all of a Xiaohongshu creator's notes to Excel?](export-xiaohongshu-creator-notes-excel.md)
- [Xiaohongshu creator follower growth: followers day by day](xiaohongshu-creator-follower-growth.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-tech-creators/
