# Creator (KOL) data from Douyin and Xiaohongshu: profiles, posts and rates

Douyin creators' rates, audiences and reach are in Xingtu and Xiaohongshu's in PGY, each behind a brand account and clicked through one by one. DataXAPI reads them in bulk on one key: a Xingtu creator's rates are $0.04, a PGY creator's details $0.04, with no Xingtu or PGY account of yours. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |
| Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 a call |
| Get who follows a Douyin creator, by Xingtu creator ID: followers and share in each segment by gender, age, province, city, city tier | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 a call |
| Get how a Douyin creator's videos did over the last 30 or 90 days, by Xingtu creator ID: videos, median views, average likes | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |
| Get who follows a Xiaohongshu creator, by PGY creator ID: the share of each segment by gender, age, province, city, interest and device | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 a call |
| Get how a Xiaohongshu creator's everyday or sponsored notes did over the last 30 or 90 days, by PGY creator ID: notes and video notes | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What creator data can I get?

On both, search by keyword for the creator IDs first, then read the rest by ID; Xingtu profiles come up to 50 a call.

Already booked the creators? The [weekly Douyin report](../apis/douyin/videos/batch/get.md) tracks engagement by post. Three accounts cost $0.01635 in the first week.

| Data | Douyin Xingtu | Xiaohongshu PGY |
| --- | --- | --- |
| Find creators | `douyin.xingtu.creators.search` | `xiaohongshu.pgy.creators.search` |
| Rates | `douyin.xingtu.creators.rates.get`: the rate and settlement of each kind of work | `xiaohongshu.pgy.creators.get`, full view: image and video post rates |
| Audience | `douyin.xingtu.creators.audience.get` | `xiaohongshu.pgy.creators.audience.get` |
| Performance | `douyin.xingtu.creators.metrics`: median plays, engagement, completion | `xiaohongshu.pgy.creators.metrics`: median impressions, reads, engagement |
| Recent posts | `douyin.xingtu.creators.videos.list` | `xiaohongshu.pgy.creators.notes.list` |

## What does screening 50 creators cost?

Douyin: 3 pages of search at $0.004, then rates at $0.04 and reach at $0.004 for 50 creators: $2.21. Xiaohongshu: 3 pages of search, then details and performance for 50, each at $0.04: $4.12. A failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin Xingtu creator search, $0.004 a call
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# Douyin Xingtu creator rate card, $0.04 a call
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# Douyin Xingtu creator audience, $0.004 a call
npx dataxapi call douyin.xingtu.creators.audience.get 'id=6763236383382306828'

# Douyin Xingtu creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-06.

- [Xingtu](https://www.xingtu.cn/)
- [Xiaohongshu PGY](https://pgy.xiaohongshu.com/)

## Read next

- [Xiaohongshu PGY or Douyin Xingtu: how they differ, and their creator data side by side](xiaohongshu-pgy-vs-douyin-xingtu.md)
- [How do I filter Xingtu creators in bulk and see their rates?](douyin-xingtu-creators-bulk-filter.md)
- [Choosing Xiaohongshu creators in bulk: building a creator list by API](xiaohongshu-kol-selection-api.md)
- [Finding Xingtu creators by CPM: the Douyin creators that cost least a thousand views](douyin-xingtu-find-creators-by-cpm.md)
- [Does Douyin Xingtu have an API? What the official one reads, and how to read any creator](douyin-xingtu-api.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-xiaohongshu-creator-data/
