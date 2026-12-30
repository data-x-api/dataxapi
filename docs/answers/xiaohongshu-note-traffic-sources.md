# Where a Xiaohongshu creator's notes get their traffic: explore, search, following

1 call ($0.04) to xiaohongshu.pgy.creators.metrics gives the shares of a creator's impressions and reads from explore, search, following, note pages, nearby and elsewhere. Each set adds up to 1, over the last 30 or 90 days. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get how a Xiaohongshu creator's everyday or sponsored notes did over the last 30 or 90 days, by PGY creator ID: notes and video notes | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 a call |
| Get a page of a Xiaohongshu creator's notes by PGY creator ID (PGY's note cases), with the figures PGY gives for each: reads, likes, saves | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How do I read the fields?

`traffic_sources.impressions` and `traffic_sources.reads` each hold `homefeed` (explore feed), `search`, `follow` (following feed), `detail` (note pages), `nearby` and `other`. `window` `30d` or `90d`, `tab` `everyday` or `sponsored`.

A large share from search means people look the notes up, good for lasting seeding; a large share from the explore feed means the recommendations carry them.

## And long-term notes?

With `view=full`, `long_term` gives the notes published about half a year back: the reads of their “recent” and “long-term” parts, the standing among peers, and where each part's reads came from (explore, search, profile, following, other). Long-term reads mostly from search mean the notes are still searched for.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator metrics, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.metrics 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator notes, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

# Xiaohongshu PGY creator notes: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb' --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> compare the share of reads from search over the last 30 days for these 10 Xiaohongshu creators (IDs) and pick the 3 with the most

## Read next

- [Organic and promoted traffic on PGY notes: how to read organic reads alone](xiaohongshu-pgy-organic-vs-promoted-reads.md)
- [How do I collect the numbers of many Xiaohongshu notes after a campaign?](collect-xiaohongshu-note-metrics-after-campaign.md)
- [How do I export Xiaohongshu PGY creators in bulk?](export-xiaohongshu-pgy-creators.md)
- [How to shortlist Xiaohongshu tech and gadget creators in bulk](xiaohongshu-tech-creators.md)
- [How do I export all of a Xiaohongshu creator's notes to Excel?](export-xiaohongshu-creator-notes-excel.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-note-traffic-sources/
