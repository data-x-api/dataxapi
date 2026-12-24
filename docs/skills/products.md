# Products and reviews: What is selling, and what do buyers say?

Products and reviews runs on 6 platforms: the example run makes 4 calls and costs at most $0.008.

Searches one page of products for a keyword, then gets one page of buyers' reviews for each of the first few, as one table: a row for every review, with the product's title, price and units sold beside it. One call for the search and one for each product's reviews, each charged on its own.

**“yoga mat” searched on TikTok Shop**

| Product | Price | Sold |
| --- | --- | --- |
| …1/2-Inch Thick High Density Exercise Yoga Mat… | $18.99 | 1,232 |
| …Shock-absorbing Yoga Mat, extra wide… | $28.99 | 257 |
| Conveniently Foldable Portable Yoga Mat… | $9.90 | 77 |

A real response recorded on 2026-10-12, shortened; names of accounts, shops and advertisers are left out. [TikTok Shop product search](../apis/tiktok/shop/products/search.md)

Tell your AI:

> Read https://dataxapi.com/agents.md and set up DataXAPI in this agent. My API key is dx_…; use it for every DataXAPI call. Install the DataXAPI skill product-research from https://dataxapi.com/skills/product-research.zip.

[Download the package](https://dataxapi.com/skills/product-research.zip) · A .zip with one SKILL.md. It runs with the `dataxapi` command line.

- Example run: $0.008 (at most. A failed call is never charged)
- Calls: 4 (with the example inputs)
- Hard ceiling: 11 calls, no run is opened above $0.17

## Ask it like this

- What yoga mats are selling on TikTok Shop, and what do buyers say in the reviews?
- Search this product keyword on Xiaohongshu and read the reviews of the top three.
- What do buyers complain about most in this category?

## What it does

Four steps. Only the second calls endpoints, so only the second costs money.

1. Show the plan first: Free, and needs no key: the most calls and the most money this run can come to.

```bash
dataxapi run products platform=tiktok 'query=yoga mat' products=3 --plan
```

2. Run it, capped at that amount: Each line is one endpoint of the example run, at its listed price.

|  |  |  |
| --- | --- | --- |
| [TikTok Shop product search](../apis/tiktok/shop/products/search.md) `GET /v1/tiktok/shop/products/search` | 1 × $0.002 | $0.002 |
| [TikTok Shop product reviews](../apis/tiktok/shop/products/reviews/list.md) `GET /v1/tiktok/shop/products/reviews/list` | 3 × $0.002 | $0.006 |

4 calls · at most $0.008. A call that fails is not charged. The run stops rather than spend more than its cap.

```bash
dataxapi run products platform=tiktok 'query=yoga mat' products=3 --yes --max-spend 0.008 --out products.csv
```

3. Line everything up in one table: 9 columns, the same on every platform; a column a platform does not give is empty. No call, no cost.

4. Your AI reads the table and answers: What the table means is for your AI to say. It ends with where the data came from and when.

## What you get back

An example table: the columns are the real ones, the names and figures are for show.

| Product | Price | Units sold | Rating | Review | Reviewed at |
| --- | --- | --- | --- | --- | --- |
| 6 mm non-slip yoga mat | 18.99 | 12840 | 5 | Grippy even when my hands sweat. Rolls out flat. | 2026-10-09T08:12:40Z |
| 6 mm non-slip yoga mat | 18.99 | 12840 | 3 | Good mat, strong smell for the first week. | 2026-10-05T19:30:02Z |
| Cork travel yoga mat | 32.50 | 2210 | 5 | Folds into a carry-on. Thin, as described. | 2026-10-10T14:55:13Z |

All 9 columns: `product_id` (Product ID), `product` (Product), `price` (Price), `currency` (Currency), `sold` (Units sold), `rating` (Rating), `text` (Review), `reviewer` (Reviewer), `published_at` (Reviewed at)

## Inputs it needs

|  |  |  | Example |
| --- | --- | --- | --- |
| `platform` | one platform | The shopping platform | `tiktok` |
| `query` | text | A product keyword | `yoga mat` |
| `products` | integer | How many of the first products to get reviews of; each product is a call charged on its own. 1 to 10. Default: 3 | `3` |

## Last real run

- Date: 2026-10-13
- Platforms: TikTok
- Calls: 3
- Charged: $0.0045
- Rows: 14
- Data: live from the platforms

## Related

A ready-made Skill of [Product research](https://dataxapi.com/solutions/products/?ref=gh-answers)

The 4 endpoints it uses: [TikTok Shop product reviews](../apis/tiktok/shop/products/reviews/list.md) ($0.002), [TikTok Shop product search](../apis/tiktok/shop/products/search.md) ($0.002), [Xiaohongshu product reviews](../apis/xiaohongshu/shop/products/reviews/list.md) ($0.02), [Xiaohongshu product search](../apis/xiaohongshu/shop/products/search.md) ($0.02)

Platforms it runs on: [1688 API](../apis/alibaba_1688.md), [AliExpress API](../apis/aliexpress.md), [Amazon API](../apis/amazon.md), [JD.com API](../apis/jd.md), [TikTok API](../apis/tiktok.md), [Xiaohongshu (RedNote) API](../apis/xiaohongshu.md)

---

Generated from catalog revision 2ab257e9aaf88344, price book 161. [Page](https://dataxapi.com/skills/products/?ref=gh-answers)
