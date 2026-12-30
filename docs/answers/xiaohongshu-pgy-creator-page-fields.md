# Every figure on a Xiaohongshu PGY creator page: can an API get it? Field by field

9 endpoints by PGY creator ID give the figures of a creator's PGY page module by module, at $0.04 a call each; the tables below name the field of each. They cover the profile and rates, the data summary by scale and by cost, service, growth, the core figures trend, note performance, followers and note cases. Which of the creator square's filters work is said too; live-stream creators' figures cannot be had at present. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |
| Get what a Xiaohongshu creator is expected to cost, by PGY creator ID: the estimated CPM, cost per interaction | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 a call |
| Get a Xiaohongshu creator's core figures for each of the last 30 or 90 days, by PGY creator ID: CPM, CPE (cost per interaction) | [`xiaohongshu.pgy.creators.costs.history`](../apis/xiaohongshu/pgy/creators/costs/history.md) | $0.04 a call |
| Get how a Xiaohongshu creator's everyday or sponsored notes did over the last 30 or 90 days, by PGY creator ID: notes and video notes | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 a call |
| Get how much a Xiaohongshu creator's followers are worth, by PGY creator ID: followers and the net gain over 30 days, how many are active | [`xiaohongshu.pgy.creators.followers.metrics`](../apis/xiaohongshu/pgy/creators/followers/metrics.md) | $0.04 a call |
| Get a Xiaohongshu creator's follower count for each of the last 30 or 60 days, by PGY creator ID | [`xiaohongshu.pgy.creators.followers.history`](../apis/xiaohongshu/pgy/creators/followers/history.md) | $0.04 a call |
| Get who follows a Xiaohongshu creator, by PGY creator ID: the share of each segment by gender, age, province, city, interest and device | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 a call |
| Get a page of a Xiaohongshu creator's notes by PGY creator ID (PGY's note cases), with the figures PGY gives for each: reads, likes, saves | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 a call |
| Get the figures PGY shows a brand for one Xiaohongshu note, by note ID: impressions, reads, likes, saves, comments | [`xiaohongshu.pgy.notes.get`](../apis/xiaohongshu/pgy/notes/get.md) | $0.04 a call |
| Give a PGY creator ID and get the Xiaohongshu creators PGY recommends as similar: creator ID, name, handle, location, content categories | [`xiaohongshu.pgy.creators.related`](../apis/xiaohongshu/pgy/creators/related.md) | $0.04 a call |
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Get a page of top-level comments on a Xiaohongshu note by ID or link, newest first or hottest first: text, commenter, likes, reply count | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Where are the profile and the rates?

All in the creator detail, `xiaohongshu.pgy.creators.get`, by creator ID. The fields under `ext.` are in the full view: ask with `view=full`. Rates are in yuan.

| On the page | Endpoint and field |
| --- | --- |
| Name, handle, avatar, location | `name`, `username`, `avatar_url`, `location` |
| Content categories | `categories`, `subcategories` |
| Followers, likes and saves | `metrics.followers`, `ext.likes_and_favorites` |
| Gender, content feature tags, persona tags | `ext.gender`, `ext.feature_tags`, `ext.personal_tags` |
| Agency (MCN), industries worked with, travel areas | `ext.agency`, `ext.industries`, `ext.travel_areas` |
| Image note rate, video note rate, lowest rate | `ext.rate_image_note`, `ext.rate_video_note`, `ext.rate_lowest` |
| Whether open to sponsorship, to image and to video notes | `ext.accepts_sponsorship`, `ext.accepts_image_notes`, `ext.accepts_video_notes` |
| Sponsored notes in all and in the last 30 days | `ext.sponsored_notes`, `ext.sponsored_notes_30d` |
| The creator's Xiaohongshu account (for their profile and notes) | `account_id` |

## Where are the data summary, service and growth?

All in the costs and data summary, `xiaohongshu.pgy.creators.costs.metrics`. `tab` `everyday` gives the everyday notes' figures (the default), `sponsored` the sponsored notes', as the page's two tabs. Each cost has a `…_percentile`: the page's “better than x% of peers”.

| On the page | Endpoint and field |
| --- | --- |
| By scale: median impressions, reads, interactions, shop visitors | `median_impressions`, `median_reads`, `median_engagements`, `median_shop_visits`, each with `…_percentile` |
| By cost: estimated CPM of an image and a video note | `image_cpm`, `video_cpm` |
| Estimated cost per interaction (CPE) | `image_cpe`, `video_cpe` |
| Estimated cost per read | `image_read_cost`, `video_read_cost` |
| Estimated cost per shop visitor | `image_shop_visit_cost`, `video_shop_visit_cost` |
| Service: invitations answered within 48 hours, the “easy to reach” mark | `invite_reply_rate`, `easy_to_reach` |
| Active days of the last 7, the “active” mark | `active_days_7d`, `is_active` |
| Notes published in the last 30 days | `notes_30d` |
| Growth: follower growth over 30 days | `follower_growth`, `follower_growth_percentile` |
| The strength PGY marks and why | `highlight`, `highlight_reason` |
| Content mix, industries | `content_mix`, `industries` |

## Where is the core figures trend?

In `xiaohongshu.pgy.creators.costs.history`: `window` `30d` or `90d`, `tab` as above. `points` holds one entry a day, oldest first, each with `cpm`, `cpe`, `cpv`, `shop_visit_cost` and `median_impressions`, `median_reads`, `median_engagements`, `median_shop_visits`; the fields of the same names at the top are the whole period's.

## Where is note performance (figures, traffic sources, long-term notes)?

In `xiaohongshu.pgy.creators.metrics`, with `window` `30d` or `90d` and `tab` `everyday` or `sponsored`. The last two rows are in the full view (`view=full`).

| On the page | Endpoint and field |
| --- | --- |
| Notes, video notes | `notes`, `video_notes` |
| Median impressions, reads, interactions, against peers | `median_impressions`, `median_reads`, `median_engagements`, `impressions_percentile`, `reads_percentile`, `engagements_percentile` |
| Median likes, saves, comments, shares, follows | `median_likes`, `median_favorites`, `median_comments`, `median_shares`, `median_follows` |
| Engagement rate, video completion rate, image 3-second read rate | `engagement_rate`, `video_completion_rate`, `video_completion_percentile`, `image_3s_read_rate` |
| Share of notes past 1,000 and 100 likes | `thousand_like_share`, `hundred_like_share` |
| Where impressions and reads came from | `traffic_sources.impressions`, `traffic_sources.reads` |
| Recent and long-term reads and their sources | `long_term` |
| The period's notes one by one, against the median | `note_list` (15 at most) |

## Where are the follower figures?

The audience gives each segment's share, not a head count; `measured_at` says which day it is of.

| On the page | Endpoint and field |
| --- | --- |
| Followers, net gain and growth over 30 days | `xiaohongshu.pgy.creators.followers.metrics`: `followers`, `gained`, `growth` |
| Active, engaged, reading and buying followers and their shares | The same: `active_followers`, `engaged_followers`, `reading_followers`, `buying_followers`, each with `…_share` |
| Followers day by day | `xiaohongshu.pgy.creators.followers.history`: `points`, `window` `30d` or `60d` |
| Audience: gender, age, province, city, interest, device | `xiaohongshu.pgy.creators.audience.get`: `gender`, `age`, `province`, `city`, `interest`, `device`, each segment as a share |

## Where are the note cases?

| On the page | Endpoint and field |
| --- | --- |
| All, sponsored, cross-domain sponsored notes | `xiaohongshu.pgy.creators.notes.list`: `tab` `all`, `sponsored`, `cross_domain` |
| Image or video notes alone | `type` `image` or `video` (with `tab=all`) |
| Newest, most read, most engaged | `sort` `latest`, `most_read`, `most_engaged` |
| Reads of organic traffic alone | `traffic=organic` |
| By content feature or category | `feature_tag`, `category` |
| Each note's reads, likes, saves, shop visitors | `metrics.views`, `metrics.likes`, `metrics.favorites`, `metrics.shop_visits` |
| The brand, whether promoted traffic is included | `brand`, `is_sponsored`, `is_promoted` |
| One note's impressions, reads, interactions, follows, reported brand, component click-through | `xiaohongshu.pgy.notes.get`: `metrics`, `brand`, `component_clicks` |
| Similar creators | `xiaohongshu.pgy.creators.related` |

## Which creator-square filters work, and what cannot be had?

The creator square's filters: the PGY creator search, `xiaohongshu.pgy.creators.search`, filters by followers, rate, estimated CPM, median reads and interactions of everyday and sponsored notes, image or video creators, category, content specialty, persona, location, gender, followers' gender and age band and industry worked with lately, leaves out the inactive or those losing followers, orders 18 ways, and goes as far as the first 5,000 creators of a search. The filters it does not take are the reply rate, the quality and rising marks, similar creators, the followers' location and whether a creator is signed alone or with an agency. Live-stream creators and their selling figures, and the wording of the components a brand puts in a note, are not offered either; a note's comments come from `xiaohongshu.notes.comments.list`.

The estimated CPM and costs are PGY's own estimates, for reference as on the page; each call reads PGY's figures of the day, and a failed call is not charged.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator detail, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator costs and data summary, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.costs.metrics 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator core figures history, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.costs.history 'id=5c0017ef6b58b740c92463fb'
```

## What comes back

What `xiaohongshu.notes.comments.list` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Comment | Author | Likes | Replies | Posted (UTC) |
| --- | --- | --- | --- | --- |
| “胜利属于最坚韧的… | 茵… | 0 | 0 | 2026-10-11 13:28 |
| 今天我看了… | 王… | 0 | 0 | 2026-10-11 13:26 |
| 麻烦给郑钦文定制一双合脚的鞋，大家都要抵制你啦… | 大… | 0 | 0 | 2026-10-08 02:55 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> for these 50 Xiaohongshu creators (IDs), fetch each module of the PGY creator page and table one row a creator: rates, sponsored CPM, whether easy to reach, share of active followers

## Read next

- [Choosing Xiaohongshu creators in bulk: building a creator list by API](xiaohongshu-kol-selection-api.md)
- [How to find Xiaohongshu creators similar to one you like](find-similar-xiaohongshu-creators.md)
- [Xiaohongshu creator CPM, cost per engagement and cost per read: how to look them up](xiaohongshu-creator-cpm-cost.md)
- [Xiaohongshu creator follower growth: followers day by day](xiaohongshu-creator-follower-growth.md)
- [Are a Xiaohongshu creator's followers real? Active, reading and buying followers](xiaohongshu-creator-follower-quality.md)
- Every platform in one table: [Comments APIs: comments and replies on Douyin, Xiaohongshu, TikTok, Instagram, YouTube, X, Reddit and more](../data-types/comments.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-pgy-creator-page-fields/
