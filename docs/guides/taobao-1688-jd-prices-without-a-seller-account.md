# Taobao, 1688 and JD.com price API without a seller account, in English

You can look up any public product on Taobao, JD.com, 1688 and Xianyu (Goofish) with one API key. You sign up with an email address or a Google account: no seller account, no Chinese phone number, no approval. One keyword on all four costs $0.072. For a 1688 offer, another $0.005 gets the minimum order, and the wholesale price and stock of its variants, where the offer states them. English keywords work, but on Taobao and Xianyu a Chinese one finds better matches.

```sh
python3 price_compare.py "timemore c3" --site taobao,jd,alibaba_1688,xianyu --english --yes
```

The data comes from [DataXAPI](https://dataxapi.com/?ref=gh-guide-en-china-prices), paid by the call; errors are not charged. A new account has $0.10 of free credit with no card, enough for step 1 and a few 1688 offers.

Checked on December 24, 2026.

## Which site to look at

| Site | What the price is | Use it to |
|---|---|---|
| 1688 | Wholesale, in yuan, with a minimum order where the offer states one | Find what a factory or trader charges |
| Taobao and Tmall | Retail | See what buyers in China pay |
| JD.com | Retail, JD's own stock and shops | Check a brand's price and variants |
| Xianyu (Goofish) | Second-hand asking prices | See resale value, or find discontinued items |

## Set up

Python 3.9 or later, nothing to install. Create a key in the [console](https://dataxapi.com/console/keys/?ref=gh-guide-en-china-prices).

```sh
git clone --depth 1 https://github.com/data-x-api/ecommerce-data-api
cd ecommerce-data-api/examples
export DATAXAPI_API_KEY=your_key
```

## Step 1: one keyword on four sites

Without `--yes` the script only tells you the most it can cost.

```sh
python3 price_compare.py "timemore c3" --site taobao,jd,alibaba_1688,xianyu --must c3 --english
python3 price_compare.py "timemore c3" --site taobao,jd,alibaba_1688,xianyu --must c3 --english --yes
```

The output on December 24, 2026, for a coffee grinder made in China and sold worldwide:

```text
4 site(s), one page each: at most 4 calls, $0.072. Errors are not charged.
Taobao: 20 found, 20 kept. CNY lowest 82, median 460.78 (20 priced)
JD.com: 20 found, 13 kept. CNY lowest 352.91, median 679.55 (13 priced)
1688: 49 found, 9 kept. CNY lowest 18, median 269 (9 priced)
Xianyu: 20 found, 11 kept. CNY lowest 15, median 39.99 (11 priced)
53 rows written to prices.csv. Charged $0.072.
```

Everything is in `prices.csv`: site, price, currency, title, link and product ID. The lowest prices are not grinders: the two 1688 offers at 18 yuan are storage bags, and the cheapest Xianyu listing is a part. The first 1688 offer that names Timemore's C3S is 269 yuan, and step 2 shows what that buys. On JD.com a title ends with the variant the price is for: the one at 352.91 is a C2 MAX, not a C3. Titles from 1688 come back in English; those from Taobao, JD.com and Xianyu are in Chinese.

## Should you search in English or Chinese?

Use Chinese for Taobao and Xianyu; on 1688 it made no difference. We ran the same search again with `"泰摩 C3 磨豆机"`, the brand, the model and the word for grinder, and kept the same `--must c3`:

| Site | English: kept, median | Chinese: kept, median | In both |
|---|---:|---:|---:|
| Taobao | 20, 460.78 yuan | 20, 218 yuan | 2 |
| JD.com | 13, 679.55 yuan | 9, 528 yuan | 3 |
| 1688 | 9, 269 yuan | 9, 269 yuan | 9 |
| Xianyu | 11, 39.99 yuan | 20, 208.50 yuan | 1 |

On Xianyu 8 of the 11 English matches were parts such as dust caps and magnetic cups, while the Chinese search brought back grinders. If you do not know the Chinese name, search 1688 or Taobao in English first and copy the words from a Taobao title.

## Step 2: 1688 minimum order and variant prices

A 1688 search shows one price per offer, the lowest. What you pay depends on the variant and the quantity. Take the `id` of the offers you like from `prices.csv` and save this as `offers.py` in the same folder:

```python
import csv, sys
import dataxapi

dataxapi.EN = True  # error messages in English
api, rows = dataxapi.Api("gh-guide-en-china-prices"), []
for number in sys.argv[1:]:
    item = api.call("alibaba_1688.products.get", id=number, view="full", max_price="0.005")["data"]["item"]
    more = item.get("ext") or {}
    variants = more.get("variants") or []
    print(f"{number}: from {item['price']} to {more.get('price_max') or item['price']} {item['currency']}, minimum order {more.get('minimum_order')}, {len(variants)} variants")
    rows += [[number, more.get("minimum_order"), dataxapi.cell(v.get("name")), v.get("price"), v.get("stock"), item["url"]] for v in variants]
with open("variants.csv", "w", encoding="utf-8-sig", newline="") as f:
    csv.writer(f).writerows([["id", "minimum_order", "variant", "price_cny", "stock", "link"], *rows])
print(f"{len(rows)} variants written to variants.csv. Charged ${api.charged}.")
```

```sh
python3 offers.py 1014938757959 960328769214 651327071164
```

```text
1014938757959: from 78 to 90 CNY, minimum order 1, 12 variants
960328769214: from 78 to 90 CNY, minimum order 1, 12 variants
651327071164: from 269 to 326 CNY, minimum order 1, 13 variants
37 variants written to variants.csv. Charged $0.015.
```

`variants.csv` shows what each price is for. From the last offer, with the names translated (the file has them in Chinese):

| Variant | Price, yuan | Stock |
|---|---:|---:|
| Chestnut C2S, black | 269 | 1,000 |
| Chestnut C3S, black | 289 | 1,638 |
| Chestnut C3 ESP, black | 308 | 500 |
| Chestnut C5, black | 314 | 500 |
| Chestnut C5 ESP, black | 326 | 500 |

The search price of 269 is the C2S, not the C3S. The other two offers list the same 12 variants at the same prices, 78 to 90 yuan depending on the burr. Neither title names Timemore, so ask before you take them for the brand.

An offer that states no minimum order, variant price or shipping fee leaves that field empty (`None` in the output). Empty is not 0: ask the seller before you work out a cost.

## Step 3: check the same products again

`price_watch.py` looks up fixed products by ID and tells you what changed since the last time: $0.005 each on JD.com and 1688, $0.015 on Xianyu. One product per line, site first:

```text
jd 10240430464687 C3S white
alibaba_1688 651327071164 C3S wholesale
xianyu 1109895113002 used C3
```

```sh
python3 price_watch.py watch.txt --english --yes
```

On December 24 it printed:

```text
3 on the list, 3 still to check today: at most $0.025. Errors are not charged.
JD.com C3S white: 528 CNY, first record
1688 C3S wholesale: 269 CNY, first record
Xianyu used C3: 138 CNY, first record
Added to history.csv. Charged $0.025.
```

How the daily comparison reads, and how to schedule it, is in [tracking prices with one script](track-prices-amazon-ebay-walmart-temu.md#step-2-watch-fixed-products-every-day). For Taobao, search the same words again into another file; that guide's `diff.py` compares the two by product ID. The results can differ from one search to the next, so a missing product is not necessarily delisted.

## What it costs at your volume

| Job | Calls | Cost |
|---|---:|---:|
| One keyword on all four sites | 4 | $0.072 |
| 1688 only: one keyword and 20 offers in full | 21 | $0.102 |
| 1688 only: 10 keywords and 100 offers in full | 110 | $0.52 |
| 50 JD.com products once a day, a month | 1,500 | $7.50 |

The endpoints and their prices on December 24, 2026:

| Endpoint | What it does | A call |
|---|---|---:|
| [`taobao.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/taobao/products/search.md) | Search Taobao and Tmall, up to 20 products | $0.03 |
| [`jd.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/jd/products/search.md) | Search JD.com, up to 20 products a page | $0.02 |
| [`alibaba_1688.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/alibaba_1688/products/search.md) | Search 1688, up to 60 offers a page | $0.002 |
| [`xianyu.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/xianyu/products/search.md) | Search Xianyu, up to 20 listings | $0.02 |
| [`alibaba_1688.products.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/alibaba_1688/products/get.md) | One 1688 offer; `view=full` adds the minimum order, variant prices and stock, and shipping fee where the offer states them | $0.005 |
| [`jd.products.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/jd/products/get.md) | One JD.com product | $0.005 |
| [`xianyu.products.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/xianyu/products/get.md) | One Xianyu listing | $0.015 |
| [`jd.products.skus.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/jd/products/skus/list.md) | Up to 5 variants of a JD.com product: name, price, in stock or not (not used by the scripts) | $0.025 |
| [`alibaba_1688.products.image.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/apis/alibaba_1688/products/image/search.md) | The 5 closest 1688 offers to a product photo (not used by the scripts) | $0.015 |

Current prices are in [prices.json](https://dataxapi.com/prices.json?ref=gh-guide-en-china-prices). Every call carries a price cap, so if a price goes up the scripts stop instead of paying more.

## How the official APIs differ

- **Taobao.** `taobao.products.search` sounds like a search API, but its [document](https://developer.alibaba.com/docs/api.htm?apiId=5) says it is for Tmall merchants publishing products and is not a product search API.
- **1688.** The [open platform](https://open.1688.com/doc/apiAuth.htm) is for software that links a store: it takes an app, and a member's authorisation for data that is not public.
- **JD.com.** On [JD Union](https://union.jd.com/openplatform/api), the affiliate platform, keyword search needs an advanced permission you apply for.

These were read on December 22, 2026. All three serve merchants, their software or affiliates; the endpoints above read public product data. The four platforms side by side: [Taobao, JD.com, 1688 and Xianyu data for non-sellers](https://dataxapi.com/answers/taobao-jd-1688-xianyu-product-data-api/?ref=gh-guide-en-china-prices).

## Questions

**Do I need a proxy, cookies or a logged-in account?** No. You send a keyword or a product ID and get JSON back.

**Is the price what I would pay?** It is the listed price, in yuan. Coupons, member prices and shipping can change what you pay.

**I only have a photo.** `alibaba_1688.products.image.search` takes the address of an image and returns the 5 closest offers for $0.015.

**Can I page through more results?** On JD.com and 1688, yes: send `page.next_cursor` back as `cursor`; each page is a call. Taobao and Xianyu give one page, up to 20 items, so use several narrower keywords.

More: [Guides by task](https://github.com/data-x-api/dataxapi/tree/main/docs/guides) · [Taobao](https://dataxapi.com/apis/taobao/?ref=gh-guide-en-china-prices), [1688](https://dataxapi.com/apis/alibaba_1688/?ref=gh-guide-en-china-prices), [JD.com](https://dataxapi.com/apis/jd/?ref=gh-guide-en-china-prices) and [Xianyu](https://dataxapi.com/apis/xianyu/?ref=gh-guide-en-china-prices) endpoints · [E-commerce scripts](https://github.com/data-x-api/ecommerce-data-api)

The DataXAPI team
