# What does a Douyin creator with 1 million followers charge on Xingtu? Checking rates by follower band

1 search, 20 creators a page: every creator's rate is their own and there is no set price, so a batch in one follower band shows the spread best. douyin.xingtu.creators.search with a word of the name and followers_min=900000, followers_max=1100000, at $0.004 a page, gives integrated and custom video rates and expected CPMs in the full view. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |
| Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 a call |
| Get a Douyin creator's profile on Xingtu by Xingtu creator ID: name, location, content categories, followers, gender | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How exactly?

1) Search: `query` a category word (美食, 母婴…), the band in `followers_min` and `followers_max`, and `view=full`. Each one's `ext.rate_integrated` (integrated video) and `ext.rate_custom` (custom video) are the Xingtu rates, in yuan.

2) For every kind of work and its settlement, call `douyin.xingtu.creators.rates.get` for the ones you pick, at $0.04 a call.

3) Line up the batch's rates and look at the median and both ends: it beats any going rate, as creators with the same followers charge very differently by category, views and engagement.

## What else beside the rate?

The expected CPM (`ext.cpm_integrated`) is the rate per thousand expected views, lower being better value; the 30-day median views, engagement and completion rates are in the search's full view too. `sort=lowest_cpm` orders by CPM, lowest first.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin Xingtu creator search, $0.004 a call
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# Douyin Xingtu creator rate card, $0.04 a call
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# Douyin Xingtu creator profile, $0.004 a call
npx dataxapi call douyin.xingtu.creators.get 'id=6763236383382306828'

# Douyin Xingtu creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> search Xingtu for creators with 美食 in the name and 900,000 to 1,100,000 followers, take 60, give the median, highest and lowest integrated video rate, and pick the 10 with the lowest expected CPM

## Read next

- [Xingtu integrated and custom video rates: the difference, and getting them by API](douyin-xingtu-integrated-vs-custom-rate.md)
- [How do I filter Xingtu creators in bulk and see their rates?](douyin-xingtu-creators-bulk-filter.md)
- [Finding Xingtu creators by CPM: the Douyin creators that cost least a thousand views](douyin-xingtu-find-creators-by-cpm.md)
- [Does Douyin Xingtu have an API? What the official one reads, and how to read any creator](douyin-xingtu-api.md)
- [Xiaohongshu PGY or Douyin Xingtu: how they differ, and their creator data side by side](xiaohongshu-pgy-vs-douyin-xingtu.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-xingtu-rates-by-followers/
