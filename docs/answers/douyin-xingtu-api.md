# Does Douyin Xingtu have an API? What the official one reads, and how to read any creator

2 kinds of API: Ocean Engine's open platform has Xingtu endpoints that, with the account's authorisation, read a client's own tasks, orders and post-campaign reports. To read any creator's rates, audience and figures, DataXAPI has 11 Xingtu endpoints for creators and videos, the search at $0.004 a page, with no authorisation. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |
| Get a Douyin creator's profile on Xingtu by Xingtu creator ID: name, location, content categories, followers, gender | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 a call |
| Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 a call |
| Get how a Douyin creator's videos did over the last 30 or 90 days, by Xingtu creator ID: videos, median views, average likes | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 a call |
| Get who follows a Douyin creator, by Xingtu creator ID: followers and share in each segment by gender, age, province, city, city tier | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 a call |
| Get the six scores Xingtu gives a Douyin creator, by Xingtu creator ID: the overall Xingtu score and those for reach, seeding, conversion | [`douyin.xingtu.creators.scores.get`](../apis/douyin/xingtu/creators/scores/get.md) | $0.008 a call |
| Get Xingtu's report on one Douyin video by ID or link: plays and engagement counts, plus the completion rate, interaction rate, length | [`douyin.xingtu.videos.get`](../apis/douyin/xingtu/videos/get.md) | $0.004 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What does the official Xingtu API do?

Ocean Engine's open platform documents a Xingtu section; it takes OAuth authorisation and reads the authorising account's own data: the Xingtu account and its funds, the client's tasks and their orders, and the orders' post-campaign and audience reports. We saw no endpoint there for reading any creator's rates or figures by conditions.

## Which endpoints read any creator?

Each call reads Xingtu's figures of the day; a failed call is not charged. Which field holds each figure of a creator page is on the answer that goes through it.

| What | Endpoint |
| --- | --- |
| Find creators, get the Xingtu creator ID | `douyin.xingtu.creators.search` |
| Profile; rates and expected CPM for up to 50 at once | `douyin.xingtu.creators.get` |
| Each kind of work's rate | `douyin.xingtu.creators.rates.get` |
| Reach, expected CPM and CPE | `douyin.xingtu.creators.metrics` |
| Audience | `douyin.xingtu.creators.audience.get` |
| Xingtu scores | `douyin.xingtu.creators.scores.get` |
| Xingtu's report on a video | `douyin.xingtu.videos.get` |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin Xingtu creator search, $0.004 a call
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# Douyin Xingtu creator profile, $0.004 a call
npx dataxapi call douyin.xingtu.creators.get 'id=6763236383382306828'

# Douyin Xingtu creator rate card, $0.04 a call
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# Douyin Xingtu creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out result.json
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

> find female Xingtu creators with 健身 in the name and 100,000 to 500,000 followers, and table each one's integrated video rate, expected CPM and followers' ages

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-11.

- [Ocean Engine open platform: developer documents](https://open.oceanengine.com/labels)
- [Ocean Engine open platform: home (Xingtu abilities)](https://open.oceanengine.com/)

## Read next

- [From a Douyin video link to its creator's Xingtu ID and rates](douyin-video-to-xingtu-creator.md)
- [How do I filter Xingtu creators in bulk and see their rates?](douyin-xingtu-creators-bulk-filter.md)
- [Every figure on a Douyin Xingtu creator page: can an API get it? Field by field](douyin-xingtu-creator-page-fields.md)
- [Xingtu integrated and custom video rates: the difference, and getting them by API](douyin-xingtu-integrated-vs-custom-rate.md)
- [Xiaohongshu PGY or Douyin Xingtu: how they differ, and their creator data side by side](xiaohongshu-pgy-vs-douyin-xingtu.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-xingtu-api/
