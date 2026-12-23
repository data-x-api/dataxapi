# 怎么批量查淘宝、京东、1688、闲鱼的商品价格，每天盯竞品涨跌

能查，不用是商家，也不用登录店铺账号。两个脚本就够：`price_compare.py` 用一个词同时搜四个平台，存成一张价格表，一个词 $0.072；`price_watch.py` 按商品编号每天查你指定的几件，自动算涨跌，京东和 1688 每件 $0.005，闲鱼每件 $0.015。每天盯 30 件（三个平台各 10 件），一个月 $7.5。淘宝目前不能按编号查单件，用搜索结果前后对比，做法在第三步。

数据来自 [DataXAPI](https://dataxapi.com/zh/?ref=gh-guide-price-monitoring) 的商品接口，按次付费，出错不收费。新账户有 $0.10 免费额度，不用绑卡，够把第一步跑一遍。

核对日期：2026-12-23。

## 准备

需要 Python 3.9 以上，不用装别的包。Key 在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-price-monitoring)建。

```sh
git clone --depth 1 https://github.com/data-x-api/ecommerce-data-api
cd ecommerce-data-api/examples
export DATAXAPI_API_KEY=你的Key
```

## 第一步：一个词查四个平台

不加 `--yes` 只报价，不调用：

```sh
python3 price_compare.py "罗技M185 无线鼠标" --site taobao,jd,alibaba_1688,xianyu --must m185
python3 price_compare.py "罗技M185 无线鼠标" --site taobao,jd,alibaba_1688,xianyu --must m185 --yes
```

2026-12-23 真跑的输出：

```text
4 个平台各一页：最多调用 4 次、$0.072，出错不收费。
淘宝：20 件，留下 19 件。CNY 最低 19、中位 34（19 件）
京东：20 件，留下 13 件。CNY 最低 61.2、中位 94（13 件）
1688：60 件，留下 20 件。CNY 最低 9、中位 38.85（20 件）
闲鱼：20 件，留下 20 件。CNY 最低 12、中位 18.88（20 件）
写了 72 行到 prices.csv，实际花费 $0.072。
```

`prices.csv` 每行是平台、价格、货币、标题、链接和商品编号，Excel 能直接打开。

**看中位价，别看最低价。** 上面 1688 最低的 ¥9 是标题带 M185 的其他鼠标，¥11 的是鼠标收纳包；闲鱼 ¥12 的三件里两件不带接收器；淘宝 ¥19 的里面有单卖的接收器。`--must m185` 只保证标题里有这个型号，规格和成色要点开链接看。1688 的标题有时是英文，`--must` 写型号比写中文词稳。

## 第二步：固定几件，每天看涨跌

从 `prices.csv` 里挑出要盯的商品，把编号写进 `watch.txt`，每行是平台、编号、备注：

```text
jd 10235344282890 竞品A 盒装灰
jd 10240367864354 竞品B 黑灰
alibaba_1688 678602765484 货源C
xianyu 1107180819209 全新未拆
```

```sh
python3 price_watch.py watch.txt
python3 price_watch.py watch.txt --yes
```

2026-12-23 第一次跑：

```text
清单 4 件，今天还要查 4 件，最多 $0.030，出错不收费。
京东 竞品A 盒装灰：94，第一次记
京东 竞品B 黑灰：84，第一次记
1688 货源C：39，第一次记
闲鱼 全新未拆：22，第一次记
记到 history.csv，实际花费 $0.030。
```

从第二天起，每行后面会写和上一次比的结果，例如“降了 5（-5.3%，2026-12-22 是 94）”，没动就写“没变”。每次的价格都加在 `history.csv` 末尾，拿它画走势就行。查到一件存一件，中途断了，当天再跑只查剩下的。下架或没标价的商品会单独提示，不会当成降价。

把第二条命令放进 cron 或 Windows 任务计划程序，每天跑一次。脚本要在它所在的目录里运行。

## 第三步：淘宝怎么比

淘宝用第一步的搜索，每天换一个文件名，再比两天的表：

```sh
python3 price_compare.py "罗技M185 无线鼠标" --site taobao --must m185 --out taobao-$(date +%F).csv --yes
```

把下面这段存成 `diff.py`：

```python
import csv, sys

old, new = ({(r["平台"], r["编号"]): r for r in csv.DictReader(open(p, encoding="utf-8-sig")) if r["价格"]} for p in sys.argv[1:3])
both = old.keys() & new.keys()
for k in sorted(both):
    a, b = float(old[k]["价格"]), float(new[k]["价格"])
    if a != b:
        print(f"{k[0]} {a:g} → {b:g}  {new[k]['标题'][:30]}  {new[k]['链接']}")
print(f"两次都有 {len(both)} 件，新出现 {len(new.keys() - old.keys())} 件，不见了 {len(old.keys() - new.keys())} 件")
```

运行时把旧表放前面：`python3 diff.py 旧表.csv 新表.csv`。2026-12-23 隔 8 分钟查了两次，每次 $0.03，结果是：

```text
两次都有 19 件，新出现 0 件，不见了 0 件
```

隔几分钟自然没变化，这只说明同一批商品能对上。隔天搜索排名会动，“不见了”只表示没排进第一页，不等于下架。

## 按你的量算一次总价

| 做什么 | 一天 | 一个月（30 天） |
|---|---:|---:|
| 一个词，四个平台各一页 | $0.072 | $2.16 |
| 十个词，四个平台各一页 | $0.72 | $21.60 |
| 固定 30 件：京东、1688、闲鱼各 10 件 | $0.25 | $7.50 |
| 一个词，只看淘宝 | $0.03 | $0.90 |

用到的接口，单价是 2026-12-23 的：

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`taobao.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/taobao/products/search.md) | 按词搜淘宝商品，一页最多 20 件 | $0.03 |
| [`jd.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/jd/products/search.md) | 按词搜京东商品 | $0.02 |
| [`alibaba_1688.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/alibaba_1688/products/search.md) | 按词搜 1688 货源 | $0.002 |
| [`xianyu.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xianyu/products/search.md) | 按词搜闲鱼商品 | $0.02 |
| [`jd.products.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/jd/products/get.md) | 按编号查一件京东商品 | $0.005 |
| [`alibaba_1688.products.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/alibaba_1688/products/get.md) | 按编号查一件 1688 商品 | $0.005 |
| [`xianyu.products.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xianyu/products/get.md) | 按编号查一件闲鱼商品 | $0.015 |
| [`jd.products.skus.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/jd/products/skus/list.md) | 一件京东商品每个规格的价格和库存（脚本没用到） | $0.025 |

最新价格在[价目表](https://dataxapi.com/prices.json?ref=gh-guide-price-monitoring)。脚本给每次调用都带了限价，涨价了会停下，不会多扣。

## 拿到的是什么价

- **商品现价**。有多个规格时是最低的那一档；每个人的优惠券、会员价和满减不一样，要自己算进去。
- **什么时候查就是什么时候的价**。查一次付一次，一天查 24 次就是 24 倍的钱；多数竞品每天一次就能看出涨跌。
- **任何公开商品都能查**，不限于自己的店。平台给商家的官方接口管的是自己店里的商品和库存；淘宝客的 `taobao.tbk.item.details.upgrade.get` 免费、不需要用户授权，要先申请应用和接口权限，文档写明只覆盖淘宝客商品，字段按权限等级输出（[淘宝开放平台文档](https://open.taobao.com/api.htm?docId=64757&docType=2)，2026-12-23 核对）。

## 常见问题

**能查某件商品每个颜色、每个规格的价格吗？** 京东有[规格接口](https://dataxapi.com/zh/apis/jd/products/skus/list/?ref=gh-guide-price-monitoring)，$0.025 一次；1688 的商品详情加 `view=full` 会带规格价、起订量和库存，还是 $0.005。

**能查以前的历史价吗？** 不能。历史从你第一次跑开始攒。

**一页不够怎么办？** 京东和 1688 能翻页，淘宝和闲鱼一次给一页，最多 20 件。想多要，换几个更具体的词分别搜。

亚马逊、eBay、Temu、Shopee 等也在同一个脚本里，`--site` 换成 `amazon,ebay` 就行。更多平台盯 100 件的月费见[竞品价格监控用什么接口](https://dataxapi.com/zh/answers/competitor-price-monitoring-api/?ref=gh-guide-price-monitoring)。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [淘宝商品搜索](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/taobao/products/search.md) · [京东](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/jd.md)、[1688](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/alibaba_1688.md)、[闲鱼](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xianyu.md)全部接口 · [电商数据脚本仓库](https://github.com/data-x-api/ecommerce-data-api)

DataXAPI 团队
