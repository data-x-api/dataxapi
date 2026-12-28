# From a Douyin video link to its creator's Xingtu ID and rates

2 steps: douyin.xingtu.videos.get ($0.004) turns a video link into its author's Xingtu creator ID, ext.author_xingtu_id; douyin.xingtu.creators.rates.get then gives the rates. Only videos Xingtu has carry it, mostly those of Xingtu creators. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get Xingtu's report on one Douyin video by ID or link: plays and engagement counts, plus the completion rate, interaction rate, length | [`douyin.xingtu.videos.get`](../apis/douyin/xingtu/videos/get.md) | $0.004 a call |
| Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 a call |
| Get how a Douyin creator's videos did over the last 30 or 90 days, by Xingtu creator ID: videos, median views, average likes | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 a call |
| Get who follows a Douyin creator, by Xingtu creator ID: followers and share in each segment by gender, age, province, city, city tier | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 a call |
| Get the six scores Xingtu gives a Douyin creator, by Xingtu creator ID: the overall Xingtu score and those for reach, seeding, conversion | [`douyin.xingtu.creators.scores.get`](../apis/douyin/xingtu/creators/scores/get.md) | $0.008 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What link does it take?

Paste `url` as it is: a web link, one with modal_id, the phone share page, a v.douyin.com short link or the whole share text; with the video ID, use `id`. The same answer has the video's views, completion rate `ext.finish_rate`, engagement rate `ext.interaction_rate` and the author's Douyin uid, `ext.author_uid`.

## What else does the ID open?

The Xingtu creator ID goes straight to the reach figures, `douyin.xingtu.creators.metrics`, the audience, `douyin.xingtu.creators.audience.get`, and the Xingtu scores, `douyin.xingtu.creators.scores.get`. A video Xingtu does not have is answered as not found.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin Xingtu video report: plays and completion rate, $0.004 a call
npx dataxapi call douyin.xingtu.videos.get 'id=7667629259711844858'

# Douyin Xingtu creator rate card, $0.04 a call
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# Douyin Xingtu creator metrics, $0.004 a call
npx dataxapi call douyin.xingtu.creators.metrics 'id=6763236383382306828'
```

## What comes back

What `douyin.xingtu.videos.get` returned, recorded on 2026-11-06. The figures and dates are real; names and text are masked:

| Field | Result |
| --- | --- |
| Title or text | 植物园萌宠开心农场… |
| Author | 植… |
| Likes | 186 |
| Comments | 2 |
| Shares | 366 |
| Views | 45,902 |
| Posted (UTC) | 2026-07-28 17:17 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> for these 15 Douyin videos (links), find each author's Xingtu ID and list their integrated video rate and 30-day median views

## Read next

- [Does Douyin Xingtu have an API? What the official one reads, and how to read any creator](douyin-xingtu-api.md)
- [How do I filter Xingtu creators in bulk and see their rates?](douyin-xingtu-creators-bulk-filter.md)
- [Every figure on a Douyin Xingtu creator page: can an API get it? Field by field](douyin-xingtu-creator-page-fields.md)
- [Finding Xingtu creators by CPM: the Douyin creators that cost least a thousand views](douyin-xingtu-find-creators-by-cpm.md)
- [Creator (KOL) data from Douyin and Xiaohongshu: profiles, posts and rates](douyin-xiaohongshu-creator-data.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-video-to-xingtu-creator/
