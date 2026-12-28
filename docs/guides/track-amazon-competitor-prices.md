# How to track Amazon competitors: price, sellers and rank

With DataXAPI you check each rival's price, lowest offer and keyword rank once a day, and see in one table who is cutting prices and who is buying ads. 3 endpoints do it: Amazon search results with sponsored slots → Amazon product details → Amazon seller offers. The worked example below is 41 calls and costs $0.10594 in all; a failed call is not charged.

You end up with one table: each rival's price today, its lowest offer, its rank for your main keyword and whether that slot is an ad. Run it daily and you see who is cutting prices and who is buying ads.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| See how an Amazon US search ranks: position, sponsored or organic, price, rating and review count, up to 250 products a call | [`amazon.enhanced.products.search`](../apis/amazon/enhanced/products/search.md) | $0.00594 a call |
| Look up one Amazon US product by ASIN: title, description, current price, currency and every image | [`amazon.products.get`](../apis/amazon/products/get.md) | $0.003 a call |
| List who else sells an ASIN: each seller's name, price, currency and condition, with the Buy Box offer first | [`amazon.products.offers.list`](../apis/amazon/products/offers/list.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Step by step

### Step 1: Amazon search results with sponsored slots

Search your main keyword: up to 250 products in one call. `position` is the rank, `sponsored` says whether it is an ad, and `product_id` is the ASIN. One product can hold an ad and an organic slot: merge by `product_id` and keep both ranks. Pick the rivals to watch and keep their ASINs. ([Amazon search results with sponsored slots](../apis/amazon/enhanced/products/search.md), $0.00594 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.amazon.enhanced.products.search(query="coffee grinder")
print(result["data"]["items"])
```

### Step 2: Amazon product details

Look up each ASIN's current price. Keep `price` and `currency` together with the time. ([Amazon product details](../apis/amazon/products/get.md), $0.003 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.amazon.products.get(id="B004YAVF8I")
print(result["data"]["item"])
```

### Step 3: Amazon seller offers

With the same ASIN, see up to 50 sellers' offers. Take the lowest with `condition` New and set it beside the price from the step before. ([Amazon seller offers](../apis/amazon/products/offers/list.md), $0.002 / a call)

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.amazon.products.offers.list(id="B004YAVF8I")
print(result["data"]["items"])
```

## What the example costs

One search, then the price and the offers of 20 rivals: a day's run

| Endpoint | Calls | Price | Subtotal |
| --- | --- | --- | --- |
| [Amazon search results with sponsored slots](../apis/amazon/enhanced/products/search.md) | 1 | $0.00594 | $0.00594 |
| [Amazon product details](../apis/amazon/products/get.md) | 20 | $0.003 | $0.06 |
| [Amazon seller offers](../apis/amazon/products/offers/list.md) | 20 | $0.002 | $0.04 |
| Total | 41 |  | $0.10594 |

Prices are the prices in force when this page was built. A failed call costs nothing.

## Good to know

- We ran the three steps for the Logitech M185 (ASIN `B004YAVF8I`) on December 22: for logitech m185 wireless mouse it was 5th, not an ad, with 46,400 reviews and a price of $12.99; of its 11 offers the lowest new one was $12.99, the highest $18.99, and the lowest used one $8.05.
- Ranks and offers move all the time; watch for a week before you conclude.
- A new product may have a single seller; its product details are then enough.

## Without code, from the command line

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Amazon search results with sponsored slots, $0.00594 a call
npx dataxapi call amazon.enhanced.products.search 'query=coffee grinder'

# Amazon product details, $0.003 a call
npx dataxapi call amazon.products.get 'id=B004YAVF8I'

# Amazon seller offers, $0.002 a call
npx dataxapi call amazon.products.offers.list 'id=B004YAVF8I'
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> Use DataXAPI to search “summer running shoes” on Amazon US. List the top 20 with rank, ad or not, price and review count, then look up the lowest new offer on each, and put it in one table, marking those where an offer is below the page's price. Spend no more than $0.15.

## Read next

- [Competitor price monitoring API: what a month costs](../answers/competitor-price-monitoring-api.md)
- [How to have AI compare prices across marketplaces](../answers/compare-prices-across-marketplaces-with-ai.md)
- [One API for Amazon, Walmart, eBay and Etsy product data](../answers/one-api-for-amazon-walmart-ebay-temu-shopee.md)
- Guide: [How to track prices on Amazon, eBay, Walmart and Temu with one API](../guides/track-prices-amazon-ebay-walmart-temu.md)
- Every platform in one table: [Product, price and review APIs: Amazon, eBay, Walmart, Temu, TikTok Shop, Taobao, JD.com, 1688 and more](../data-types/products.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/guides/track-amazon-competitor-prices/
