# How to find Xiaohongshu creators similar to one you like

Call xiaohongshu.pgy.creators.related with one creator's PGY ID: it returns the creators PGY recommends as similar, 4 a call at $0.04, page by page, usually a handful to a few dozen in all, each with ID, name, handle, categories, followers and rates. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Give a PGY creator ID and get the Xiaohongshu creators PGY recommends as similar: creator ID, name, handle, location, content categories | [`xiaohongshu.pgy.creators.related`](../apis/xiaohongshu/pgy/creators/related.md) | $0.04 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |
| Get a Xiaohongshu creator's follower count for each of the last 30 or 60 days, by PGY creator ID | [`xiaohongshu.pgy.creators.followers.history`](../apis/xiaohongshu/pgy/creators/followers/history.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What is the quickest way?

First find one creator you like with the PGY creator search, `xiaohongshu.pgy.creators.search`, by keyword; then widen out from them by likeness with this endpoint. It is the same recommendation as “similar creators” under a creator's PGY page.

PGY shows four a page, so a call gives four; the answer carries the next page's cursor until there is none.

## What can I look up after?

Each creator's ID goes straight to the profile and rates, `xiaohongshu.pgy.creators.get`; the audience, `xiaohongshu.pgy.creators.audience.get`; the follower trend, `xiaohongshu.pgy.creators.followers.history`; and the performance, `xiaohongshu.pgy.creators.metrics`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY similar creators, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.related 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

# Xiaohongshu PGY creator detail, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY similar creators: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.related 'id=5c0017ef6b58b740c92463fb' --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> taking this Xiaohongshu creator as the benchmark (an ID), find 12 similar creators and table them by followers and image note rate

## Read next

- [Xiaohongshu creator follower growth: followers day by day](xiaohongshu-creator-follower-growth.md)
- [Can PGY's find-creator filters be used through an API?](xiaohongshu-pgy-find-creator-filters-api.md)
- [Which values do PGY's creator filters take for category, feature, persona and location? The full list](xiaohongshu-pgy-filter-values.md)
- [Shortlisting Xiaohongshu beauty and skincare creators in bulk by category, followers, rate and CPM](xiaohongshu-beauty-skincare-creators.md)
- [Is a Xiaohongshu creator easy to reach and active? How to check](xiaohongshu-creator-easy-to-reach-active.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/find-similar-xiaohongshu-creators/
