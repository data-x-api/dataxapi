# How to track prices on Amazon, eBay, Walmart and Temu with one API

Yes, one key and one script cover all four, with no seller or developer account at any of them. Searching one keyword on Amazon, eBay, Walmart and Temu costs $0.01224 and gives you one price table; adding Etsy, AliExpress and Shopee brings it to $0.03124. After that, checking a fixed list of products by ID costs $0.003 each on Amazon and AliExpress, $0.005 on Temu and $0.0003 on Etsy, so 100 Amazon products once a day come to $9 a month.

```sh
python3 price_compare.py "jbl go 4" --site amazon,ebay,walmart,temu --must "go 4" --english --yes
```

The data comes from the product endpoints of [DataXAPI](https://dataxapi.com/?ref=gh-guide-en-marketplace-prices), paid by the call; errors are not charged. A new account has $0.10 of free credit with no card, enough for everything below.

Checked on December 24, 2026.

## Set up

Python 3.9 or later, nothing to install. Create a key in the [console](https://dataxapi.com/console/keys/?ref=gh-guide-en-marketplace-prices).

```sh
git clone --depth 1 https://github.com/data-x-api/ecommerce-data-api
cd ecommerce-data-api/examples
export DATAXAPI_API_KEY=your_key
```

## Step 1: one keyword, one price table

Without `--yes` a script only tells you the most it can cost. `--must` keeps the titles that contain a word, which drops other models.

```sh
python3 price_compare.py "jbl go 4" --site amazon,ebay,walmart,temu,etsy,aliexpress,shopee --must "go 4" --english
python3 price_compare.py "jbl go 4" --site amazon,ebay,walmart,temu,etsy,aliexpress,shopee --must "go 4" --english --yes
```

What it printed on December 24, 2026 (Walmart was asked 50 minutes after the others):

```text
Amazon US: 94 found, 18 kept. USD lowest 13.99, median 34.95 (15 priced)
eBay: 60 found, 26 kept. USD lowest 20.89, median 39.985 (26 priced)
Walmart: 4 found, 2 kept. USD lowest 33.99, median 34.47 (2 priced)
Temu: 40 found, 1 kept. USD lowest 36.91, median 36.91 (1 priced)
Etsy: 12 found, 4 kept. USD lowest 11.95, median 12.495 (4 priced)
AliExpress: 60 found, 2 kept. USD lowest 10.74, median 27.065 (2 priced)
Shopee: 20 found, 9 kept. SGD lowest 6.07, median 49.9 (9 priced)
```

`prices.csv` has one row per listing and opens in Excel. These seven gave 62 rows.

**Read the median, not the lowest price.** The five cheapest rows on Amazon are cases, everything kept on Etsy is a stand or a mount, and the four cheapest on Shopee are cases. Amazon's median, 34.95, is the price of the speaker itself. With only a few rows, as on Walmart, Temu, Etsy and AliExpress here, open the file and look.

## Step 2: watch fixed products every day

Pick the listings you care about from `prices.csv` and put them in `watch.txt`: site, product ID, your own note. On Amazon the ID is the 10-character ASIN.

```text
amazon B0D1J6DKKH Go 4 black
temu 602665505359170 Go 4 refurbished
aliexpress 3256812641726058 Go 4
etsy 4438541855 desk stand
```

```sh
python3 price_watch.py watch.txt --english
python3 price_watch.py watch.txt --english --yes
```

The first run, on December 24, 2026:

```text
4 on the list, 4 still to check today: at most $0.0113. Errors are not charged.
Amazon US Go 4 black: 34.95 USD, first record
Temu Go 4 refurbished: 36.91 USD, first record
AliExpress Go 4: 43.39 USD, first record
Etsy desk stand: 12.99 USD, first record
Added to history.csv. Charged $0.0113.
```

From the second day each line ends with the change, written like `down 5 (-10.0%, was 50 on 2026-12-24)`, or `no change`. Every price is added to `history.csv`, so that file is your price history. A product found once is not looked up again the same day, so an interrupted run can simply be repeated. One that is delisted or has no price gets a line of its own and is not counted as a price drop.

To run it daily at 9:00 from cron:

```text
0 9 * * * cd /path/to/ecommerce-data-api/examples && DATAXAPI_API_KEY=your_key python3 price_watch.py watch.txt --english --yes >> watch.log 2>&1
```

## Step 3: eBay and Walmart, by searching again

`price_watch.py` looks products up by ID on Amazon, Temu, AliExpress and Etsy. For eBay and Walmart, search the same words each day into a new file and compare the two tables. Both together cost $0.0033.

```sh
python3 price_compare.py "jbl go 4" --site ebay,walmart --must "go 4" --out go4-$(date +%F).csv --english --yes
```

Save this as `diff.py`:

```python
import csv, sys

old, new = ({(r["site"], r["id"]): r for r in csv.DictReader(open(p, encoding="utf-8-sig")) if r["price"]} for p in sys.argv[1:3])
both = old.keys() & new.keys()
for k in sorted(both):
    a, b = float(old[k]["price"]), float(new[k]["price"])
    if a != b:
        print(f"{k[0]} {a:g} -> {b:g}  {new[k]['title'][:40]}  {new[k]['link']}")
print(f"{len(both)} in both, {len(new.keys() - old.keys())} new, {len(old.keys() - new.keys())} gone")
```

Run it with the older file first: `python3 diff.py old.csv new.csv`. It prints the listings whose price changed, then a count. Two eBay searches ten minutes apart on December 24 gave:

```text
5 in both, 22 new, 21 gone
```

"Gone" means the listing was not in that day's results, which is not the same as delisted. eBay showed mostly different listings the second time, and the median went from 39.99 to 29.99 with them. So on eBay follow what the item sells for instead: [`ebay_sold.py`](ebay-sold-listings-api.md) takes up to 60 recent sales with their dates for $0.006.

## Prices and reviews of one Amazon product

Every endpoint is a plain HTTP call. This one gets the reviews shown on a product's Amazon page, up to 10 in one call and with no further pages, for $0.003:

```sh
curl -G "https://api.dataxapi.com/v1/amazon/products/reviews/list" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode "id=B0D1J6DKKH"
```

For the black Go 4 it returned 10 reviews on December 24, 2026. One of them:

```json
{
  "id": "RMPQHDRH3AKU9",
  "product_id": "B0D1J6DKKH",
  "text": "I should’ve bought this sooner honestly. The sound is great and is easy to connect to. ...",
  "rating": 5,
  "published_at": "2026-12-06T00:00:00.000Z"
}
```

The other marketplaces answer in the same shape: a list in `data.items`, one object in `data.item`, what the call cost in `meta.billing.amount`. Titles, prices, currencies, links and IDs have the same names everywhere, so one parser reads all seven.

## What it costs at your volume

| Job | A day | A month (30 days) |
|---|---:|---:|
| One keyword on Amazon, eBay, Walmart and Temu | $0.01224 | $0.37 |
| Ten keywords on those four | $0.1224 | $3.67 |
| One keyword on all seven | $0.03124 | $0.94 |
| 100 Amazon products by ASIN | $0.30 | $9.00 |
| 30 products: 10 each on Amazon, Temu and AliExpress | $0.11 | $3.30 |

The endpoints and their prices on December 24, 2026:

| Endpoint | What it does | A call |
|---|---|---:|
| [`amazon.enhanced.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/amazon/enhanced/products/search.md) | Amazon US search, up to 250 products with rank and sponsored marks | $0.00594 |
| [`ebay.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/ebay/products/search.md) | Live eBay US listings, up to 60 | $0.0003 |
| [`walmart.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/walmart/products/search.md) | Walmart US search, about 40 products, with ratings and sellers | $0.003 |
| [`temu.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/temu/products/search.md) | Temu search, up to 40 products | $0.003 |
| [`etsy.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/etsy/products/search.md) | Etsy search, with the shop | $0.002 |
| [`aliexpress.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/aliexpress/products/search.md) | AliExpress search, up to 60 products | $0.002 |
| [`shopee.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/shopee/products/search.md) | Shopee Singapore search | $0.015 |
| [`amazon.products.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/amazon/products/get.md) | One Amazon US product by ASIN | $0.003 |
| [`temu.products.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/temu/products/get.md) | One Temu product by ID | $0.005 |
| [`aliexpress.products.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/aliexpress/products/get.md) | One AliExpress product by ID | $0.003 |
| [`etsy.products.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/etsy/products/get.md) | One Etsy listing by ID | $0.0003 |
| [`amazon.products.reviews.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/amazon/products/reviews/list.md) | The reviews shown on an Amazon product page, up to 10, no paging | $0.003 |

Current prices are in [prices.json](https://dataxapi.com/prices.json?ref=gh-guide-en-marketplace-prices). The scripts put a price cap on every call, so if a price goes up they stop instead of paying more.

## How the marketplaces' own APIs differ

They are made for affiliates, partners and sellers, each under its own account:

| API | Who can use it |
|---|---|
| [Amazon Creators API](https://affiliate-program.amazon.com/creatorsapi/docs/en-us/introduction) | Amazon Associates with at least 10 qualifying sales in the past 30 days |
| [eBay Buy APIs](https://developer.ebay.com/api-docs/buy/static/buy-requirements.html) (live listings) | eBay partners who apply for production access; eBay says approval is not guaranteed |
| DataXAPI | Anyone with a key; any public product |

Both documents were read on December 24, 2026.

## Questions

**Which price do I get?** The listed price at the moment you ask. Where a product has several variants priced differently, it is the lowest one.

**Can I get past prices?** Your history starts with your first run. For what things actually sold for on eBay, [`ebay.sold.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/ebay/sold/list.md) returns up to 60 recent sales with price and date for $0.006.

**Which countries?** Amazon, eBay and Walmart are the US sites, in US dollars. Shopee is Singapore, in Singapore dollars. The script never mixes currencies when it works out a median.

**Can my AI assistant do this?** Yes. Connect the [MCP server](https://github.com/data-x-api/dataxapi/blob/main/docs/mcp.md) and ask in words; the prices are the same.

For Taobao, JD.com, 1688 and Xianyu, see [Chinese marketplace prices without a seller account](taobao-1688-jd-prices-without-a-seller-account.md).

More: [Guides by task](https://github.com/data-x-api/dataxapi/tree/main/docs/guides) · [All e-commerce scripts](https://github.com/data-x-api/ecommerce-data-api) · [Seven marketplaces side by side](https://dataxapi.com/answers/one-api-for-amazon-walmart-ebay-temu-shopee/?ref=gh-guide-en-marketplace-prices) · [Nine e-commerce data APIs compared](https://dataxapi.com/compare/ecommerce-product-data-apis/?ref=gh-guide-en-marketplace-prices)

The DataXAPI team
