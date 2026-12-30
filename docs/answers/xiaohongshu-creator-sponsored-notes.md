# How to list only a Xiaohongshu creator's sponsored notes

1 call: xiaohongshu.pgy.creators.notes.list with tab=sponsored lists a creator's sponsored notes with the brand, reads, likes and saves, at $0.04 a page. tab=cross_domain gives the cross-domain sponsored notes alone, those with shop visitors. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a page of a Xiaohongshu creator's notes by PGY creator ID (PGY's note cases), with the figures PGY gives for each: reads, likes, saves | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 a call |
| Get the figures PGY shows a brand for one Xiaohongshu note, by note ID: impressions, reads, likes, saves, comments | [`xiaohongshu.pgy.notes.get`](../apis/xiaohongshu/pgy/notes/get.md) | $0.04 a call |
| Get how a Xiaohongshu creator's everyday or sponsored notes did over the last 30 or 90 days, by PGY creator ID: notes and video notes | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 a call |
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What else can I choose?

`sort` `latest` (the default), `most_read` or `most_engaged`; `feature_tag` and `category` narrow by content feature or category, written as the creator detail gives them. `type` gives image or video notes alone, but only with `tab=all`.

Each note's `brand` is the brand, with `is_sponsored` true; a cross-domain note's `metrics.shop_visits` is the visitors it brought to the brand's shop. The distinct `brand` of all of a creator's sponsored notes is the list of brands they worked with.

## And one sponsored note's impressions and follows?

Pass the note's `id` to PGY note metrics, `xiaohongshu.pgy.notes.get`, at $0.04 a note: impressions, reads, likes, saves, comments, shares, the follows it brought and the brand it was reported for. The creator's sponsored figures overall are `xiaohongshu.pgy.creators.metrics` with `tab=sponsored`.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator notes, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY note metrics, $0.04 a call
npx dataxapi call xiaohongshu.pgy.notes.get 'id=6a20edfa0000000021020951'

# Xiaohongshu PGY creator metrics, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.metrics 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator notes: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb' --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> list the recent sponsored notes of these 10 Xiaohongshu creators (IDs), grouped by brand, and show who has worked for skincare brands

## Read next

- [Which creators has a competitor paid on Xiaohongshu? Working back from reported sponsored notes](xiaohongshu-competitor-sponsored-creators.md)
- [How do I collect the numbers of many Xiaohongshu notes after a campaign?](collect-xiaohongshu-note-metrics-after-campaign.md)
- [Where a Xiaohongshu creator's notes get their traffic: explore, search, following](xiaohongshu-note-traffic-sources.md)
- [Organic and promoted traffic on PGY notes: how to read organic reads alone](xiaohongshu-pgy-organic-vs-promoted-reads.md)
- [A Xiaohongshu sponsored note's campaign figures (impressions, reads, follows) by API](xiaohongshu-sponsored-note-campaign-report.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-creator-sponsored-notes/
