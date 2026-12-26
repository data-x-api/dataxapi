# 查抖音商城商品的销量和价格，导出差评

能，不用开抖店。按词搜抖音商城，把搜到的商品按已售件数排好，存成 CSV；再给商品编号，单独导出差评。搜一页 $0.025，每件商品的销量再取一次 $0.025：实测“露营桌”一页 10 件商品花了 $0.275，一件商品的差评一页 $0.025。

核对日期：2026-12-25。选品示例核对于 2026-12-26。

## 准备，只做一次

只用 Python 标准库，3.9 以上。Key 在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-douyin-products)建，新账户免费试用最多 333 次、共 $0.10，不用绑卡。

```bash
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/export.py
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/dataxapi.py
export DATAXAPI_API_KEY=你的Key
```

## 按词看谁卖得多

```bash
python3 export.py products 露营桌 --budget 0.3 --out desk --yes
```

```text
抖音商品搜索 1 次 × $0.025，抖音商品详情 约 10 次 × $0.025
大约 $0.275，最多 $0.525；预算 $0.3，到了就停。实际扣多少，跑完列出来。
露营桌 第 1 页：10 条
desk-搜索.csv：10 条
desk-商品.csv：10 条
这次扣费 $0.275
```

`desk-商品.csv`，按已售排好（部分列）：

| 商品 | 价格（元） | 已售 | 店铺 |
|---|---:|---:|---|
| 探险者户外折叠桌子小茶桌便携露营迷你小圆桌野餐露营轻量化茶桌 | 29.9 | 41000 | 探险者润邦运动户外专卖店 |
| 【75CM加长款】速开户外露营多功能可折叠秒开合加厚碳钢战术桌 | 19.99 | 27549 | HOKU户外装备 |
| 探险者户外折叠桌战术桌液压杆便携式露营桌多功能野餐全套装备 | 94.9 | 24435 | 探险者运动旗舰店 |
| 承重户外折叠桌椅携式地摊露营桌子蛋卷野营轻便野炊钓鱼折叠桌子 | 10.8 | 15996 | 我想静静户外工厂 |

- 不加 `--yes` 只报价，不调用。`--budget 0.5` 把这次封顶在 $0.5，不写就是 $1。
- 中断了或预算用完了，用同一条命令再跑，只取剩下的，取过的页不再付费。翻页位置保留 1 小时，隔久了换一个 `--out` 重取。

## 选品时，哪条视频在带这件猫粮？

用 DataXAPI 搜“猫粮”，先列一页商品卡（$0.025），再把卡上的视频编号去重，最多取前 20 个批量查一次（每条成功返回的不同作品 $0.00115，单次最低 $0.0015，最多 $0.023）。没有编号就跳过。另搜一页抖音视频和一页小红书笔记，各 $0.02。2026-12-26 实测 10 张卡只有 1 张带视频编号，合计 **$0.0665**。照下方代码跑一次，**最多 $0.088**，不需要运行上面的商品详情或评价命令。

| 商品卡（节选） | 卡片价 | 关联视频作者 | 赞 / 评 / 转 / 藏 |
|---|---:|---|---|
| 佰萃金标猫粮 | ¥29 | | |
| 蓝氏鲜焙生骨肉猫粮 50g × 4 | ¥9.90 | 作者 A（已隐去昵称） | 112 / 4 / 44 / 48 |

**内容参考，不等于这件商品的带货视频**。同词搜到 7 条抖音视频、16 篇小红书笔记，单独列在商品表之后。即使标题相似、点赞更多，也不往商品行里填。

把下面代码存成 `pick.py`，与准备步骤下载的 `dataxapi.py` 放在一起，运行 `python3 pick.py`。换词只改 `query`。

```python
from dataxapi import Api

api = Api("guide-douyin-pick")
query = "猫粮"

def items(endpoint, cap, **params):
    return api.call(endpoint, max_price=cap, **params)["data"]["items"]

cards = items("douyin.shop.products.search", "0.025", query=query, view="full")
video_ids = [(card.get("ext") or {}).get("video_id") for card in cards]
ids = list(dict.fromkeys(i for i in video_ids if i))[:20]
posts = items("douyin.videos.batch.get", "0.023", ids=ids) if ids else []
videos = {p["id"]: p for p in posts if p.get("type") == "video"}

print("商品编号", "商品", "卡片价", "视频编号", "作者", "赞", "评", "转", "藏", sep="\t")
for card, vid in zip(cards, video_ids):
    post = videos.get(vid, {})
    author, stats = post.get("author") or {}, post.get("metrics") or {}
    print(card["id"], card["title"], card.get("price") or "", vid or "",
          author.get("name") or "", *(stats.get(k, "") for k in
          ("likes", "comments", "shares", "favorites")), sep="\t")

print("内容参考，不等于这件商品的带货视频", "作品编号", "摘要", sep="\t")
for platform, endpoint in [("抖音", "douyin.videos.search"), ("小红书", "xiaohongshu.notes.search")]:
    for post in items(endpoint, "0.02", query=query):
        text = post.get("title") or post.get("text") or ""
        print(platform, post["id"], " ".join(text.split())[:60], sep="\t")
print("本次扣费 $", api.charged, sep="")
```

[商品搜索参数与选品示例（中文）](https://dataxapi.com/zh/apis/douyin/shop/products/search/#run) · [Product selection example in English](https://dataxapi.com/apis/douyin/shop/products/search/#run)

## 只看差评

```bash
python3 export.py reviews douyin 3831536334971994485 --filter negative --out bad --yes
```

| 评价 | 时间 | 买的款式 |
|---|---|---|
| 不值得入手，东西放上面一点也不安全，中间没有固定性能，轻轻碰到边上中间就会翘起来…… | 2026-11-14 | 升级款【稳固承重-耐用材质】 |
| 东西少一件，反正商家和快递相互推诿，受害的还是我们买家…… | 2026-10-27 | 普通款 |
| 太小，又低， | 2026-12-18 | 普通款 |

`--filter` 还能写 `positive`、`neutral`、`with_media`（带图或视频）、`with_followups`（有追评）。不写就是全部。一页最多 20 条，`--pages` 往后翻。

## 盯竞品销量

已售是商品页显示的累计件数。每天取一次，两天相减就是一天卖了多少；显示成“1.2万”的是约数，差几百件看不出来。20 件商品每天查一次，一个月 $15：

```bash
npx dataxapi call douyin.shop.products.get id=3831536334971994485
```

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`douyin.shop.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/shop/products/search.md) | 按词搜抖音商城，一页约 10 件 | $0.025 |
| [`douyin.shop.products.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/shop/products/get.md) | 一件商品的价格、已售、评价数和店铺 | $0.025 |
| [`douyin.shop.products.reviews.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/shop/products/reviews/list.md) | 一件商品的评价，可只要差评，一页最多 20 条 | $0.025 |

## 要知道的

- 不同店可能上架同一件货，图片和标题几乎一样，编号不同，要分开看。
- 价格是商品页最便宜那个款式的标价，领券后的价取不到；有的商品页不给价格，脚本用搜索结果里的标价补上。
- 接口给的是累计已售，没有销售额。按价格乘件数估的话，只能当个大概。
- 淘宝、京东、1688、闲鱼的价格，用[一个词查四个平台](price-monitoring-taobao-jd-1688-xianyu.md)。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [脚本 export.py](https://github.com/data-x-api/dataxapi/blob/main/examples/export/export.py) · [抖音账号橱窗和直播带货](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/douyin-account-showcase-live-selling.md) · [抖音全部接口](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin.md)

DataXAPI 团队
