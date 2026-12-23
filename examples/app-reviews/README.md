# 导出 App Store 和 Google Play 评价 / Export app reviews

把一个应用的用户评价存成 CSV，并按版本数差评。自己的、竞品的都行，不用开发者账号。每页 $0.003：App Store 一页 30 条，每个国家最多 500 条；Google Play 一页 40 条，每种语言最多 200 条。

Save any public app's reviews as CSV and count the low ratings by version. $0.003 a page: 30 reviews from the App Store (up to the latest 500 per country), 40 from Google Play (up to the latest 200 per language).

## Run / 运行

只用 Python 标准库，3.9 以上。[Key](https://dataxapi.com/console/keys/?ref=gh-app-reviews) 放进环境变量 `DATAXAPI_API_KEY`。不加 `--yes` 只报价。

Standard library only, Python 3.9+. Put your [key](https://dataxapi.com/console/keys/?ref=gh-app-reviews) in `DATAXAPI_API_KEY`. Without `--yes` the script only states the most it can cost.

```sh
python3 app_reviews.py net.osmand --region us --lang en --out osmand.csv
python3 app_reviews.py net.osmand --region us --lang en --out osmand.csv --yes
python3 app_reviews.py https://apps.apple.com/cn/app/id414478124 --pages 20 --out wechat.csv --yes
```

## Results / 结果

2026-12-23 实跑 / Run on 23 December 2026:

| App | Store | Pages | Reviews | Charged |
|---|---|---:|---:|---:|
| OsmAnd | Google Play, US, English | 5 | 200 | $0.015 |
| WeChat | App Store, China | 17 | 500 | $0.051 |

- 中断了一小时内用同一条命令再跑，从断的那页接着取，付过的页不再付。 / Interrupted? Run the same command within an hour: it goes on from the page it stopped at, and pages already paid for are not charged again.
- `--since 2026-12-01` 取到这一天为止；`--bad 3` 把 3 星也算差评。 / `--since` stops at a date; `--bad 3` counts three stars as low too.

参数、按版本看差评和总价见[中文教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/export-app-store-google-play-reviews.md)。接口说明 / Endpoint reference: [App Store](https://dataxapi.com/apis/app_store/?ref=gh-app-reviews) · [Google Play](https://dataxapi.com/apis/google_play/?ref=gh-app-reviews)
