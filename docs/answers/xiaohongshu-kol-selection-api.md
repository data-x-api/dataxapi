# Choosing Xiaohongshu creators in bulk: building a creator list by API

Call six endpoints by PGY creator ID, $0.04 each: profile and rates, costs, follower summary, audience, metrics and the core figures trend, and join them into one row a creator. Take the IDs from the PGY creator search; a failed call is not charged. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |
| Get what a Xiaohongshu creator is expected to cost, by PGY creator ID: the estimated CPM, cost per interaction | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 a call |
| Get how much a Xiaohongshu creator's followers are worth, by PGY creator ID: followers and the net gain over 30 days, how many are active | [`xiaohongshu.pgy.creators.followers.metrics`](../apis/xiaohongshu/pgy/creators/followers/metrics.md) | $0.04 a call |
| Get who follows a Xiaohongshu creator, by PGY creator ID: the share of each segment by gender, age, province, city, interest and device | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 a call |
| Get how a Xiaohongshu creator's everyday or sponsored notes did over the last 30 or 90 days, by PGY creator ID: notes and video notes | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Where are the fields a selection looks at?

First narrow a list of IDs with the PGY creator search, `xiaohongshu.pgy.creators.search`, by category (`category`), followers (`followers_min`, `followers_max`) and rate (`rate_min`, `rate_max`); then fetch each creator's figures as below. The costs and the core figures trend take `tab=sponsored` to work from the sponsored notes.

| What you look at | Endpoint |
| --- | --- |
| Followers, categories, image and video rates, whether open to orders, agency, industries | `xiaohongshu.pgy.creators.get` (full view, `view=full`) |
| Estimated CPM, costs per interaction, read and shop visitor, against peers | `xiaohongshu.pgy.creators.costs.metrics` |
| Shares of active, engaged, reading and buying followers | `xiaohongshu.pgy.creators.followers.metrics` |
| Followers' gender, age, place and interests | `xiaohongshu.pgy.creators.audience.get` |
| Median impressions, reads, interactions, engagement rate, share of hits | `xiaohongshu.pgy.creators.metrics` |
| CPM and medians day by day | `xiaohongshu.pgy.creators.costs.history` |

## What do 20,000 creators cost?

Each endpoint is paid by the call at the price on its page, and a failed call is not charged. One costs call for each of 20,000 creators is 20,000 calls; call only the endpoints you need and count creators times endpoints. The figures are PGY's of the day; fetching them again monthly is a good rhythm.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

# Xiaohongshu PGY creator detail, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator costs and data summary, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.costs.metrics 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> search 50 Xiaohongshu parenting creators with 50,000 to 300,000 followers and table each one's rates, sponsored CPM and cost per shop visitor and share of active followers

## Read next

- [Shortlisting Xiaohongshu beauty and skincare creators in bulk by category, followers, rate and CPM](xiaohongshu-beauty-skincare-creators.md)
- [Is a Xiaohongshu creator easy to reach and active? How to check](xiaohongshu-creator-easy-to-reach-active.md)
- [Every figure on a Xiaohongshu PGY creator page: can an API get it? Field by field](xiaohongshu-pgy-creator-page-fields.md)
- [Xiaohongshu creator CPM, cost per engagement and cost per read: how to look them up](xiaohongshu-creator-cpm-cost.md)
- [Xiaohongshu creator follower growth: followers day by day](xiaohongshu-creator-follower-growth.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-kol-selection-api/
