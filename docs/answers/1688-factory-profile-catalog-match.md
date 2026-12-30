# How do I match a 1688 factory profile to its live product catalog?

Carry one member_id from factory search into the profile and the product list. Calls start at $0.003. A search, one profile and one inventory page cost $0.038 together. Failed calls are free. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find about 20 factories per page with member IDs, locations, main products and ad flags | [`alibaba_1688.factories.search`](../apis/alibaba_1688/factories/search.md) | $0.02 a call |
| Check a 1688 factory’s status, staff, floor space, equipment, trade history and minimum order | [`alibaba_1688.factories.get`](../apis/alibaba_1688/factories/get.md) | $0.003 a call |
| List about 20 offers per factory page with MOQ, unit, volume prices and photos | [`alibaba_1688.factories.products.list`](../apis/alibaba_1688/factories/products/list.md) | $0.015 a call |
| Look up a 1688 offer by ID or link: price, images, seller and units sold, and with view=full the minimum order | [`alibaba_1688.products.get`](../apis/alibaba_1688/products/get.md) | $0.005 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Find the company behind the listing

A December 30 search for 露营推车 (camping carts) returned 21 factory cards. The first was sponsored. Keep `is_sponsored` and the original rank in your shortlist so that a paid placement cannot quietly become a recommendation.

Use the exact `member_id` as the `id` in both follow-up requests. Store it as text, including its prefix. Shop names can change and several unrelated shops can use similar names.

## Check whether the workshop fits the order

The first profile had `is_factory` set to true. It reported 19 employees, 1,500 square metres of floor space and a single production line. Its equipment included 50 riveting machines. These are useful questions for a sample order, not independent evidence of capacity.

| Observed field | What to verify before ordering |
| --- | --- |
| One production line | Ask which line handles your deadline and size. |
| Sample-based processing | Confirm whether your drawing or physical sample sets tolerance. |
| One-piece minimum | Check whether the specific variant carries its own minimum. |

## Match the offer before comparing prices

The first inventory page returned 20 offers. One cart listed at CNY 250.95. Keep each offer ID next to the factory ID. In a separate check, passing offer `1032624367585` to `alibaba_1688.products.get` returned the same number. A detail lookup adds $0.005.

For a quote sheet, keep unit, pack size and minimum quantity next to each price. Exclude add-ons before sorting. If you need another page, pass `next_cursor` back as `cursor` with the same factory ID. Each extra page costs $0.015.

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# 1688 source factory search, $0.02 a call
npx dataxapi call alibaba_1688.factories.search 'query=露营推车'

# 1688 factory profile, $0.003 a call
npx dataxapi call alibaba_1688.factories.get 'id=b2b-22211672588606e7aa'

# 1688 factory product list, $0.015 a call
npx dataxapi call alibaba_1688.factories.products.list 'id=b2b-22211672588606e7aa'

# 1688 source factory search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call alibaba_1688.factories.search 'query=露营推车' --pages 5 --max-spend 0.1 --out result.json
```

Nothing to install, with cURL; the key is in the [console](https://dataxapi.com/console/?ref=gh-answers):

```bash
curl -G "https://api.dataxapi.com/v1/alibaba_1688/factories/search" \
  --data-urlencode "query=露营推车" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## What comes back

What `alibaba_1688.factories.search` returned when it was recorded. The figures and dates are real; names and text are examples:

```jsonc
{
  "code": "ok",
  "request_id": "a724f097-d40c-4a05-8cca-1890b3fe3cf8",
  "data": {
    "items": [
      {
        "member_id": "b2b-e5eef42ad28a1220da",
        "shop_name": "一日三餐厨房旗舰店",
        "location": "邢台",
        "main_products": [
          "营地推车",
          "野营折叠桌椅",
          // … 1 more
        ],
        "factory_area_m2": 1500,
        "employee_count": 19,
        "trust_pass_years": 2,
        "url": "https://www.dataxapi.com/examples/1803928521782311",
        "is_sponsored": true,
        "rank": 1
      },
      // … 20 more
    ]
  },
  "page": {
    "next_cursor": "c1.KrSVs-1uz9Mn0T1Nj0n08QbrR6JdoO01Is6NW-6G",
    "cursor_expires_at": "2026-12-29T19:19:39.000Z",
    "has_more": true,
    "returned": 21
  },
  "warnings": [],
  "meta": {
    "capability": "alibaba_1688.factories.search",
    "result_status": "complete",
    "fetched_at": "2026-12-29T18:49:39.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.02",
      "currency": "USD",
      "balance_after": "9.98"
    }
  }
}
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Competitor price monitoring API: what a month costs](competitor-price-monitoring-api.md)
- [Taobao, JD.com, 1688, Xianyu data API for non-sellers](taobao-jd-1688-xianyu-product-data-api.md)
- Guide: [Taobao, 1688 and JD.com price API without a seller account, in English](../guides/taobao-1688-jd-prices-without-a-seller-account.md)
- Every platform in one table: [Product, price and review APIs: Amazon, eBay, Walmart, Temu, TikTok Shop, Taobao, JD.com, 1688 and more](../data-types/products.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/1688-factory-profile-catalog-match/
