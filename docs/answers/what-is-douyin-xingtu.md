# What is Douyin Xingtu?

Xingtu (巨量星图, xingtu.cn) is Douyin's own marketplace for sponsored content, where brands and agencies find creators, see their rates and figures, and place orders. DataXAPI reads creators' Xingtu profiles, rate cards, audiences, performance and scores by Xingtu creator ID. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |
| Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 a call |
| Get how a Douyin creator's videos did over the last 30 or 90 days, by Xingtu creator ID: videos, median views, average likes | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 a call |
| Get who follows a Douyin creator, by Xingtu creator ID: followers and share in each segment by gender, age, province, city, city tier | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 a call |
| Get a Douyin creator's profile on Xingtu by Xingtu creator ID: name, location, content categories, followers, gender | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 a call |
| Get the six scores Xingtu gives a Douyin creator, by Xingtu creator ID: the overall Xingtu score and those for reach, seeding, conversion | [`douyin.xingtu.creators.scores.get`](../apis/douyin/xingtu/creators/scores/get.md) | $0.008 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What it is and who uses it

Its home page calls it the service platform of Douyin's marketing ecosystem. It serves four kinds of users: clients (brands and agencies), creators, MCNs (the agencies creators sign with) and service providers. It is run by Wuhan Juliang Xingtu Technology Co., Ltd. (武汉巨量星图科技有限公司), and its settlement rules count Douyin, Xigua Video, Douyin Huoshan and Toutiao among its main apps.

## Rates and fees

Creators set their own rates, or their MCN sets them. A rate can be changed to take effect at once once a month, or without limit to take effect on the 1st of next month; a rate below half of the platform's suggested rate may not take effect.

Since 2026-08-18 a short video's fixed rate is no longer one of three by length but one of two by how far the work is made for the brand: the former 21–60 second rate became the **integrated video** rate (植入视频), the former over-60 second rate the **custom video** rate (定制视频). The notice does not say what became of the 1–20 second rate.

Xingtu charges clients a service fee of 5% on assigned, co-creation and recruitment tasks and 10% on submission tasks, and creators 5%, or 3% for an MCN.

## What its figures mean

After a task, its help centre defines CPM as the task amount over views, times 1,000; CPE as the task amount over likes plus comments plus shares; and completion rate as complete plays over plays. Figures are updated until the 45th day after the video is published.

Before a task, the expected CPM is worked out from the creator's latest rate and recent expected views. As its in-page help puts it, the expected views leave out traffic bought with ads, and the engagement rate is interactions over views across all of the last 30 days' videos, sponsored or not.

## What you can get through DataXAPI

`douyin.xingtu.creators.search` finds creators by words in their name and gives the Xingtu creator ID the others take. `douyin.xingtu.creators.rates.get` gives the rate and settlement of each kind of work; `douyin.xingtu.creators.metrics` the last 30 or 90 days' median views, engagement and completion rates and expected CPM and CPE; `douyin.xingtu.creators.audience.get` who follows the creator; `douyin.xingtu.creators.scores.get` the six Xingtu scores.

The rate fields are named by Xingtu's two rates: `ext.rate_integrated` and `cpe_integrated` are of the integrated video, `ext.rate_custom` and `cpe_custom` of the custom video.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin Xingtu creator search, $0.004 a call
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# Douyin Xingtu creator rate card, $0.04 a call
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# Douyin Xingtu creator metrics, $0.004 a call
npx dataxapi call douyin.xingtu.creators.metrics 'id=6763236383382306828'

# Douyin Xingtu creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-10-29.

- [Xingtu: home page](https://www.xingtu.cn/)
- [Xingtu help centre: settlement and service fees](https://www.xingtu.cn/help-center/demander/133056)
- [Xingtu help centre: rate types renamed](https://www.xingtu.cn/help-center/author/208549)
- [Xingtu help centre: setting rates](https://www.xingtu.cn/help-center/author/113055)
- [Xingtu help centre: post-campaign figures](https://www.xingtu.cn/help-center/demander/115182)
- [Xingtu help centre: expected CPM](https://www.xingtu.cn/help-center/demander/114908)
- Xingtu in-page help (expected figures)

## Read next

- [Does Douyin Xingtu have an API? What the official one reads, and how to read any creator](douyin-xingtu-api.md)
- [How do I filter Xingtu creators in bulk and see their rates?](douyin-xingtu-creators-bulk-filter.md)
- [Xingtu integrated and custom video rates: the difference, and getting them by API](douyin-xingtu-integrated-vs-custom-rate.md)
- [From a Douyin video link to its creator's Xingtu ID and rates](douyin-video-to-xingtu-creator.md)
- [Every figure on a Douyin Xingtu creator page: can an API get it? Field by field](douyin-xingtu-creator-page-fields.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/what-is-douyin-xingtu/
