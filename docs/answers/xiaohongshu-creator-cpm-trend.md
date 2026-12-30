# Xiaohongshu creator CPM day by day: PGY's core figures trend

Call xiaohongshu.pgy.creators.costs.history with the creator's PGY ID, at $0.04 a call: it returns the CPM, CPE, CPV, cost per shop visitor and median impressions, reads and interactions of a note for each of the last 30 or 90 days, with the whole period's, of everyday or sponsored notes. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a Xiaohongshu creator's core figures for each of the last 30 or 90 days, by PGY creator ID: CPM, CPE (cost per interaction) | [`xiaohongshu.pgy.creators.costs.history`](../apis/xiaohongshu/pgy/creators/costs/history.md) | $0.04 a call |
| Get what a Xiaohongshu creator is expected to cost, by PGY creator ID: the estimated CPM, cost per interaction | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 a call |
| Get how a Xiaohongshu creator's everyday or sponsored notes did over the last 30 or 90 days, by PGY creator ID: notes and video notes | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How do I choose the range?

Only the ID is needed: `window` `30d` or `90d`, 30 days by default; `tab` `everyday` (the default) or `sponsored`. The same figures as the core figures trend on the creator's PGY page; `points` holds one entry a day, oldest first. A creator with no notes in the tab asked is answered as not found.

## What does it show?

A CPM that keeps rising means recent notes reach fewer people, so the same rate buys less; a sudden jump in the medians is often one viral note entering or leaving the period. Look at the last 30 days before negotiating or timing a campaign.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator core figures history, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.costs.history 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator costs and data summary, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.costs.metrics 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator metrics, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.metrics 'id=5c0017ef6b58b740c92463fb'
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> chart this Xiaohongshu creator's (an ID) sponsored CPM over the last 90 days and tell me whether now is dear or cheap

## Read next

- [Xiaohongshu cost per spillover store visit: what it is and how to get it](xiaohongshu-spillover-store-visit-cost.md)
- [Xiaohongshu creator CPM, cost per engagement and cost per read: how to look them up](xiaohongshu-creator-cpm-cost.md)
- [Choosing Xiaohongshu creators in bulk: building a creator list by API](xiaohongshu-kol-selection-api.md)
- [Every figure on a Xiaohongshu PGY creator page: can an API get it? Field by field](xiaohongshu-pgy-creator-page-fields.md)
- [Shortlisting Xiaohongshu beauty and skincare creators in bulk by category, followers, rate and CPM](xiaohongshu-beauty-skincare-creators.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-creator-cpm-trend/
