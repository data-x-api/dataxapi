# Xiaohongshu creator follower growth: followers day by day

Call xiaohongshu.pgy.creators.followers.history with the creator's PGY ID, at $0.04 a call: it returns the follower count of each of the last 30 or 60 days, with the net gain over the period and that gain as a share. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a Xiaohongshu creator's follower count for each of the last 30 or 60 days, by PGY creator ID | [`xiaohongshu.pgy.creators.followers.history`](../apis/xiaohongshu/pgy/creators/followers/history.md) | $0.04 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |
| Get who follows a Xiaohongshu creator, by PGY creator ID: the share of each segment by gender, age, province, city, interest and device | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What comes back?

The figures are those of the follower trend on the creator's PGY page, the same curve the PGY dashboard shows.

| Field | What it is |
| --- | --- |
| `points` | The follower count day by day, oldest first |
| `gained` | Net followers gained over the period; negative when followers were lost |
| `growth` | The gain as a share of the followers at the start: 0.01 is 1% more |
| `days` | How many days: ask with `window` `30d` or `60d`, 30 by default |

## What is it good for?

Before choosing a creator, see whether they are still growing. A day that jumps or drops a lot is often one note that took off, a campaign, or followers bought or cleared. After a campaign, compare the growth before and after.

Take the creator ID from the PGY creator search, `xiaohongshu.pgy.creators.search`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator follower history, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.followers.history 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

# Xiaohongshu PGY creator detail, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> find 5 Xiaohongshu creators about coffee and table their follower growth over the last 30 days, marking any day of a sudden jump

## Read next

- [How to find Xiaohongshu creators similar to one you like](find-similar-xiaohongshu-creators.md)
- [Are a Xiaohongshu creator's followers real? Active, reading and buying followers](xiaohongshu-creator-follower-quality.md)
- [Which values do PGY's creator filters take for category, feature, persona and location? The full list](xiaohongshu-pgy-filter-values.md)
- [Choosing Xiaohongshu creators in bulk: building a creator list by API](xiaohongshu-kol-selection-api.md)
- [Shortlisting Xiaohongshu beauty and skincare creators in bulk by category, followers, rate and CPM](xiaohongshu-beauty-skincare-creators.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-creator-follower-growth/
