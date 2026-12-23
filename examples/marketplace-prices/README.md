# 同款鼠标卖多少钱？ / Compare Amazon and eBay listing prices

用 DataXAPI 各查一页美国站商品，按型号筛选，把保留和排除的商品一起写进 CSV。每站每页 $0.0003 起，两站总上限 $0.0006。

Compare asking prices for one model using [Amazon search](https://dataxapi.com/apis/amazon/products/search/?ref=gh-marketplace-prices) and [eBay listings](https://dataxapi.com/apis/ebay/products/search/?ref=gh-marketplace-prices). Both endpoints are in preview. Each search starts at $0.0003 per page. This script caps each at $0.0003 and never follows a second page.

## Run / 运行

在本目录使用 Python 3.9 或更新版，把 [Key](https://dataxapi.com/console/keys/?ref=gh-marketplace-prices) 放进环境变量 `DATAXAPI_API_KEY`。查询词用于搜索，`--must` 指定标题中要保留的完整型号。

Use Python 3.9+ in this directory. Set `DATAXAPI_API_KEY` in your environment. The first script command previews the total locally. Add `--yes` to search.

```sh
pip install dataxapi
python3 compare.py "logitech m185 wireless mouse" --must m185
python3 compare.py "logitech m185 wireless mouse" --must m185 --yes
```

## Results / 怎样读价格

2026-12-23 实跑。Amazon 只有一个候选，不能据此判断整个平台更贵。检查标题和链接，尤其留意缺接收器、成色和多件装，运费和税另算。

| Site | Listings | Candidates | Lowest asking price | Median asking price |
|---|---:|---:|---:|---:|
| Amazon | 16 | 1 | USD 16.99 | USD 16.99 |
| eBay | 60 | 22 | USD 9.00 | USD 14.47 |

These are candidate listings from 23 December 2026. Check each link before comparing specifications, condition, shipping or tax. A single Amazon match tells you little about the market.

- `listings.csv` keeps every row with `market`, `kept`, `price`, `currency`, `condition`, `title` and `url`. Open the CSV as text to review the filters. Prices are grouped by currency.
- Amazon US returns display text in `ext.price_text` with `view=full`. Only plain dollar amounts qualify. Amazon condition is unverified. eBay supplies `price` and `currency`. The example rejects price ranges and requires a new condition label it recognizes, including the Spanish label observed in the results.
- Keep `search.json` and the saved pages if interrupted. Repeat the same command promptly to reuse the request keys and fetch only missing pages. Repeating after both pages are saved recalculates locally. For a different search or a fresh price check, start in another directory.

中断后保留本地文件，用原命令续取。两页齐全后可以换筛选条件重新计算。调用来源标记为 `gh-marketplace-prices`，单价核对见[实时价目](https://dataxapi.com/prices.json?ref=gh-marketplace-prices)。
