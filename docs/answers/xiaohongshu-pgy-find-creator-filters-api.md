# Can PGY's find-creator filters be used through an API?

Yes, with 1 endpoint: xiaohongshu.pgy.creators.search takes the creator square's filters, by followers, rate, estimated CPM, median reads and interactions, category, specialty, persona, location, gender and the followers' gender and age, 20 a page at $0.04. Search terms are optional, and it orders 18 ways. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |
| Give a PGY creator ID and get the Xiaohongshu creators PGY recommends as similar: creator ID, name, handle, location, content categories | [`xiaohongshu.pgy.creators.related`](../apis/xiaohongshu/pgy/creators/related.md) | $0.04 a call |
| Get what a Xiaohongshu creator is expected to cost, by PGY creator ID: the estimated CPM, cost per interaction | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which filters does it take?

Filters combine; with none, it searches by the terms in `query` alone.

| Filter in the creator square | Parameter |
| --- | --- |
| Followers | `followers_min`, `followers_max` |
| Rate | `rate_min`, `rate_max`, in yuan: of an image note, or of a video note with `type=video` |
| Estimated CPM | `cpm_min`, `cpm_max`, the same way |
| Image or video creators | `type`: `image`, `video` |
| Median reads and interactions of everyday notes | `median_reads_min`, `median_engagements_min` |
| Median reads of sponsored notes | `sponsored_median_reads_min` |
| Category, content specialty, persona, location | `category`, `feature_tag`, `persona`, `location` |
| The creator's gender | `gender`: `female`, `male` |
| Followers' gender and age band | `audience_gender`, `audience_age` (`under_18`, `18_24`, `25_34`, `35_44`, `over_44`) |
| Industry worked with lately | `industry`: 10 fixed values, such as `beauty`, `mother_baby`, `food_drink` |
| Leave out the inactive or those losing followers | `exclude`: `low_active`, `follower_drop`, `both` |

## How are category, persona and location written?

As PGY's square writes them, first or second level alike: a category such as 护肤, a specialty such as vlog, a persona such as 妈妈, a location such as 杭州. Only values in PGY's own dictionary are taken; anything else is answered with a 400 that names the parameter.

## How can it be ordered?

`sort` takes 18 orders: `relevance` (the default); `most_followers`; `lowest_rate`, `highest_rate`; for everyday notes `most_reads`, `most_engagements`, `most_impressions`; for sponsored notes `most_sponsored_reads`, `most_sponsored_engagements`, `most_sponsored_impressions`; `most_shop_visits`; `lowest_read_cost_image`, `lowest_read_cost_video`; `highest_reply_rate`; `fastest_growth`; `most_active_followers`; `most_thousand_like_notes`; `highest_completion_rate` (of videos).

## Which filters are not offered?

The reply rate takes no lower bound, only the order `sort=highest_reply_rate`; the square's quality and rising marks, similar creators, the followers' location and whether a creator is signed alone or with an agency cannot be filtered by. For similar creators, use `xiaohongshu.pgy.creators.related`.

A search goes as far as its first 5,000 creators (250 pages). For more, split the conditions, say by location or follower band, over several searches.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

# Xiaohongshu PGY creator detail, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY similar creators, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.related 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> find PGY parenting creators in Hangzhou with 50,000 to 300,000 followers, mostly women aged 25 to 34, leaving out those losing followers, and list 40 by image note rate, lowest first

## Read next

- [Shortlisting Xiaohongshu beauty and skincare creators in bulk by category, followers, rate and CPM](xiaohongshu-beauty-skincare-creators.md)
- [Is a Xiaohongshu creator easy to reach and active? How to check](xiaohongshu-creator-easy-to-reach-active.md)
- [How to find Xiaohongshu creators similar to one you like](find-similar-xiaohongshu-creators.md)
- [Xiaohongshu creator CPM, cost per engagement and cost per read: how to look them up](xiaohongshu-creator-cpm-cost.md)
- [Which values do PGY's creator filters take for category, feature, persona and location? The full list](xiaohongshu-pgy-filter-values.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-pgy-find-creator-filters-api/
