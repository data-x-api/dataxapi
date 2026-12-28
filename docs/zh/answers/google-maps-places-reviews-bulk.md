# 谷歌地图的商家和评价怎么批量采集：一百家店、每家二十条评价多少钱

分两步：先按关键词和坐标搜出一片区域的店，再拿每家店的地点编号取评价。用 DataXAPI 做，一百家店、每家最新二十条评价约 $0.134，不用谷歌账号，不会写代码可以让 AI 助手直接出表。谷歌官方的 Places API 每家店最多返回五条评价。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词在 Google 地图上搜某个经纬度附近的地点和商家，一页约 20 个，可往后翻：名称、类别、地址、经纬度、电话等 | [`google_maps.places.nearby.search`](../apis/google_maps/places/nearby/search.md) | $0.002 / 次 |
| 按地点编号取 Google 地图上这个地点的 20 条评价，最新的或最相关的在前：星级、正文、时间、点赞数等 | [`google_maps.places.reviews.list`](../apis/google_maps/places/reviews/list.md) | $0.0012 / 次 |
| 按关键词和城市在 Google 地图上搜地点和商家，一次最多 20 个：名称、类别、地址、经纬度、电话、网站、评分等 | [`google_maps.places.search`](../apis/google_maps/places/search.md) | $0.002 / 次 |
| 按名称（最好带上地址或城市）在 Google 地图上找最匹配的一个地点：名称、类别、地址、经纬度、电话、网站、评分等 | [`google_maps.places.get`](../apis/google_maps/places/get.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 不会写代码，怎么拿到表格？

**浏览器插件**按页面采：在谷歌地图打开一家店的评论，插件自动往下滚，把看得见的评论存成表格。DataLens 是这一类，免费安装，登录送 500 积分，采一行扣一积分，多家店要一家一家打开。

**AI 助手**按一批店取。给 WorkBuddy、豆包、Claude 这类助手[接上 DataXAPI](https://dataxapi.com/zh/mcp/?ref=gh-answers)，然后说：“在谷歌地图上搜奥斯汀市中心（30.2672,-97.7431）附近的 coffee shop，要 100 家，每家取最新 20 条评价。出两张表：店铺表要地点编号、店名、地址、电话、评分；评价表要地点编号、星级、时间、正文。最多花 $0.2。”坐标在谷歌地图上右键点一下地图就能复制。

接下来的分析也可以在同一段对话里做完，比如“把两星以下的评价按原因归类，每类给三句原话”。

## 一百家店的真实结果

2026 年 12 月 23 日，以奥斯汀市中心为圆心搜 `coffee shop`，取前 100 家，每家取最新 20 条评价：

四家星巴克的地图名字一模一样，都叫 Starbucks Coffee Company。各自最新 20 条评价的平均分却差得很远：西 15 街那家 4.15，西 3 街 3.80，东 2 街 2.95，东 4 街 2.85。按店名合并，这个差别就看不见了。

| 步骤 | 接口 | 调用 | 拿到什么 | 扣费 |
| --- | --- | --- | --- | --- |
| 搜店 | [`google_maps.places.nearby.search`](../apis/google_maps/places/nearby/search.md) | 7 次 | 140 行，去重后 117 家，取前 100 家 | $0.014 |
| 取评价 | [`google_maps.places.reviews.list`](../apis/google_maps/places/reviews/list.md) | 100 次 | 1,920 条，编号没有重复 | $0.12 |
| 合计 |  | 107 次 | 100 家店里 78 家有电话，93 家有网站 | $0.134 |

## 能直接跑的脚本

改 `WHAT, AROUND, SHOPS` 那一行的关键词、坐标和店数，就能换城市、换行业。会写出 `shops.csv` 和 `reviews.csv`，两张表用地点编号对上，Excel 和 WPS 都能打开，等跑完再开。取到一家写一家，中途断了，已经取到的都在表里。

**每跑一次都会重新取、重新扣费。** 每次运行新建一个目录（例如 `maps-1223-213005`），两批数据不会混。只想补缺的几家，把脚本最后列出的地点编号放在命令后面跑，只取这几家的评价。没找够你要的家数，脚本会写明找到几家、为什么停。100 家要跑四五分钟，交给 AI 助手运行的，让它在后台跑；中途被掐断，用上面的办法只补缺的。

maps_reviews.py：

```python
# 存成 maps_reviews.py
# 安装：pip install requests
# 设 Key：export DATAXAPI_API_KEY=dx_...（Windows PowerShell 用 $env:DATAXAPI_API_KEY="dx_..."）
# 运行：python3 maps_reviews.py；只补几家的评价：python3 maps_reviews.py 地点编号 地点编号
import csv, os, sys, threading, time, uuid
from concurrent.futures import ThreadPoolExecutor
import requests

WHAT, AROUND, SHOPS = "coffee shop", "30.2672,-97.7431", 100   # 搜什么、中心点的纬度和经度、要多少家
API, KEY = "https://api.dataxapi.com/v1/google_maps/places/", os.environ["DATAXAPI_API_KEY"]
FOLDER = time.strftime("maps-%m%d-%H%M%S")   # 每次运行一个新目录
os.makedirs(FOLDER)
costs, unsure, stop, lock = [], [], [], threading.Lock()

def call(path, price, **params):
    """取一页，返回（条目，下一页的游标）；没取到返回 None。重试带同一个幂等键，不会扣第二次。"""
    head = {"Authorization": f"Bearer {KEY}", "X-Max-Price": price, "Idempotency-Key": str(uuid.uuid4())}
    left, lost = 2, False
    while not stop:
        try:
            body = requests.get(API + path, headers=head, params=params, timeout=90).json()
            if body["code"] == "ok":
                page = list(body["data"]["items"]), (body.get("page") or {}).get("next_cursor")
                costs.append(float(body["meta"]["billing"]["amount"]))
                if body["meta"].get("replayed"):   # 头一次扣过，只是回答丢了
                    unsure.append(path)
                return page
        except (requests.RequestException, ValueError, KeyError, TypeError):   # 断线、超时、回答不完整
            body = {"message_zh": "没等到完整的回答", "retry": "same_key"}
        lost = lost or body.get("charged") is None
        retry, wait = body.get("retry"), body.get("retry_after_seconds") or 3
        left = min(left, 1) if retry == "once" else left
        if retry not in ("yes", "once", "same_key") or not left or wait > 60:
            unsure.append(path) if lost else costs.append(float(body.get("amount") or 0))
            print("没取到：", params.get("query") or params["id"], body.get("message_zh"))
            if body.get("code") in ("unauthorized", "insufficient_balance", "key_budget_exceeded"):
                stop.append(body["code"])   # 再取也是一样，不往下跑
            break
        left -= 1
        time.sleep(wait)

def save(name, head, rows):
    """取到就写进这次的目录。"""
    path = os.path.join(FOLDER, name)
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8-sig" if new else "utf-8") as file:
        # = + - @ 开头的文字，Excel 会当公式算，前面加个单引号；数字和电话照旧
        rows = [["'" + v if isinstance(v, str) and v.lstrip()[:1] in ("=", "+", "-", "@") and v.strip("+-.() 0123456789") else v for v in row] for row in rows]
        csv.writer(file).writerows([head, *rows] if new else rows)

# 第一步：搜店，搜到一页写一页，按地点编号去重。命令后面给了编号的，跳过这一步。
shops, cursor, used, why = {i: {"id": i} for i in sys.argv[1:]}, None, set(), ""
while not sys.argv[1:] and len(shops) < SHOPS and not why:
    found, cursor = call("nearby/search", "0.002", query=WHAT, coordinates=AROUND, cursor=cursor) or (None, None)
    new = list({s["id"]: s for s in found or [] if s["id"] not in shops}.values())[:SHOPS - len(shops)]
    if new:
        shops.update({s["id"]: s for s in new})
        save("shops.csv", ["地点编号", "店名", "地址", "电话", "网站", "评分", "评价总数", "地图链接"],
             [[s["id"], s.get("name"), s.get("address"), s.get("phone"), s.get("website"), s.get("rating"), (s.get("metrics") or {}).get("reviews"), s.get("url")] for s in new])
    why = ("有一页没取到" if found is None else "翻到的一页没有新店" if not new else
           "没有下一页了" if not cursor else "下一页的游标重复了" if cursor in used else "")
    used.add(cursor)
short = not sys.argv[1:] and len(shops) < SHOPS

# 第二步：每家取最新的 20 条评价，取到一家写一家。
done = {}
def reviews(shop):
    got = call("reviews/list", "0.0012", id=shop["id"], sort="latest")
    if got:
        with lock:
            save("reviews.csv", ["地点编号", "店名", "地址", "评价编号", "星级", "发布时间", "正文"],
                 [[shop["id"], shop.get("name"), shop.get("address"), r["id"], r.get("rating"), r.get("published_at"), r.get("text")] for r in got[0]])
            done[shop["id"]] = len(got[0])

with ThreadPoolExecutor(5) as pool:
    try:
        list(pool.map(reviews, shops.values()))
    except KeyboardInterrupt:   # 按 Ctrl+C：等手上这几家写完就停
        stop.append("手动停止")

missing = [i for i in shops if i not in done]
print(f"{len(shops)} 家店，{sum(done.values())} 条评价，扣费 ${sum(costs):.4f}")
if short:
    print(f"要 {SHOPS} 家，找到 {len(shops)} 家，因为{why}")
if unsure:
    print(f"另有 {len(unsure)} 次断过线，扣没扣以控制台的调用记录为准")
if missing:
    print(f"缺 {len(missing)} 家的评价，只补这几家：python3 maps_reviews.py", *missing)
if os.listdir(FOLDER):
    print("表在", FOLDER)
else:
    os.rmdir(FOLDER)   # 一条都没取到，不留空目录
sys.exit(1 if missing or short else 0)
```

Key 在控制台创建。先把 100 改成 5 试一遍，约 $0.008，注册送的 $0.1 试用够用；上面 100 家的完整示例要 $0.134，需要先充值。

## 同名分店怎么不串？

**全程用地点编号，别用店名。** 搜店时把返回的地点编号原样存下来，不要按开头几个字母截取或校验。取评价、去重都认它。谷歌的编号隔久了可能会变，长期跟踪的店，过一段时间重新搜一次核对。上面 100 家里有 12 家和别的店重名：星巴克 4 家，Idlewild Coffee 和 Fleet Coffee 各 3 家，Merit Coffee 2 家。

**不要拿“店名加城市”去查单店。** 我们用 `Starbucks Austin` 查过一次店铺详情，只回来最匹配的一家，另外几家不会提示。要查全部分店，用搜索把同名店都列出来，再按地址挑。

**给人看的表里，店名后面写上街道。** 地点编号留在最后一列。同事按店名筛选时，看得出这是哪一家。

## 我们踩到的坑

**附近搜索的页与页之间会重复。** 7 页共 140 行，去重后是 117 家。照“100 家除以 20 等于 5 页”去算，5 页只有 77 家。脚本按去重后的数量决定要不要继续翻。

**关键词搜索和附近搜索不是一回事。** [`google_maps.places.search`](../apis/google_maps/places/search.md) 按“关键词加地名”搜，一次 20 家，没有下一页；[`google_maps.places.nearby.search`](../apis/google_maps/places/nearby/search.md) 给坐标，有下一页时继续翻。要覆盖一整座城，就换几个坐标各搜一遍，再按编号去重。

**有的评价只有星级。** 1,920 条里有 447 条没写正文。做词频或让 AI 归类前先去掉这些，但算平均分要留着。

**店里评价少，就有几条给几条。** 6 家店不到 20 条，最少的一家只有 1 条，和地图上的总数对得上，不用重跑。

**“最新 20 条”跨的时间不一样长。** 热门的店可能是最近一个月，冷门的店能翻到几年前，这批里最早的一条是 2017 年。比较两家店时，先看发布时间是不是同一段。

## 官方接口、采集平台和 DataXAPI 怎么比？

都按“100 家店、每家 20 条评价”来看，2026 年 12 月 23 日读取各家页面。别家的总价按页头标的单价折算，不含启动费和可选附加项，不同套餐的单价不一样。

| 方式 | 每家店能拿几条评价 | 这件事大约多少钱 | 要准备什么 |
| --- | --- | --- | --- |
| **DataXAPI** | 最新 20 条，另可取最相关 20 条 | $0.134 | 一把 Key，或接好的 AI 助手；$10 起充，余额不过期 |
| 谷歌 Places API | 最多 5 条，按相关度 | 一家最多 5 条，100 家最多 500 条；带评价的详情每千次 $25，每月前 1,000 次免费 | 谷歌云项目、API Key，自己写代码 |
| Apify | 可设数量 | 搜店和评价两款程序按页头价分别跑，结果费约 $0.75 | Apify 账号，在网页里配置任务 |
| CoreClaw | 可设，评价随地点一起返回 | 一千个地点 $1.2 起，100 家只按结果单价折算约 $0.12 | CoreClaw 账号，在网页里配置任务 |
| DataLens 插件 | 页面能滚出来的 | 一积分一行，2,000 行要 2,000 积分，登录送 500 | Chrome，一家一家打开 |

## DataXAPI 适合哪些活？

**适合：** 给一片区域的门店建表、每周盯自己和同行的新评价、把差评交给 AI 归类、给选址和外拓准备名单。每周对同样 100 家店再取一遍最新评价，一个月约 $0.48，用评价编号去重，就能找出这次新出现的评价。一次给最新 20 条，评价涨得快的店，取得勤一些。

**每家店要更多：** 把 `sort` 分别设成 `latest` 和 `relevance` 各取一次。我们拿一家店试，两次各 20 条，没有一条重复，也就是 40 条，多花一次调用的钱。

**联系店家之前：** 电话和网站是店家公开在地图上的，拿去联系人，先看当地对商业联系的规定。

还要一起看 TikTok、Instagram 和 Reddit 上的讨论，看[海外社媒数据接口怎么选](overseas-social-media-data-api-how-to-choose.md)；想看顾客在论坛里怎么说，看 [Reddit 帖子和评论怎么批量抓取](reddit-posts-comments-bulk.md)。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Google 地图周边搜索，$0.002 / 次
npx dataxapi call google_maps.places.nearby.search 'query=pizza' 'coordinates=37.7749,-122.4194'

# Google 地图地点评价，$0.0012 / 次
npx dataxapi call google_maps.places.reviews.list 'id=ChIJLU7jZClu5kcR4PcOOO6p3I0'

# Google 地图地点搜索，$0.002 / 次
npx dataxapi call google_maps.places.search 'query=bakery' 'location=Seattle, WA'

# Google 地图周边搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call google_maps.places.nearby.search 'query=pizza' 'coordinates=37.7749,-122.4194' --pages 5 --max-spend 0.01 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-23。

- [谷歌 Places API：地点详情里评价的说明和上限](https://developers.google.com/maps/documentation/places/web-service/reference/rest/v1/places)
- [谷歌 Places API：文本搜索的结果上限](https://developers.google.com/maps/documentation/places/web-service/text-search)
- [谷歌地图平台价格表](https://developers.google.com/maps/billing-and-pricing/pricing)
- Apify：Google Maps Scraper
- Apify：Google Maps Reviews Scraper
- CoreClaw：Google 地图抓取工具
- DataLens：谷歌地图评论采集

---

目录修订号 1de0c4eb5998179e。 [网页版](https://dataxapi.com/zh/answers/google-maps-places-reviews-bulk/?ref=gh-answers)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/google-maps-places-reviews-bulk/
