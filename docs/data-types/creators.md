# Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY

Find creators by conditions and read their rates, audience, recent work and cost per view: DataXAPI has 29 such endpoints on 2 platforms, from $0.002 a call. One key for all of them, no login to any platform, errors are not charged, and a new account has a free trial with no card. People use them to shortlist creators in bulk, compare rates and check the quality of their followers.

## All endpoints and prices

| Platform | Endpoint | ID | Price |
|---|---|---|---|
| Xiaohongshu (RedNote) | [Xiaohongshu PGY keyword search index](../apis/xiaohongshu/pgy/keywords/history.md) | `xiaohongshu.pgy.keywords.history` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY related keywords](../apis/xiaohongshu/pgy/keywords/related.md) | `xiaohongshu.pgy.keywords.related` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY creator search](../apis/xiaohongshu/pgy/creators/search.md) | `xiaohongshu.pgy.creators.search` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY creator detail](../apis/xiaohongshu/pgy/creators/get.md) | `xiaohongshu.pgy.creators.get` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY creator audience profile](../apis/xiaohongshu/pgy/creators/audience/get.md) | `xiaohongshu.pgy.creators.audience.get` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY creator metrics](../apis/xiaohongshu/pgy/creators/metrics.md) | `xiaohongshu.pgy.creators.metrics` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY creator notes](../apis/xiaohongshu/pgy/creators/notes/list.md) | `xiaohongshu.pgy.creators.notes.list` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY creator follower history](../apis/xiaohongshu/pgy/creators/followers/history.md) | `xiaohongshu.pgy.creators.followers.history` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY similar creators](../apis/xiaohongshu/pgy/creators/related.md) | `xiaohongshu.pgy.creators.related` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY trending notes](../apis/xiaohongshu/pgy/notes/trending.md) | `xiaohongshu.pgy.notes.trending` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY creator costs and data summary](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | `xiaohongshu.pgy.creators.costs.metrics` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY creator follower summary](../apis/xiaohongshu/pgy/creators/followers/metrics.md) | `xiaohongshu.pgy.creators.followers.metrics` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY creator core figures history](../apis/xiaohongshu/pgy/creators/costs/history.md) | `xiaohongshu.pgy.creators.costs.history` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY note metrics](../apis/xiaohongshu/pgy/notes/get.md) | `xiaohongshu.pgy.notes.get` | $0.04 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY content search](../apis/xiaohongshu/pgy/posts/search.md) | `xiaohongshu.pgy.posts.search` | $0.035 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu PGY keyword overview](../apis/xiaohongshu/pgy/keywords/metrics.md) | `xiaohongshu.pgy.keywords.metrics` | $0.045 a call |
| Xiaohongshu (RedNote) | [Xiaohongshu livestream buyer search](../apis/xiaohongshu/pgy/live_creators/search.md) | `xiaohongshu.pgy.live_creators.search` | $0.045 a call |
| Douyin | [Douyin Xingtu creator rate card](../apis/douyin/xingtu/creators/rates/get.md) | `douyin.xingtu.creators.rates.get` | $0.04 a call |
| Douyin | [Douyin Xingtu creator search](../apis/douyin/xingtu/creators/search.md) | `douyin.xingtu.creators.search` | $0.004 a call |
| Douyin | [Douyin Xingtu creator profile](../apis/douyin/xingtu/creators/get.md) | `douyin.xingtu.creators.get` | $0.004 a call |
| Douyin | [Douyin Xingtu creator audience](../apis/douyin/xingtu/creators/audience/get.md) | `douyin.xingtu.creators.audience.get` | $0.004 a call |
| Douyin | [Douyin Xingtu creator metrics](../apis/douyin/xingtu/creators/metrics.md) | `douyin.xingtu.creators.metrics` | $0.004 a call |
| Douyin | [Douyin Xingtu creator video performance](../apis/douyin/xingtu/creators/videos/list.md) | `douyin.xingtu.creators.videos.list` | $0.004 a call |
| Douyin | [Douyin Xingtu creator content keywords](../apis/douyin/xingtu/creators/keywords/get.md) | `douyin.xingtu.creators.keywords.get` | $0.002 a call |
| Douyin | [Douyin Xingtu creator index scores](../apis/douyin/xingtu/creators/scores/get.md) | `douyin.xingtu.creators.scores.get` | $0.008 a call |
| Douyin | [Douyin Xingtu creator content mix](../apis/douyin/xingtu/creators/content_mix/get.md) | `douyin.xingtu.creators.content_mix.get` | $0.004 a call |
| Douyin | [Douyin Xingtu creator conversion](../apis/douyin/xingtu/creators/conversion/get.md) | `douyin.xingtu.creators.conversion.get` | $0.004 a call |
| Douyin | [Douyin Xingtu marketing calendar](../apis/douyin/xingtu/campaigns/list.md) | `douyin.xingtu.campaigns.list` | $0.004 a call |
| Douyin | [Douyin Xingtu video report: plays and completion rate](../apis/douyin/xingtu/videos/get.md) | `douyin.xingtu.videos.get` | $0.004 a call |

## What each one returns

- **Douyin Xingtu creator rate card**: Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled.
- **Xiaohongshu PGY keyword search index**: Get a keyword's day-by-day search index on Xiaohongshu over about the last three months, from the platform's creator marketplace, with each day's notes about the keyword and how often they were shown, read and engaged with.
- **Xiaohongshu PGY related keywords**: Get what people search on Xiaohongshu before and after a keyword, from the platform's creator marketplace, each with its place by relevance, its search index, the notes about it and their reads: for expanding a seed keyword.
- **Douyin Xingtu creator search**: Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender, or ordered by expected CPM, lowest first:Xingtu creator ID, name, location, content categories, followers.
- **Douyin Xingtu creator profile**: Get a Douyin creator's profile on Xingtu by Xingtu creator ID: name, location, content categories, followers, gender.
- **Douyin Xingtu creator audience**: Get who follows a Douyin creator, by Xingtu creator ID: followers and share in each segment by gender, age, province, city, city tier, interest, device, consumer group, purchase category and purchase amount.
- **Douyin Xingtu creator metrics**: Get how a Douyin creator's videos did over the last 30 or 90 days, by Xingtu creator ID: videos, median views, average likes, comments and shares, engagement and completion ratios, expected cost per thousand views and per interaction (in yuan).
- **Douyin Xingtu creator video performance**: Get a page of a Douyin creator's videos by Xingtu creator ID, newest first, with the figures Xingtu gives for each: views, likes, completion and engagement ratios, length.
- **Douyin Xingtu creator content keywords**: Get the words Xingtu takes from a few of a Douyin creator's recent videos, by Xingtu creator ID: about twenty, each with how many times it was counted (usually single digits).
- **Douyin Xingtu creator index scores**: Get the six scores Xingtu gives a Douyin creator, by Xingtu creator ID: the overall Xingtu score and those for reach, seeding, conversion, cooperation and value for money, each with the score, the average of comparable creators, the rank and how far from the top that rank is.
- **Douyin Xingtu creator content mix**: Get what a Douyin creator's recent videos are about, by Xingtu creator ID: the number of videos in each of the marketplace's content categories and their share.
- **Douyin Xingtu creator conversion**: Get how well a Douyin creator's product videos sell, by Xingtu creator ID: videos counted, their median views, products recommended, the bands that sales, sales per thousand views, product price, cost per click, product-link clicks and click rate fall in, and the categories of goods.
- **Douyin Xingtu marketing calendar**: Get the campaigns on Xingtu's marketing calendar over a span of time: platform events, e-commerce and seasonal moments, creative and industry campaigns, each with its name, description, kind, stage, sign-up period and running period.
- **Xiaohongshu PGY creator search**: Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note, estimated CPM, median reads and interactions of everyday and sponsored notes, image or video creators, content category, content feature, persona, where they are, gender, followers' gender and age, industry worked with lately.
- **Xiaohongshu PGY creator detail**: Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers, and in the full view what an image note and a video note cost, the least a note costs and whether each is open, sponsored notes in all and in the last 30 days, median reads and interactions, gender, content and persona tags, industries worked with, the agency (MCN) and likes and saves in all.
- **Xiaohongshu PGY creator audience profile**: Get who follows a Xiaohongshu creator, by PGY creator ID: the share of each segment by gender, age, province, city, interest and device, and the day the figures are of.
- **Xiaohongshu PGY creator metrics**: Get how a Xiaohongshu creator's everyday or sponsored notes did over the last 30 or 90 days, by PGY creator ID: notes and video notes, median impressions, reads, interactions and follows, engagement and completion ratios, the share of notes past 100 and 1,000 likes, the standing among comparable creators, and the share of impressions and reads from the explore feed, search, the following feed and other entry points.
- **Xiaohongshu PGY creator notes**: Get a page of a Xiaohongshu creator's notes by PGY creator ID (PGY's note cases), with the figures PGY gives for each: reads, likes, saves, shop visitors, whether it was sponsored and for which brand, and whether paid promotion sent it traffic.
- **Douyin Xingtu video report: plays and completion rate**: Get Xingtu's report on one Douyin video by ID or link: plays and engagement counts, plus the completion rate, interaction rate, length, the author's followers and the author's Xingtu creator ID (to look up the creator's rates and metrics next).
- **Xiaohongshu PGY creator follower history**: Get a Xiaohongshu creator's follower count for each of the last 30 or 60 days, by PGY creator ID, with the net gain over the period and that gain as a share.
- **Xiaohongshu PGY similar creators**: Give a PGY creator ID and get the Xiaohongshu creators PGY recommends as similar: creator ID, name, handle, location, content categories, followers, and in the full view what a note with them costs and median reads and interactions.
- **Xiaohongshu PGY trending notes**: Get the trending notes of PGY's content square: eight boards such as Xiaohongshu hot, product seeding, e-commerce promotion and PGY sponsored, the whole board or the notes about some words, over the last 3, 7, 14 or 30 days, image or video notes only if wanted.
- **Xiaohongshu PGY creator costs and data summary**: Get what a Xiaohongshu creator is expected to cost, by PGY creator ID: the estimated CPM, cost per interaction, cost per read and cost per shop visitor of an image note and of a video note, each with the share of comparable creators it beats.
- **Xiaohongshu PGY creator follower summary**: Get how much a Xiaohongshu creator's followers are worth, by PGY creator ID: followers and the net gain over 30 days, how many are active, engaged, reading and buying, each as a share of all followers and against comparable creators.
- **Xiaohongshu PGY creator core figures history**: Get a Xiaohongshu creator's core figures for each of the last 30 or 90 days, by PGY creator ID: CPM, CPE (cost per interaction), CPV (cost per read), cost per shop visitor, and the median impressions, reads, interactions and shop visitors of a note, with the same figures for the whole period.
- **Xiaohongshu PGY note metrics**: Get the figures PGY shows a brand for one Xiaohongshu note, by note ID: impressions, reads, likes, saves, comments, shares and the follows it brought, the brand it was reported for, the click-through band of the brand's components (comment area, text, bottom), and its title, text, pictures, time published and creator ID.
- **Xiaohongshu PGY content search**: Search the notes in Xiaohongshu's PGY (蒲公英) content square: title, type, date, reads and saves.
- **Xiaohongshu PGY keyword overview**: Read search interest, searchers, note counts, impressions, reads and 30-day changes for one term.
- **Xiaohongshu livestream buyer search**: Find up to 20 live shopping hosts per page with schedules, bookings, product slots and commissions.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu livestream buyer search, $0.045 a call
npx dataxapi call xiaohongshu.pgy.live_creators.search

# Douyin Xingtu creator rate card, $0.04 a call
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# Xiaohongshu livestream buyer search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.live_creators.search --pages 5 --max-spend 0.225 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

---

Prices as of 2026-12-30. All endpoints: [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-answers)
