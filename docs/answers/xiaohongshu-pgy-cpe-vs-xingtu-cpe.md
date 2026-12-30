# What is CPE on Xiaohongshu PGY and on Douyin Xingtu?

Both are a cost per engagement, but they divide different amounts. PGY's post-campaign CPE divides all the ad spend on a note by its interactions; Xingtu's divides the task amount by likes, comments and shares. The two figures are not to be compared directly. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get how a Xiaohongshu creator's everyday or sponsored notes did over the last 30 or 90 days, by PGY creator ID: notes and video notes | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Get how a Douyin creator's videos did over the last 30 or 90 days, by Xingtu creator ID: videos, median views, average likes | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 a call |
| Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## The two definitions

On Xingtu, Douyin's creator marketplace, the help centre defines a finished task's CPE as the task amount over likes plus comments plus shares, and its CPM as the task amount over views, times 1,000. Before a campaign it shows an expected CPE, worked out from the rate, the expected views and the recent engagement rate, as its in-page help puts it.

On PGY (蒲公英), Xiaohongshu's creator marketplace, the in-page help defines the post-campaign CPE as all ad spend on the note, once it is used as ad material, over its interactions. For its medians it counts an interaction as a like, save, comment, share or follow.

|  | Xingtu | PGY |
| --- | --- | --- |
| Divides | The task amount | All ad spend on the note |
| By | Likes + comments + shares | Interactions |
| Where defined | Help centre | In-page help |

## What DataXAPI returns

`douyin.xingtu.creators.metrics` returns Xingtu's expected figures for a creator: `cpe_integrated`, `cpe_custom`, `cpm_integrated` and `cpm_custom`, in the `currency` given. They follow Xingtu's two rates: since 2026-08-18 Xingtu calls the former 21–60 second rate 植入视频 (integrated video) and the former over-60 second rate 定制视频 (custom video).

The PGY endpoints return no CPE. `xiaohongshu.pgy.creators.metrics` gives the `engagement_rate` and median interactions of a creator's everyday notes; `xiaohongshu.pgy.creators.search` in the full view gives the rates (`ext.rate_image_note`, `ext.rate_video_note`) and `ext.median_engagements`. Neither marketplace's post-campaign CPE of your own orders is read here.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator metrics, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.metrics 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

# Douyin Xingtu creator metrics, $0.004 a call
npx dataxapi call douyin.xingtu.creators.metrics 'id=6763236383382306828'

# Xiaohongshu PGY creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- [Xingtu help centre: post-campaign figures](https://www.xingtu.cn/help-center/demander/115182)
- [Xingtu help centre: rate types renamed](https://www.xingtu.cn/help-center/author/208549)
- Xingtu in-page help (expected CPE)
- [PGY in-page help (post-campaign CPE)](https://fe-static.xhscdn.com/formula-static/pgy-pc/public/resource/js/async/3273.8b65719f.js)
- [PGY in-page help (medians and interactions)](https://fe-static.xhscdn.com/formula-static/pgy-pc/public/resource/js/index~10.210fc0a2.js)

## Read next

- [Creator (KOL) data from Douyin and Xiaohongshu: profiles, posts and rates](douyin-xiaohongshu-creator-data.md)
- [Finding Xingtu creators by CPM: the Douyin creators that cost least a thousand views](douyin-xingtu-find-creators-by-cpm.md)
- [Where a Xiaohongshu creator's notes get their traffic: explore, search, following](xiaohongshu-note-traffic-sources.md)
- [Organic and promoted traffic on PGY notes: how to read organic reads alone](xiaohongshu-pgy-organic-vs-promoted-reads.md)
- [Xingtu integrated and custom video rates: the difference, and getting them by API](douyin-xingtu-integrated-vs-custom-rate.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-pgy-cpe-vs-xingtu-cpe/
