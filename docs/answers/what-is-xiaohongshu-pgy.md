# What is Xiaohongshu PGY?

PGY (蒲公英, Pugongying, pgy.xiaohongshu.com) is Xiaohongshu (RedNote)'s own platform for sponsored notes and live-stream deals, where brands find creators, see their rates and place orders. DataXAPI reads PGY creators' rates, audiences and note figures, and its keyword search index. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Get who follows a Xiaohongshu creator, by PGY creator ID: the share of each segment by gender, age, province, city, interest and device | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 a call |
| Get how a Xiaohongshu creator's everyday or sponsored notes did over the last 30 or 90 days, by PGY creator ID: notes and video notes | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 a call |
| Get a page of a Xiaohongshu creator's notes by PGY creator ID (PGY's note cases), with the figures PGY gives for each: reads, likes, saves | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 a call |
| Get a keyword's day-by-day search index on Xiaohongshu over about the last three months, from the platform's creator marketplace | [`xiaohongshu.pgy.keywords.history`](../apis/xiaohongshu/pgy/keywords/history.md) | $0.04 a call |
| Get what people search on Xiaohongshu before and after a keyword, from the platform's creator marketplace, each with its place by relevance | [`xiaohongshu.pgy.keywords.related`](../apis/xiaohongshu/pgy/keywords/related.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What it is and who uses it

Its page calls it Xiaohongshu's official platform for content seeding and live-stream collaboration (种草, seeding, is a recommendation that plants the wish to buy). Its own guide calls it the first stop for content seeding: for creators, a main way to earn; for clients, the place to find creators and place sponsored and e-commerce deals.

A brand first applies for a Xiaohongshu professional account, paying a 600 yuan review fee, then signs in to PGY.

## Rates and fees

A custom order is settled as the creator's fixed rate plus a 10% platform service fee: the guide's example is a 10,000 yuan rate and a 1,000 yuan fee. The creator decides within 72 hours whether to take it. Image notes and video notes are priced apart.

As its in-page help puts it, the fee is 10% in the standard mode, 10% plus a boost amount you set in the boost mode, 20% in the performance mode, and 10% for batch orders.

## What its figures mean

As its in-page help puts it: median reads, impressions and interactions are the middle values over the last 30 days' everyday notes, and an interaction is a like, save, comment, share or follow. Estimated CPM, price per read and price per interaction are worked out from the rate and those medians, counting natural traffic only, and are marked for reference only.

After an order, CPE is all ad spend on the note, once used as ad material, over its interactions; the engagement rate is all interactions over all reads, natural and paid. The keyword search index in its content square is based on the total precise searches for the keyword over the last 90 days: the higher, the hotter.

## What you can get through DataXAPI

`xiaohongshu.pgy.creators.search` finds creators by what they write about and gives the PGY creator ID the others take; in the full view it adds the image-note and video-note rates and median reads and interactions. `xiaohongshu.pgy.creators.audience.get` gives who follows a creator; `xiaohongshu.pgy.creators.metrics` the last 30 or 90 days' medians and engagement rate; `xiaohongshu.pgy.creators.notes.list` the creator's notes, with whether each was sponsored.

`xiaohongshu.pgy.keywords.history` gives a keyword's daily search index over about the last three months, with each day's notes, impressions, reads and interactions; `xiaohongshu.pgy.keywords.related` what people search before and after it.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

# Xiaohongshu PGY creator audience profile, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.audience.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator metrics, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.metrics 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- [PGY help: platform guide](https://pgy.xiaohongshu.com/help/detail?id=97e5a307cc23aeefc7295c76926088c6&userType=4)
- [PGY help: how brands join](https://pgy.xiaohongshu.com/help/detail?id=c4e10279f2ce851959aa47e3eca8f449&userType=4)
- [PGY help: custom orders and fees](https://pgy.xiaohongshu.com/help/detail?id=eb3150fa550d424459f8838a77c7e433&userType=4)
- [PGY in-page help (service fees by mode)](https://fe-static.xhscdn.com/formula-static/pgy-pc/public/resource/js/index~16.16d3b402.js)
- [PGY in-page help (medians and estimates)](https://fe-static.xhscdn.com/formula-static/pgy-pc/public/resource/js/index~10.210fc0a2.js)
- [PGY in-page help (post-campaign figures)](https://fe-static.xhscdn.com/formula-static/pgy-pc/public/resource/js/async/3273.8b65719f.js)
- [PGY in-page help (keyword search index)](https://fe-static.xhscdn.com/formula-static/pgy-pc/public/resource/js/async/4261.c8bd5f4d.js)

## Read next

- [How do I export Xiaohongshu PGY creators in bulk?](export-xiaohongshu-pgy-creators.md)
- [Where a Xiaohongshu creator's notes get their traffic: explore, search, following](xiaohongshu-note-traffic-sources.md)
- [Organic and promoted traffic on PGY notes: how to read organic reads alone](xiaohongshu-pgy-organic-vs-promoted-reads.md)
- [How to shortlist Xiaohongshu tech and gadget creators in bulk](xiaohongshu-tech-creators.md)
- [How do I collect the numbers of many Xiaohongshu notes after a campaign?](collect-xiaohongshu-note-metrics-after-campaign.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/what-is-xiaohongshu-pgy/
