# Xiaohongshu creator CPM, cost per engagement and cost per read: how to look them up

Call xiaohongshu.pgy.creators.costs.metrics with the creator's PGY ID, at $0.04 a call: it returns the estimated CPM, cost per interaction, cost per read and cost per shop visitor of an image note and a video note, as PGY's cost panel shows them, each with the share of comparable creators it beats. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get what a Xiaohongshu creator is expected to cost, by PGY creator ID: the estimated CPM, cost per interaction | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 a call |
| Get a Xiaohongshu creator's core figures for each of the last 30 or 90 days, by PGY creator ID: CPM, CPE (cost per interaction) | [`xiaohongshu.pgy.creators.costs.history`](../apis/xiaohongshu/pgy/creators/costs/history.md) | $0.04 a call |
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What comes back?

The same figures as the cost panel of the creator's PGY data summary. Costs are in yuan, null where PGY has no estimate; “better than peers” is a share from 0 to 1: 0.84 is cheaper than 84% of comparable creators.

| Field | What it is |
| --- | --- |
| `image_cpm`, `video_cpm` | Estimated CPM: the cost of a thousand impressions |
| `image_cpe`, `video_cpe` | Estimated cost per interaction: a like, a save, a comment |
| `image_read_cost`, `video_read_cost` | Estimated cost per read |
| `image_shop_visit_cost`, `video_shop_visit_cost` | Estimated cost per shop visitor a note brings |
| `…_percentile` | The share of comparable creators each cost beats |
| `median_impressions`, `median_reads`, `median_engagements` | Median impressions, reads and interactions of a note |

## Why do the costs differ between everyday and sponsored notes?

PGY works them out two ways: `tab` `everyday` from the everyday notes, `sponsored` from the sponsored ones. Sponsored notes usually do less well than everyday ones, so the sponsored costs tend to be higher and closer to what a campaign will see; to judge whether a creator is worth the rate, read `sponsored`.

The same answer carries follower growth over 30 days, the share of invitations answered within 48 hours, active days of the last 7, the content mix and the industries worked with.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator costs and data summary, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.costs.metrics 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator core figures history, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.costs.history 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator detail, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> for these 10 Xiaohongshu creators (IDs), list the sponsored video CPM, cost per interaction and cost per shop visitor, cheapest CPM first

## Read next

- [Shortlisting Xiaohongshu beauty and skincare creators in bulk by category, followers, rate and CPM](xiaohongshu-beauty-skincare-creators.md)
- [Is a Xiaohongshu creator easy to reach and active? How to check](xiaohongshu-creator-easy-to-reach-active.md)
- [Xiaohongshu cost per spillover store visit: what it is and how to get it](xiaohongshu-spillover-store-visit-cost.md)
- [Can PGY's find-creator filters be used through an API?](xiaohongshu-pgy-find-creator-filters-api.md)
- [Which values do PGY's creator filters take for category, feature, persona and location? The full list](xiaohongshu-pgy-filter-values.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-creator-cpm-cost/
