# How do I filter Xingtu creators in bulk and see their rates?

30 pages of search come to $0.12 for about 600 creators: douyin.xingtu.creators.search with view=full gives followers, categories and two rates at $0.004 a page, then douyin.xingtu.creators.metrics at $0.004 and douyin.xingtu.creators.rates.get at $0.04 go deeper on your shortlist. Search matches words in creators' names, so you filter by category yourself. DataXAPI reads Douyin with 50+ endpoints, from $0.0015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin creators on Xingtu by words in their name, filtered by followers, expected CPM (in yuan) and gender | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 a call |
| Get how a Douyin creator's videos did over the last 30 or 90 days, by Xingtu creator ID: videos, median views, average likes | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 a call |
| Get what a Douyin creator charges on Xingtu for each kind of sponsored work, and how it is settled | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 a call |
| Get a Douyin creator's profile on Xingtu by Xingtu creator ID: name, location, content categories, followers, gender | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 a call |
| Get who follows a Douyin creator, by Xingtu creator ID: followers and share in each segment by gender, age, province, city, city tier | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## What Xingtu's own site says

By hand, you find creators in its creator square (达人广场) once your account is verified. Its help manual, read on 2026-11-04, says a client who has not finished verification can see 5 creators; that creators under 100,000 followers can be searched only by Xingtu ID; and that its chart data can be exported from 找达人 → 榜单, with a limit, after which you try again 24 hours later. The steps below keep a table by program, with one key and no Xingtu login of yours.

## From a wide list to a shortlist

1. Collect. Search matches names, not what creators post about, so use words creators put in their names, such as 美食 or 穿搭: `dataxapi call douyin.xingtu.creators.search query=美食 view=full --pages 3 --max-spend 0.012 --out creators.json`, 20 a page. Then filter yourself on `categories`, `subcategories`, `location`, `metrics.followers`, and with `view=full`, `ext.rate_integrated`, `ext.rate_custom` and `ext.expected_views`.

A rough first cut: `ext.rate_integrated` ÷ `ext.expected_views` × 1,000 is the cost per thousand expected views. Already hold a list of Xingtu IDs? `douyin.xingtu.creators.get` takes up to 50 in `ids` for $0.004 a call, and with `view=full` gives the same two rates and expected views.

2. Check how they do. `douyin.xingtu.creators.metrics` takes `window=30d` or `90d` and gives `median_views`, `average_likes`, `average_comments`, `average_shares`, `engagement_rate`, `completion_rate`, how each rate stands among comparable creators, and the expected `cpm_integrated`, `cpm_custom`, `cpe_integrated` and `cpe_custom`.

3. Read the whole rate card. `douyin.xingtu.creators.rates.get` gives `rates`, each with `name`, `amount`, `settlement` and `open`, which says whether they take that work now, plus `currency`. `amount` is null where a kind of work has no fixed rate.

## Which rate is which

Xingtu's notice says that from 2026-08-18 a short video's fixed rate became one for an integrated video (植入视频) and one for a custom video (定制视频), and that creators who did not update keep their old rates: 21 to 60 seconds as integrated, over 60 seconds as custom. So `ext.rate_integrated` (with `view=full`), `cpm_integrated` and `cpe_integrated` are of the integrated video, and `ext.rate_custom` (with `view=full`), `cpm_custom` and `cpe_custom` of the custom video.

## What it comes to, and what to know

The three lines together come to $1.12. To ask in plain words: “Search Xingtu for 美食 and 探店, 3 pages each. Keep food creators with 100,000 to 1,000,000 followers. Sort by cost per thousand expected views, read the last 30 days' figures of the first 50, and the full rate card of the best 20.”

A Xingtu creator ID is not the Douyin account ID, and search results carry no `account_id` or `username`: `douyin.xingtu.creators.get` with a single `id` gives them. The CPM and CPE here are expected figures, not what a campaign will come to. `douyin.xingtu.creators.audience.get`, at $0.004, gives who follows a creator. It cannot place an order.

| Job | Calls | Comes to |
| --- | --- | --- |
| 10 words, 3 pages each: about 600 creators | 30 × $0.004 | $0.12 |
| The figures of 50 of them | 50 × $0.004 | $0.20 |
| The full rate card of 20 | 20 × $0.04 | $0.80 |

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

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [Xingtu help centre: manual for new clients](https://www.xingtu.cn/help-center/demander/109046)
- [Xingtu help centre: fixed rates upgraded](https://www.xingtu.cn/help-center/author/208549)

## Read next

- [Xingtu integrated and custom video rates: the difference, and getting them by API](douyin-xingtu-integrated-vs-custom-rate.md)
- [Does Douyin Xingtu have an API? What the official one reads, and how to read any creator](douyin-xingtu-api.md)
- [Finding Xingtu creators by CPM: the Douyin creators that cost least a thousand views](douyin-xingtu-find-creators-by-cpm.md)
- [Xiaohongshu PGY or Douyin Xingtu: how they differ, and their creator data side by side](xiaohongshu-pgy-vs-douyin-xingtu.md)
- [Creator (KOL) data from Douyin and Xiaohongshu: profiles, posts and rates](douyin-xiaohongshu-creator-data.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/douyin-xingtu-creators-bulk-filter/
