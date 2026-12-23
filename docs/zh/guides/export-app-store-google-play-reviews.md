# App Store 和 Google Play 的用户评价怎么批量导出，按版本看差评

把应用链接交给下面的脚本，就能导出成 CSV，并打印每个版本有多少差评。自己的、竞品的都能导，不用开发者账号。每页 $0.003，App Store 一页 30 条，Google Play 一页 40 条，导出 200 条 Google Play 评价实付 $0.015。

**一次最多导多少**：App Store 每个国家最新 500 条，Google Play 每种语言最新 200 条。这是 2026-12-23 实测的上限，个别应用更少，比如 Instagram 美国区只到 150 条。App Store 换国家、Google Play 换语言，是另一批评价，可以分开导；想攒完整记录，从今天开始定期导。

核对日期：2026-12-23。

## 准备

需要 Python 3.9 以上，不用装别的包。Key 在 [DataXAPI 控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-app-reviews)建，新账户有 $0.10 免费额度，不用绑卡，够导 33 页。

```sh
git clone --depth 1 https://github.com/data-x-api/dataxapi
cd dataxapi/examples/app-reviews
export DATAXAPI_API_KEY=你的Key
```

## 导出 Google Play 评价

包名在商店链接的 `id=` 后面，直接贴整个链接也行。第一条命令只报价：

```sh
python3 app_reviews.py net.osmand --region us --lang en --out osmand.csv
python3 app_reviews.py net.osmand --region us --lang en --out osmand.csv --yes
```

2026-12-23 真跑，例子是开源地图 OsmAnd。版本太多，这里只留评价 10 条以上的：

```text
Google Play net.osmand（us/en）：最多再取 5 页、200 条，最多 $0.015，出错不收费。

| 版本 | 评价 | 2 星及以下 | 占比 | 平均分 |
|---|---:|---:|---:|---:|
| 5.5.3 | 11 | 4 | 36% | 3.5 |
| 5.4.11 | 37 | 8 | 22% | 4.1 |
| 5.4.10 | 17 | 4 | 24% | 4.0 |
| 5.4.6 | 25 | 12 | 48% | 2.8 |
| 5.4.4 | 25 | 12 | 48% | 3.0 |
| 5.3.10 | 21 | 4 | 19% | 4.2 |
| 没写版本 | 32 | 19 | 59% | 2.6 |

写了 200 条到 osmand.csv，累计花费 $0.015。
取到头了：再往前的评价接口不给。过几天要新评价，换一个 --out 再跑。
```

这 200 条从 8 月 29 日到 12 月 22 日。5.4.4 和 5.4.6 的差评占比是 48%，到 5.4.10、5.4.11 降到两成多。每个版本只有几十条，拿来决定先读哪一版的差评够用，不够证明是哪次改动引起的。

## 导出 App Store 评价

链接里带了国家，就不用写 `--region`：

```sh
python3 app_reviews.py https://apps.apple.com/cn/app/id414478124 --pages 20 --out wechat.csv --yes
```

2026-12-23 真跑，微信中国区，取了 17 页到头：

```text
| 版本 | 评价 | 2 星及以下 | 占比 | 平均分 |
|---|---:|---:|---:|---:|
| 8.0.81 | 499 | 330 | 66% | 2.2 |
| 8.0.65 | 1 | 1 | 100% | 1.0 |

写了 500 条到 wechat.csv，累计花费 $0.051。
```

500 条只覆盖 12 月 16 日到 22 日，几乎全是一个版本。这种量的应用，要比两个版本，得在新版本发布前后各导一次。

别把 66% 当成用户满意度。会写评价的多半是有话要说的人，它和商店页上的总评分是两回事。

## 常用参数

| 参数 | 用来做什么 |
|---|---|
| `--pages 20` | 最多取几页，默认 5 |
| `--since 2026-12-01` | 只要这天以后的，取到更早的就停，省钱 |
| `--region us` | 国家。App Store 每个国家是不同的评价 |
| `--lang de` | 语言，只对 Google Play 有用 |
| `--bad 3` | 3 星也算差评，默认 2 星及以下 |
| `--out 文件名` | 换应用、换语言、换日期都要换文件名 |

**Google Play 要多拿，换语言，别换国家。** 我们拿 OsmAnd 试过：同是英语，美国和德国给的第一页 40 条全部在同一批里；同是美国，英语和德语一条都不重合。

## 断了怎么接着取

用同一条命令再跑一次。脚本每取完一页就存进度，发请求前先记下这一页的编号，所以断在半路的那一页也只扣一次。2026-12-23 实测：取第 3 页时强制结束进程，重新运行后从第 3 页接上，4 页一共扣了 $0.012，没有多扣。

要在一小时内接着跑。超过一小时，翻页的位置会失效，脚本会告诉你，已经取到的都写进 CSV。这时换一个 `--out`，从第一页重新取。

## 按你的量算一次总价

| 做什么 | 页数 | 花费 |
|---|---:|---:|
| 一个应用，Google Play 英语取满 200 条 | 5 | $0.015 |
| 一个应用，App Store 中国区取满 500 条 | 17 | $0.051 |
| 10 个竞品，两个商店都取满 | 220 | $0.66 |
| 10 个竞品，每个商店每周取 2 页新的，四周 | 160 | $0.48 |

用到的接口，单价是 2026-12-23 的：

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`app_store.apps.reviews.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/app_store/apps/reviews/list.md) | 一个应用在一个国家的评价，一页 30 条 | $0.003 |
| [`google_play.apps.reviews.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/google_play/apps/reviews/list.md) | 一个应用某种语言的评价，一页 40 条 | $0.003 |

最新价格在[价目表](https://dataxapi.com/prices.json?ref=gh-guide-app-reviews)。脚本给每页都带了限价，涨价了会停下，不会多扣。

## 和官方办法有什么不同

| 办法 | 能拿谁的 | 能拿多少 |
|---|---|---|
| 本文的脚本 | 任何应用 | 两个商店一种格式，自动翻页、去重、断了接着取，每页 $0.003 |
| [网页导出工具](https://dataxapi.com/zh/tools/app-review-export/?ref=gh-guide-app-reviews) | 任何应用 | 每次最近 100 条，每天免费 3 次，不写代码 |
| 苹果公开评价流 | 任何应用，只有 App Store | 每个国家最新 500 条，免费，翻页、去重和存表要自己写 |
| [App Store Connect API](https://developer.apple.com/documentation/appstoreconnectapi/get-v1-apps-_id_-customerreviews) | 自己的应用 | 要开发者账号生成密钥，能按地区和星级筛 |
| [Google Play Developer API](https://developers.google.com/android-publisher/reply-to-reviews) | 自己的应用 | 只给最近一周新增或改过、带文字的评价 |
| [Play 管理中心的月度 CSV](https://support.google.com/googleplay/android-developer/answer/6135870?hl=zh-Hans) | 自己的应用 | 按月存放的历史评价，用 gsutil 下载 |

官方的三种只管自己账号里的应用。看竞品，或要把两个商店放进一张表，用脚本。

## 常见问题

**能导出半年前的评价吗？** 评价少的应用可以，OsmAnd 的 200 条往前覆盖了近四个月。评价多的不行，ChatGPT 的 Google Play 英语评价，取满 5 页只往前覆盖了不到一小时。

**为什么写进 CSV 的比页数乘 40 少？** 前后两页有时会重复，脚本按编号去掉了。多邻国取 5 页写了 196 条，ChatGPT 写了 160 条。

**CSV 里有用户名吗？** 没有。有版本、星级、时间、标题、正文、链接和编号，Google Play 的还有开发者回复。

**差评太多怎么归类？** 在 Excel 里筛出 1 到 2 星，把正文那一列交给 AI 按问题分组，再回到原文核对每组的例子。[从应用评价里找抱怨](https://dataxapi.com/zh/guides/find-complaints-in-app-reviews/?ref=gh-guide-app-reviews)有完整做法。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [App Store](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/app_store.md)、[Google Play](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/google_play.md)全部接口

DataXAPI 团队
