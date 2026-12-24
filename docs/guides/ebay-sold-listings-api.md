# How to get eBay sold listings data with an API

One call to `ebay.sold.list` with a keyword returns up to 60 recent eBay US sales, each with the sold price, the date and time it sold, its condition and whether an offer was accepted. It costs $0.006 and needs no eBay developer account. The script below makes that call, splits the sales by title into single items, kits, faulty ones and accessories, prints the median of each and saves a CSV.

```sh
python3 ebay_sold.py "canon eos m50" --must m50 --skip "mark ii" --english --yes
```

The data comes from [DataXAPI](https://dataxapi.com/?ref=gh-guide-en-ebay-sold), paid by the call; errors are not charged. To check one item without code, the [eBay sold price checker](https://dataxapi.com/tools/ebay-sold-prices/?ref=gh-guide-en-ebay-sold) is free 3 times a day.

Checked on December 24, 2026.

## Set up

Python 3.9 or later, nothing to install. Create a key in the [console](https://dataxapi.com/console/keys/?ref=gh-guide-en-ebay-sold); a new account has $0.10 of free credit with no card, enough for 16 searches.

```sh
git clone --depth 1 https://github.com/data-x-api/ecommerce-data-api
cd ecommerce-data-api/examples
export DATAXAPI_API_KEY=your_key
```

## Get the sold price of one model

The first command only shows the price. `--must` keeps the titles that name your model, `--skip` leaves out the next model, whose name contains it.

```sh
python3 ebay_sold.py "canon eos m50" --must m50 --skip "mark ii" --kit kit,bundle,lot,lens,mm --english
python3 ebay_sold.py "canon eos m50" --must m50 --skip "mark ii" --kit kit,bundle,lot,lens,mm --english --yes
```

The output on December 24, 2026:

```text
1 call, at most $0.006. Errors are not charged.
60 sold, 2026-12-15 to 2026-12-23.

| Group | Sold | Lowest | Median | Highest |
|---|---:|---:|---:|---:|
| single item | 8 | 269.65 USD | 331.74 USD | 402.99 USD |
| kit or bundle | 34 | 189.56 USD | 382.06 USD | 550 USD |
| faulty | 1 | 150 USD | 150.00 USD | 150 USD |
| something else | 17 | 162.5 USD | 399.99 USD | 550 USD |

Single items without accepted offers: 7 sold, median 315.00.
60 rows written to sold.csv. Charged $0.006.
```

So an M50 body on its own sells for about $315. The median of all 60 sales is $384.56, because most of them are kits with a lens and 16 are the newer M50 Mark II.

`sold.csv` has one row per sale: `group`, `price`, `currency`, `sold_on`, `condition`, `offer_accepted`, `title`, `link`, `id`.

## Why the average of all sales is wrong

A search for one model also brings back kits, broken units and batteries that fit it. The script sorts each title by plain rules, in this order:

| Group | Rule | Option |
|---|---|---|
| something else | The title lacks a `--must` word or has a `--skip` word | `--must m50`, `--skip "mark ii"` |
| accessory | "for" or "fits" comes before the model, as in "Battery for Canon M50", or the title says "box only" | |
| faulty | The condition or the title says parts, broken, untested and the like | `--faulty "for parts,broken"` |
| kit or bundle | The title has a kit word | `--kit kit,bundle,lot,lens` |
| single item | Everything else | |

Set the kit words for your product: `lens,mm` suits a camera, `games,controllers` a console, `box,papers` a watch. Titles are written by sellers, so open `sold.csv`, look at the cheapest and dearest rows of the group you use, and adjust the words.

**Accepted offers are counted apart.** `ext.best_offer_accepted` says whether the buyer's offer was accepted; where it was, the price shown can be above what was paid, as the [field list](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/ebay/sold/list.md#returned-fields) notes. The last line of the output leaves those sales out, and that is the median to price from.

## Call it from your own code

```sh
curl -G "https://api.dataxapi.com/v1/ebay/sold/list" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode "query=canon eos m50 mark ii" \
  --data-urlencode "view=full"
```

The first of the 60 items it returned on December 24, 2026, without its images:

```json
{
  "id": "366897611407",
  "url": "https://www.ebay.com/itm/366897611407",
  "title": "Canon EOS M50 Mark II Mirrorless with 15-45mm Lens (Black)",
  "price": "400",
  "currency": "USD",
  "ext": {
    "sold_at": "2026-12-23T03:06:00.000Z",
    "condition": "Pre-owned",
    "best_offer_accepted": false
  }
}
```

`view=full` adds the `ext` fields and costs the same.

## Keep a price history

One call goes back as far as the latest 60 sales: 8 days for "canon eos m50", 25 for "canon eos m50 mark ii". For a longer record, run it once a day into a new file and drop repeats by `id`:

```sh
python3 ebay_sold.py "canon eos m50" --must m50 --skip "mark ii" --kit kit,bundle,lot,lens,mm --out m50-$(date +%F).csv --english --yes
```

```python
import csv, glob, statistics

sales = {r["id"]: r for name in sorted(glob.glob("m50-*.csv")) for r in csv.DictReader(open(name, encoding="utf-8-sig"))}
months = {}
for r in sales.values():
    if r["group"] == "single item" and not r["offer_accepted"]:
        months.setdefault(r["sold_on"][:7], []).append(float(r["price"]))
for month, prices in sorted(months.items()):
    print(month, len(prices), "sold, median", statistics.median(prices))
```

After the first day it prints `2026-12 7 sold, median 315.0`. Each month gets its own line as the files add up.

## What it costs at your volume

| Job | Calls | Cost |
|---|---:|---:|
| One model, once | 1 | $0.006 |
| 100 models, once | 100 | $0.60 |
| One model once a day, a month | 30 | $0.18 |
| 100 models once a week, four weeks | 400 | $2.40 |

The endpoints and their prices on December 24, 2026:

| Endpoint | What it does | A call |
|---|---|---:|
| [`ebay.sold.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/ebay/sold/list.md) | Up to 60 sold items for a keyword, with price, time and condition | $0.006 |
| [`ebay.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/ebay/products/search.md) | Up to 60 live listings, to compare asking prices with sold ones | $0.0003 |

Current prices are in [prices.json](https://dataxapi.com/prices.json?ref=gh-guide-en-ebay-sold). The script puts a price cap on the call, so if the price goes up it stops instead of paying more.

## Does eBay have an official API for sold listings?

Not one a new developer can use. Checked against eBay's own documents in December 2026:

| eBay API | Sold prices | Who can use it |
|---|---|---|
| Finding API, `findCompletedItems` | Had them | Nobody: [retired on February 4, 2025](https://developer.ebay.com/develop/api-deprecation-status) |
| Marketplace Insights API | Yes | [Not open to new users](https://developer.ebay.com/api-docs/buy/static/ref-buy-browse-filters.html) |
| Browse API | No, live listings only | [Approved partners](https://developer.ebay.com/api-docs/buy/static/buy-requirements.html) in production |

## Questions

**Can I filter by condition?** Yes, on your side: `ext.condition` has the words eBay shows, such as Brand New or Pre-Owned, and the CSV has them in `condition`.

**Which eBay site?** The US site, in US dollars.

**Is shipping included?** The endpoint returns the sold price and has no shipping field; `link` opens the listing.

**Can I search by UPC or part number?** The query is a keyword search over titles, so a part number works when sellers put it in the title.

For asking prices on eBay beside Amazon, Walmart and Temu, see [tracking prices with one script](track-prices-amazon-ebay-walmart-temu.md).

More: [Guides by task](https://github.com/data-x-api/dataxapi/tree/main/docs/guides) · [E-commerce scripts](https://github.com/data-x-api/ecommerce-data-api) · [What each eBay API gives](https://dataxapi.com/answers/ebay-sold-listings-api/?ref=gh-guide-en-ebay-sold)

The DataXAPI team
