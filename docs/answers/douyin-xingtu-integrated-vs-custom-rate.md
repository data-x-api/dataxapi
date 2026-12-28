# Xingtu integrated and custom video rates: the difference, and getting them by API

2 fixed rates on Xingtu: an integrated video places the brand in the creator's own content, a custom video is made for the brand. douyin.xingtu.creators.search with view=full, at $0.004 a page, gives both, ext.rate_integrated and ext.rate_custom, with the expected CPM of each. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |
| Get how a Douyin creator's videos did over the last 30 or 90 days, by Xingtu creator ID: videos, median views, average likes | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 a call |
| Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 a call |
| Get a Douyin creator's profile on Xingtu by Xingtu creator ID: name, location, content categories, followers, gender | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which fields go with each?

The `ext.` fields are in the search's full view, the others in the reach figures, `douyin.xingtu.creators.metrics`. The expected CPM is the rate over the platform's expected views, times 1,000.

| Item | Integrated video | Custom video |
| --- | --- | --- |
| Rate (yuan) | `ext.rate_integrated` | `ext.rate_custom` |
| Expected CPM (yuan) | `ext.cpm_integrated`, `cpm_integrated` | `ext.cpm_custom`, `cpm_custom` |
| Expected CPE (yuan) | `cpe_integrated` | `cpe_custom` |

## And the other kinds of work?

`douyin.xingtu.creators.rates.get` lists every kind of work the creator lists on Xingtu: `rates[].name` is the platform's name for it, `rates[].amount` the rate, `rates[].settlement` how it is settled, `rates[].open` whether it is taken now. $0.04 a call.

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

> search Xingtu for creators with ‘穿搭’ in the name, list the integrated and custom video rates and expected CPMs, and work out how much dearer custom is

## Read next

- [How do I filter Xingtu creators in bulk and see their rates?](douyin-xingtu-creators-bulk-filter.md)
- [Finding Xingtu creators by CPM: the Douyin creators that cost least a thousand views](douyin-xingtu-find-creators-by-cpm.md)
- [Does Douyin Xingtu have an API? What the official one reads, and how to read any creator](douyin-xingtu-api.md)
- [Xiaohongshu PGY or Douyin Xingtu: how they differ, and their creator data side by side](xiaohongshu-pgy-vs-douyin-xingtu.md)
- [Creator (KOL) data from Douyin and Xiaohongshu: profiles, posts and rates](douyin-xiaohongshu-creator-data.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-xingtu-integrated-vs-custom-rate/
