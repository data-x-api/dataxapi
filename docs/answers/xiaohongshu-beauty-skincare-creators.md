# Shortlisting Xiaohongshu beauty and skincare creators in bulk by category, followers, rate and CPM

1 search, 20 creators a page: xiaohongshu.pgy.creators.search with category=护肤 (or 美妆, 面部保养…), industry=beauty and ranges of followers and rate, at $0.04 a page; the full view has the image and video rates and median reads and interactions. Then xiaohongshu.pgy.creators.costs.metrics gives each one's estimated CPM. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Get what a Xiaohongshu creator is expected to cost, by PGY creator ID: the estimated CPM, cost per interaction | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 a call |
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Which categories and tags fit beauty and skincare?

Category (`category`): 美妆, 整体妆容, 唇妆, 眼妆, 美甲, 底妆, 美妆合集, 香水, 美妆其他, 护肤, 面部保养, 面部清洁, 护肤合集, 护肤其他, 个人护理, 头发产品, 身体护理, 口腔护理, 护理其他. Write them as they are: 护肤品 or 彩妆 are refused with a 400.

Content features (`feature_tag`) for skincare include 成分解析, 彩妆试色, 仿妆, 油皮, 干皮, 混合肌, 敏感肌, 痘痘肌, 保湿补水, 美白, 淡斑, 抗老, 修复, 祛痘祛闭口, 隔离防晒, 控油 and 眼部护理. Recent industry is `industry=beauty`.

## How do I get a list of 100?

For example `category=护肤`, `feature_tag=敏感肌`, `followers_min=10000`, `followers_max=100000`, `rate_max=5000`, `exclude=both`, `sort=lowest_read_cost_image`: 5 pages are 5 searches. Then `xiaohongshu.pgy.creators.costs.metrics` once for each of the 100, at $0.04, for the estimated CPM and cost per interaction of image and video notes against peers. A failed call is not charged.

## Where are all the values?

Every value of the four dictionary filters is on the answer listing PGY's filter values. The estimated CPM is PGY's own estimate, for reference.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

# Xiaohongshu PGY creator costs and data summary, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.costs.metrics 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator detail, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> find PGY skincare creators for sensitive skin with 10,000 to 100,000 followers, image rates under 5,000 yuan, leaving out the inactive and those losing followers; take 100 by lowest cost per read and table them

## Read next

- [Is a Xiaohongshu creator easy to reach and active? How to check](xiaohongshu-creator-easy-to-reach-active.md)
- [Xiaohongshu creator CPM, cost per engagement and cost per read: how to look them up](xiaohongshu-creator-cpm-cost.md)
- [Can PGY's find-creator filters be used through an API?](xiaohongshu-pgy-find-creator-filters-api.md)
- [Which values do PGY's creator filters take for category, feature, persona and location? The full list](xiaohongshu-pgy-filter-values.md)
- [Choosing Xiaohongshu creators in bulk: building a creator list by API](xiaohongshu-kol-selection-api.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-beauty-skincare-creators/
