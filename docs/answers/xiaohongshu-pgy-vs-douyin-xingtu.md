# Xiaohongshu PGY or Douyin Xingtu: how they differ, and their creator data side by side

2 platforms, each its own: PGY is Xiaohongshu's creator collaboration platform and Xingtu Douyin's, and their rates, CPMs and audiences are counted differently. Both can be read by creator ID: a PGY creator at $0.04 a call, a Xingtu creator at $0.004; the table below sets their fields side by side. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |
| Get a Douyin creator's profile on Xingtu by Xingtu creator ID: name, location, content categories, followers, gender | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |
| Get what a Xiaohongshu creator is expected to cost, by PGY creator ID: the estimated CPM, cost per interaction | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 a call |
| Get how a Douyin creator's videos did over the last 30 or 90 days, by Xingtu creator ID: videos, median views, average likes | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 a call |
| Get who follows a Xiaohongshu creator, by PGY creator ID: the share of each segment by gender, age, province, city, interest and device | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 a call |
| Get who follows a Douyin creator, by Xingtu creator ID: followers and share in each segment by gender, age, province, city, city tier | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 a call |
| Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How do their figures match up?

| What | Xiaohongshu PGY | Douyin Xingtu |
| --- | --- | --- |
| Find creators | `xiaohongshu.pgy.creators.search`: by words of the notes or by filters alone, with many filters (category, persona, location, industry…) | `douyin.xingtu.creators.search`: by a word of the name, filtering by followers, expected CPM and gender |
| Rates | Image and video note rates (`ext.rate_image_note`, `ext.rate_video_note`) | Integrated and custom video rates (`ext.rate_integrated`, `ext.rate_custom`); every kind of work in `douyin.xingtu.creators.rates.get` |
| CPM, CPE | Estimated CPM, cost per interaction and per read (`xiaohongshu.pgy.creators.costs.metrics`) | Expected CPM and CPE by views (`douyin.xingtu.creators.metrics`) |
| Audience | Gender, age, province, city, interest, device, as shares (`xiaohongshu.pgy.creators.audience.get`) | Also city tier, consumer groups, categories and amounts bought, as counts and shares (`douyin.xingtu.creators.audience.get`) |
| Content figures | Median impressions, reads and interactions of everyday and sponsored notes, apart (`tab`) | Median views, engagement and completion of all videos; sponsored ones not apart |
| Brands worked with | `xiaohongshu.pgy.creators.notes.list` with `tab=sponsored`, each with the brand | The platform does not mark sponsored videos: cannot be had |

## Can the two CPMs be compared directly?

Not directly: PGY counts note reads or impressions and Xingtu video views, and a read is not a view. Comparing creators within one platform means more. How the two CPEs differ: [PGY CPE and Xingtu CPE](xiaohongshu-pgy-cpe-vs-xingtu-cpe.md).

## Where are both sides field by field?

Each has a page going through its creator page figure by figure, naming the endpoint and field. Every figure is the platform's on the day it is read; a failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator detail, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# Douyin Xingtu creator profile, $0.004 a call
npx dataxapi call douyin.xingtu.creators.get 'id=6763236383382306828'

# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

# Xiaohongshu PGY creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> for one skincare brand, find 20 creators on each of Xiaohongshu (PGY, category 护肤) and Douyin (Xingtu, 护肤 in the name), and list each side's rates, CPM and share of female followers

## Read next

- [Creator (KOL) data from Douyin and Xiaohongshu: profiles, posts and rates](douyin-xiaohongshu-creator-data.md)
- [How do I filter Xingtu creators in bulk and see their rates?](douyin-xingtu-creators-bulk-filter.md)
- [Does Douyin Xingtu have an API? What the official one reads, and how to read any creator](douyin-xingtu-api.md)
- [Xingtu integrated and custom video rates: the difference, and getting them by API](douyin-xingtu-integrated-vs-custom-rate.md)
- [Choosing Xiaohongshu creators in bulk: building a creator list by API](xiaohongshu-kol-selection-api.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/xiaohongshu-pgy-vs-douyin-xingtu/
