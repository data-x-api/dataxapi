# Finding Xingtu creators by CPM: the Douyin creators that cost least a thousand views

1 search: douyin.xingtu.creators.search with cpm_max and sort=lowest_cpm finds creators by expected CPM, lowest first, 20 a page at $0.004. It needs a word of the name in query, and filters by followers and gender too. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |
| Get how a Douyin creator's videos did over the last 30 or 90 days, by Xingtu creator ID: videos, median views, average likes | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 a call |
| Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which parameters?

Note: `sort=lowest_cpm` is the platform's order by its promotion CPM (`ext.cpm_promoted`), which may not be the order of `ext.cpm_integrated`; to order strictly by the integrated CPM, sort the results by `ext.cpm_integrated` again.

| Parameter | What it does |
| --- | --- |
| `query` | Required; matched against creators' names |
| `cpm_min`, `cpm_max` | Bounds on the integrated video's expected CPM, in yuan, against `ext.cpm_integrated` |
| `followers_min`, `followers_max` | Bounds on followers |
| `gender` | `female` or `male` |
| `sort` | `relevance` (the default) or `lowest_cpm` |

## Is a low CPM always a bargain?

The expected CPM rests on the platform's expected views. With `view=full` you also see the last 30 days' engagement rate `ext.interaction_rate_30d`, completion rate `ext.completion_rate_30d` and median views `ext.views_median_30d`; a low CPM with low completion and engagement may not do well.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin Xingtu creator search, $0.004 a call
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# Douyin Xingtu creator metrics, $0.004 a call
npx dataxapi call douyin.xingtu.creators.metrics 'id=6763236383382306828'

# Douyin Xingtu creator rate card, $0.04 a call
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# Douyin Xingtu creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> search Xingtu for creators with ‘健身’ in the name, over 50,000 followers and a CPM of 30 yuan at most, and list 20 by lowest CPM with their completion rates

## Read next

- [Xingtu integrated and custom video rates: the difference, and getting them by API](douyin-xingtu-integrated-vs-custom-rate.md)
- [How do I filter Xingtu creators in bulk and see their rates?](douyin-xingtu-creators-bulk-filter.md)
- [Does Douyin Xingtu have an API? What the official one reads, and how to read any creator](douyin-xingtu-api.md)
- [Creator (KOL) data from Douyin and Xiaohongshu: profiles, posts and rates](douyin-xiaohongshu-creator-data.md)
- [From a Douyin video link to its creator's Xingtu ID and rates](douyin-video-to-xingtu-creator.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-xingtu-find-creators-by-cpm/
