# Every figure on a Douyin Xingtu creator page: can an API get it? Field by field

11 Xingtu endpoints give the figures of a creator's Xingtu page module by module, from $0.002 a call; the tables below name the field of each. They cover the profile, integrated and custom video rates, expected CPM and CPE, reach, the Xingtu scores, the audience, conversion and the videos. The follower trend day by day and sponsored videos' own figures cannot be had. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |
| Get a Douyin creator's profile on Xingtu by Xingtu creator ID: name, location, content categories, followers, gender | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 a call |
| Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 a call |
| Get how a Douyin creator's videos did over the last 30 or 90 days, by Xingtu creator ID: videos, median views, average likes | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 a call |
| Get the six scores Xingtu gives a Douyin creator, by Xingtu creator ID: the overall Xingtu score and those for reach, seeding, conversion | [`douyin.xingtu.creators.scores.get`](../apis/douyin/xingtu/creators/scores/get.md) | $0.008 a call |
| Get who follows a Douyin creator, by Xingtu creator ID: followers and share in each segment by gender, age, province, city, city tier | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 a call |
| Get how well a Douyin creator's product videos sell, by Xingtu creator ID: videos counted, their median views, products recommended | [`douyin.xingtu.creators.conversion.get`](../apis/douyin/xingtu/creators/conversion/get.md) | $0.004 a call |
| Get a page of a Douyin creator's videos by Xingtu creator ID, newest first, with the figures Xingtu gives for each: views, likes | [`douyin.xingtu.creators.videos.list`](../apis/douyin/xingtu/creators/videos/list.md) | $0.004 a call |
| Get what a Douyin creator's recent videos are about, by Xingtu creator ID | [`douyin.xingtu.creators.content_mix.get`](../apis/douyin/xingtu/creators/content_mix/get.md) | $0.004 a call |
| Get the words Xingtu takes from a few of a Douyin creator's recent videos, by Xingtu creator ID: about twenty | [`douyin.xingtu.creators.keywords.get`](../apis/douyin/xingtu/creators/keywords/get.md) | $0.002 a call |
| Get Xingtu's report on one Douyin video by ID or link: plays and engagement counts, plus the completion rate, interaction rate, length | [`douyin.xingtu.videos.get`](../apis/douyin/xingtu/videos/get.md) | $0.004 a call |
| Get how a Douyin account's numbers moved over the last 7 or 30 days, by its numeric ID, from the platform's own index tool | [`douyin.users.history`](../apis/douyin/users/history.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Where is the profile?

The Xingtu creator ID comes from the creator search, `douyin.xingtu.creators.search`, which matches words in names. The profile is `douyin.xingtu.creators.get`: one `id` gives the Douyin account and the agency, `ids` (up to 50) give the rates and expected CPMs. Fields under `ext.` need `view=full`.

| On the page | Endpoint and field |
| --- | --- |
| Name, avatar, location, categories, followers | `name`, `avatar_url`, `location`, `categories`, `subcategories`, `metrics.followers` |
| Douyin handle and account (for the profile) | `username`, `account_id` (`douyin.xingtu.creators.get` with one `id`) |
| Gender, content labels | `ext.gender`, `ext.content_labels` |
| Agency (MCN) | `ext.agency` (one `id`) |
| E-commerce level | `ext.ecommerce_level` (the creator search, full view) |
| The Douyin account's number | `ext.uid` |

## Where are the rates and expected CPM and CPE?

Amounts are in yuan, as `currency` says.

| On the page | Endpoint and field |
| --- | --- |
| Integrated and custom video rates | `ext.rate_integrated`, `ext.rate_custom` (the search's full view, or the profile with `ids`) |
| Each kind of work's rate, settlement, whether open | `douyin.xingtu.creators.rates.get`: `rates[].name`, `rates[].amount`, `rates[].settlement`, `rates[].open` |
| Expected CPM of an integrated and a custom video | `douyin.xingtu.creators.metrics`: `cpm_integrated`, `cpm_custom`; in the search, `ext.cpm_integrated`, `ext.cpm_custom` |
| CPM by the platform's promotion figure | `ext.cpm_promoted` (the search's full view) |
| Expected CPE of an integrated and a custom video | `cpe_integrated`, `cpe_custom` |
| Expected views | `ext.expected_views` |

## Where are reach and the Xingtu scores?

Reach counts all videos; the platform gives sponsored videos no figures of their own.

| On the page | Endpoint and field |
| --- | --- |
| Videos, median views | `douyin.xingtu.creators.metrics`: `videos`, `median_views`, `window` `30d` or `90d` |
| Average likes, comments, shares | `average_likes`, `average_comments`, `average_shares` |
| Engagement and completion rates, against peers | `engagement_rate`, `engagement_rate_percentile`, `completion_rate`, `completion_rate_percentile` |
| The last 30 days in the search itself | `ext.interaction_rate_30d`, `ext.completion_rate_30d`, `ext.views_median_30d` |
| The Xingtu score and its reach, seeding, conversion, cooperation and value parts | `douyin.xingtu.creators.scores.get`: `overall`, `reach`, `seeding`, `conversion`, `cooperation`, `value_for_money` |

## Where are the audience, conversion and the videos?

Conversion figures are the platform's bands in words, not exact; for most creators they are empty.

| On the page | Endpoint and field |
| --- | --- |
| Followers' gender, age, province, city, city tier, interest, device | `douyin.xingtu.creators.audience.get`: `gender`, `age`, `province`, `city`, `city_tier`, `interest`, `device` |
| Consumer groups, categories bought, amount spent | The same: `crowd`, `purchase_category`, `purchase_amount` |
| Selling videos, sales and GPM bands, categories sold | `douyin.xingtu.creators.conversion.get`: `videos`, `sales_range`, `gpm_range`, `categories` |
| Recent videos one by one: views, likes, comments, completion and engagement rates, length | `douyin.xingtu.creators.videos.list` |
| Content mix | `douyin.xingtu.creators.content_mix.get`: `categories` |
| Content keywords | `douyin.xingtu.creators.keywords.get`: `keywords` |
| Xingtu's report on one video | `douyin.xingtu.videos.get`: `metrics.views`, `ext.finish_rate`, `ext.interaction_rate`, `ext.author_xingtu_id` |

## What cannot be had?

Xingtu's day-by-day follower curve cannot be had; for the net followers gained over the last 7 or 30 days, use the Douyin account history, `douyin.users.history`, with `ext.uid`. Nor can sponsored videos' figures on their own: the videos list has sponsored and everyday videos alike, and the platform does not mark which is which.

The creator search needs a word of the name, and filters further by followers (`followers_min`, `followers_max`), expected CPM (`cpm_min`, `cpm_max`) and gender (`gender`), or orders by lowest CPM (`sort=lowest_cpm`); other conditions such as category or region you apply to what it returns.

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

> search Xingtu for female creators with ‘美食’ in the name and 100,000 to 1,000,000 followers, and table each one's integrated video rate, expected CPM, 30-day completion rate and Xingtu score

## Read next

- [Does Douyin Xingtu have an API? What the official one reads, and how to read any creator](douyin-xingtu-api.md)
- [From a Douyin video link to its creator's Xingtu ID and rates](douyin-video-to-xingtu-creator.md)
- [How do I filter Xingtu creators in bulk and see their rates?](douyin-xingtu-creators-bulk-filter.md)
- [Xingtu integrated and custom video rates: the difference, and getting them by API](douyin-xingtu-integrated-vs-custom-rate.md)
- [Xiaohongshu PGY or Douyin Xingtu: how they differ, and their creator data side by side](xiaohongshu-pgy-vs-douyin-xingtu.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-xingtu-creator-page-fields/
