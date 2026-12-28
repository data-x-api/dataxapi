# How do I search TikTok's Ad Library in bulk?

50 keywords at 5 pages each come to $0.50 for about 3,000 ads: tiktok.ads.search gives 12 ads a page at $0.002, tiktok.ads.get adds an ad's landing page, and tiktok.creative_center.ads.search shows a country's Top Ads. The library covers ads shown in Europe; Top Ads is a separate set. DataXAPI reads TikTok with 30+ endpoints, from $0.001 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search TikTok's public Ads Library (ads shown in Europe) by keyword or by the advertiser's name: advertiser, headline, videos and images | [`tiktok.ads.search`](../apis/tiktok/ads/search.md) | $0.002 a call |
| Get one ad of TikTok's public Ads Library by its ID or link: advertiser, headline, videos and images, landing page | [`tiktok.ads.get`](../apis/tiktok/ads/get.md) | $0.002 a call |
| Search the Top Ads of TikTok's Creative Center by keyword: the ad's video, caption, brand name, likes, length and campaign objective | [`tiktok.creative_center.ads.search`](../apis/tiktok/creative_center/ads/search.md) | $0.002 a call |
| Get one Top Ad of TikTok's Creative Center by its ID: the ad's video, caption, brand name, landing page, likes, comments, shares, length | [`tiktok.creative_center.ads.get`](../apis/tiktok/creative_center/ads/get.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Two different sets of ads

The library is a transparency record of what ran. Top Ads is a showcase of what did well. Choose by what you want to know.

| Compare | Ad Library | Top Ads |
| --- | --- | --- |
| Endpoint | `tiktok.ads.search` | `tiktok.creative_center.ads.search` |
| Where | Ads shown in Europe | One country a call, by `region`; the US when left out |
| How to narrow it | `query`, newest first, 12 a page | `query`, `window` (`7d`, `30d`, `180d`), `sort` (`relevance`, or `popular` for likes), 20 a page |
| Dates | `first_shown_at`, `last_shown_at` | None |
| In a result | Advertiser, headline, pictures, link. `view=full` adds `videos`, `ext.audience_range` and `ext.category` | Caption, brand name, link. `view=full` adds `videos`, `ext.likes`, `ext.duration` and `ext.objective` |

## What TikTok itself offers

The library's FAQ says you need no TikTok account to search it, that it holds ads published on or after 2022-10-01 with at least one impression, and that an ad stays for a year after it was last shown. Its page takes one search at a time.

For bulk, TikTok has the Commercial Content API. You apply with a form and should hear back within 2 working days, and its page says it holds data from EU countries in this phase. The Creative Center's page, read without logging in, showed a few ads and asked us to log in for all of them, and it notes that the ads shown are limited to those their advertisers authorised. All read on 2026-11-04.

## Bulk, in three steps

1. Search. `dataxapi call tiktok.ads.search query=sneakers --pages 5 --max-spend 0.01 --out ads.json`, repeated for each word. As a table: `dataxapi run ads platforms=tiktok query=sneakers pages=3 --out ads.csv`, 3 calls, $0.006.

2. Open the ones that matter. `tiktok.ads.get` takes the ad's `id` or its library link and adds `landing_url`; `view=full` adds `videos`, `ext.regions` and `ext.objective`.

3. See what did well. `tiktok.creative_center.ads.search` with `region`, `window=30d`, `sort=popular` and `view=full`, once per country and word. `tiktok.creative_center.ads.get` adds the landing page; `view=full` adds `ext.comments`, `ext.shares` and `ext.regions`.

| Job | Calls | Comes to |
| --- | --- | --- |
| 50 keywords, 5 pages each in the library | 250 × $0.002 | $0.50 |
| The details of 100 of those ads | 100 × $0.002 | $0.20 |
| 10 words in 5 countries' Top Ads, one page each: about 1,000 ads | 50 × $0.002 | $0.10 |

## Good to know

With `view=full`, `ext.audience_range` is a bracket of people reached, as the library words it, and null where it gives none; `videos` addresses expire, so use them soon after you read them; `ext.objective` is the platform's own code. To ask in plain words: “Search TikTok's ad library for these 5 brands, sort by last shown, and group their headlines by what they promise.”

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# TikTok Ads Library search, $0.002 a call
npx dataxapi call tiktok.ads.search 'query=running shoes'

# TikTok Ads Library ad detail, $0.002 a call
npx dataxapi call tiktok.ads.get 'id=1871655924410641'

# TikTok Creative Center Top Ads search, $0.002 a call
npx dataxapi call tiktok.creative_center.ads.search 'query=sneakers'

# TikTok Ads Library search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call tiktok.ads.search 'query=running shoes' --pages 5 --max-spend 0.01 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Sources

What this page says of other services is from their own pages and documents, read on 2026-11-04.

- [TikTok Commercial Content Library: FAQs](https://library.tiktok.com/faq)
- [TikTok for Developers: Commercial Content API](https://developers.tiktok.com/products/commercial-content-api)
- [TikTok Creative Center: Top Ads](https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en)

## Read next

- Every platform in one table: [Ad library APIs: Meta (Facebook, Instagram), Google, TikTok and LinkedIn](../data-types/ads.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/tiktok-ad-library-bulk-search/
