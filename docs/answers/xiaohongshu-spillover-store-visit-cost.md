# Xiaohongshu cost per spillover store visit: what it is and how to get it

The cost per spillover store visit is PGY's estimate of what 1 shop visitor a note brings costs: call xiaohongshu.pgy.creators.costs.metrics with the creator ID and tab=sponsored, at $0.04 a call, for that cost of an image note and of a video note and the share of comparable creators each beats. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get what a Xiaohongshu creator is expected to cost, by PGY creator ID: the estimated CPM, cost per interaction | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 a call |
| Get a Xiaohongshu creator's core figures for each of the last 30 or 90 days, by PGY creator ID: CPM, CPE (cost per interaction) | [`xiaohongshu.pgy.creators.costs.history`](../apis/xiaohongshu/pgy/creators/costs/history.md) | $0.04 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What is a spillover store visit?

A reader who saw a note and then went to the shop on their own, by searching rather than through a link in the note: that visit is a spillover store visit. It measures the part of a seeding note that leads to sales, which matters most to a brand selling online.

`video_shop_visit_cost` and `image_shop_visit_cost` are the costs, `median_shop_visits` the median visitors a note brings. A creator who brought no visits lately has null.

## Why the sponsored tab?

Spillover visits come mostly from sponsored notes; the everyday figures are often empty. `tab=sponsored` works from the sponsored notes, closer to what a campaign will see. For how it moves day by day, use the core figures history, `xiaohongshu.pgy.creators.costs.history`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator costs and data summary, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.costs.metrics 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator core figures history, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.costs.history 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

# Xiaohongshu PGY creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> find 20 Xiaohongshu beauty creators, get their sponsored cost per shop visitor and pick the 5 cheapest

## Read next

- [Xiaohongshu creator CPM, cost per engagement and cost per read: how to look them up](xiaohongshu-creator-cpm-cost.md)
- [Shortlisting Xiaohongshu beauty and skincare creators in bulk by category, followers, rate and CPM](xiaohongshu-beauty-skincare-creators.md)
- [Xiaohongshu creator CPM day by day: PGY's core figures trend](xiaohongshu-creator-cpm-trend.md)
- [Is a Xiaohongshu creator easy to reach and active? How to check](xiaohongshu-creator-easy-to-reach-active.md)
- [Can PGY's find-creator filters be used through an API?](xiaohongshu-pgy-find-creator-filters-api.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-spillover-store-visit-cost/
