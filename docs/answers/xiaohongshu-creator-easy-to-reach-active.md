# Is a Xiaohongshu creator easy to reach and active? How to check

1 call ($0.04) to xiaohongshu.pgy.creators.costs.metrics gives the 48-hour reply rate to invitations, the active days of the last 7 and PGY's marks for both. The marks are “easy to reach” and “active”; the same answer gives the notes published in the last 30 days. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get what a Xiaohongshu creator is expected to cost, by PGY creator ID: the estimated CPM, cost per interaction | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 a call |
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which fields?

“Easy to reach” and “active” are the two marks beside the invitation reply rate and the active days on the creator's PGY page.

| Field | What it is |
| --- | --- |
| `invite_reply_rate` | Share of invitations answered within 48 hours, 0 to 1 |
| `easy_to_reach` | Whether PGY marks the creator “easy to reach” |
| `active_days_7d` | Active days of the last 7 |
| `is_active` | Whether PGY marks the creator “active” |
| `notes_30d` | Notes published in the last 30 days, everyday and sponsored alike |

## How does it help choose?

When choosing in bulk, first drop those with a low `invite_reply_rate` and few active days, which saves rounds of invitations; then check whether they take sponsorship, with `ext.accepts_sponsorship` of the creator detail, `xiaohongshu.pgy.creators.get` (with `view=full`).

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator costs and data summary, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.costs.metrics 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator detail, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

# Xiaohongshu PGY creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> for these 40 Xiaohongshu creators (IDs), list the invitation reply rate, active days of the last 7 and notes of the last 30 days, and keep those both easy to reach and active

## Read next

- [Shortlisting Xiaohongshu beauty and skincare creators in bulk by category, followers, rate and CPM](xiaohongshu-beauty-skincare-creators.md)
- [Xiaohongshu creator CPM, cost per engagement and cost per read: how to look them up](xiaohongshu-creator-cpm-cost.md)
- [Can PGY's find-creator filters be used through an API?](xiaohongshu-pgy-find-creator-filters-api.md)
- [Which values do PGY's creator filters take for category, feature, persona and location? The full list](xiaohongshu-pgy-filter-values.md)
- [Choosing Xiaohongshu creators in bulk: building a creator list by API](xiaohongshu-kol-selection-api.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-creator-easy-to-reach-active/
