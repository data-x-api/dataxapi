# Are a Xiaohongshu creator's followers real? Active, reading and buying followers

Call xiaohongshu.pgy.creators.followers.metrics with the creator's PGY ID, at $0.04 a call: it returns the followers and the net gain over 30 days, and how many are active, engaged, reading and buying, each as a share of all followers and against comparable creators. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get how much a Xiaohongshu creator's followers are worth, by PGY creator ID: followers and the net gain over 30 days, how many are active | [`xiaohongshu.pgy.creators.followers.metrics`](../apis/xiaohongshu/pgy/creators/followers/metrics.md) | $0.04 a call |
| Get who follows a Xiaohongshu creator, by PGY creator ID: the share of each segment by gender, age, province, city, interest and device | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 a call |
| Get a Xiaohongshu creator's follower count for each of the last 30 or 60 days, by PGY creator ID | [`xiaohongshu.pgy.creators.followers.history`](../apis/xiaohongshu/pgy/creators/followers/history.md) | $0.04 a call |
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does each kind mean?

Each has a `…_share` (of all followers, 0 to 1); the first three also have a `…_percentile` (the share of comparable creators it beats).

| Field | What it is |
| --- | --- |
| `active_followers` | Followers active on Xiaohongshu in the last 28 days |
| `engaged_followers` | Followers who interacted with the creator's notes in the last 30 days |
| `reading_followers` | Followers who read the creator's notes in the last 30 days |
| `buying_followers` | Followers who bought something on Xiaohongshu in the last 30 days |

## How does it help choose creators?

A creator with a low share of active and of reading followers has followers gathered long ago or bought, which a campaign will not reach; for sales, read the share of buying followers. Who the followers are (gender, age, place) is `xiaohongshu.pgy.creators.audience.get`; the daily gain is `xiaohongshu.pgy.creators.followers.history`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator follower summary, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.followers.metrics 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator audience profile, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.audience.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator follower history, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.followers.history 'id=5c0017ef6b58b740c92463fb'
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> for these 30 Xiaohongshu creators (IDs), list the share of active and of reading followers and mark those under 30% on both

## Read next

- [Xiaohongshu creator follower growth: followers day by day](xiaohongshu-creator-follower-growth.md)
- [Choosing Xiaohongshu creators in bulk: building a creator list by API](xiaohongshu-kol-selection-api.md)
- [How to find Xiaohongshu creators similar to one you like](find-similar-xiaohongshu-creators.md)
- [Every figure on a Xiaohongshu PGY creator page: can an API get it? Field by field](xiaohongshu-pgy-creator-page-fields.md)
- [Creator (KOL) data from Douyin and Xiaohongshu: profiles, posts and rates](douyin-xiaohongshu-creator-data.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-creator-follower-quality/
