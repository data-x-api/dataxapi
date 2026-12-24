# 蝉妈妈、千瓜、新榜、飞瓜、灰豚有没有 API？没有的话怎么拿到同类数据

五家里，蝉妈妈的开放平台写着提供 API，要咨询，公开价和开通条件没查到；新榜首页列了“定制 API”；灰豚 2022 年 6 月写的帮助里说“目前不提供任何api接口服务”；千瓜和飞瓜的公开页面上没找到 API 说明。想用程序取抖音、小红书、公众号、快手上公开的商品、内容和达人数据，可以用 DataXAPI 按次付费，搜一页 $0.02 左右。下面的脚本按一个词把抖音商品、抖音视频、小红书笔记、快手视频各取一页存成表，一次 $0.085。

核对日期：2026-12-23，都来自各家自己的页面；没有公开写的就标“没查到”。

## 逐家查到了什么

| 哪家 | 有没有 API | 公开的价格 |
|---|---|---|
| 蝉妈妈 | [开放平台页](https://www.chanmama.com/open-platform/)分开列了“数据定制和 API 服务”和“MCP Skills”，API 要咨询合作。[数据查询 Skill](https://work.chanmama.com/skills) 用 `CMM_API_KEY` 给 AI 助手调用，这一项写明只给企业版及以上会员用 | API 没查到公开价。Skill 按积分扣：基础检索 0 积分，只回编号和名称；达人、商品 1~5 积分一次，直播、短视频 1~10，小店 2~20，品牌 6~30 |
| 新榜 | [首页](https://www.newrank.cn/)的增值服务里列了“定制 API”；`open.newrank.cn` 打开后是企业微信扫码登录，页面标着“内部专属通道”，看不到文档 | 没查到 |
| 千瓜 | 首页和导航里没有 API 入口，有定制报告和商务顾问 | 没查到 |
| 飞瓜 | 抖音版首页和帮助里没看到 API 说明；快手版有“定制化数据服务” | 没查到 |
| 灰豚 | [帮助页](https://huitun.com/help)第 10 问写着“目前不提供任何api接口服务”，这一条的更新时间是 2022-06-13，之后有没有变没查到。同一页写着，右上角有导出按钮的页面能导 Excel | 会员按平台分开买 |

## 它们的数据，换成接口怎么取

这些工具给的东西分两种。**平台上公开的内容和数字**，接口可以直接取，对应关系见下表；**它们自己估算和积累的**，比如销售额估算、逐场直播的走势、几年前的榜单，下面这些接口里没有。

| 你在哪家看什么 | 换成哪个接口 | 一次 |
|---|---|---|
| 蝉妈妈、飞瓜、灰豚：按词找抖音商品，按销量排 | [`douyin.shop.products.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/shop/products/search.md) | $0.025 |
| 蝉妈妈、灰豚：一件商品的价格、已售件数、评价数 | [`douyin.shop.products.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/shop/products/get.md) | $0.025 |
| 蝉妈妈、飞瓜：找抖音达人，看报价 | [`douyin.xingtu.creators.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/xingtu/creators/search.md)，做法见[批量查达人](../guides/creator-rates-xingtu-pgy.md) | $0.004 |
| 千瓜、灰豚：小红书按词找热门笔记 | [`xiaohongshu.notes.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/notes/search.md) | $0.02 |
| 千瓜：小红书关键词近三个月的搜索指数、笔记数 | [`xiaohongshu.pgy.keywords.history`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/pgy/keywords/history.md) | $0.04 |
| 千瓜：蒲公英博主报价和数据 | [`xiaohongshu.pgy.creators.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/pgy/creators/search.md) | $0.04 |
| 新榜：公众号爆文选题 | [`wechat_mp.articles.trending`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp/articles/trending.md) | $0.06 |
| 新榜：盯一批公众号的更新 | [`wechat_mp.accounts.articles.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/wechat_mp/accounts/articles/list.md)，做法见[公众号转 RSS](../guides/wechat-to-rss-and-feishu.md) | $0.02 |
| 飞瓜快手版：按词找快手作品 | [`kuaishou.videos.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/kuaishou/videos/search.md) | $0.02 |
| 飞瓜 B 站版：B 站热门视频 | [`bilibili.videos.trending`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/bilibili/videos/trending.md) | $0.002 |
| 各家：抖音关键词热度趋势 | [`douyin.index.keywords.history`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/index/keywords/history.md) | $0.006 |

## 跑一遍：一个词，四处的商品和内容一张表

装好 Python 3.9 以上，在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-answer-vendor-api)建一把 Key（新账户免费试用最多 333 次、共 $0.10，不用绑卡，够跑一次）。把这段存成 `market.py`：

```python
"""按一个词，把抖音商品、抖音视频、小红书笔记、快手视频各取一页，存成一张表。只用 Python 标准库（3.9 以上）。
  python3 market.py 便携咖啡机"""
import csv, http.client, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request, uuid
from datetime import datetime

word = sys.argv[1]
CALLS = [  # 来源、接口、一次的价格（美元）、参数
    ("抖音商品", "douyin/shop/products/search", 0.025, {"sort": "most_sold"}),
    ("抖音视频", "douyin/videos/search", 0.02, {"sort": "popular", "published_within": "half_year"}),
    ("小红书笔记", "xiaohongshu/notes/search", 0.02, {"sort": "popular", "published_within": "half_year"}),
    ("快手视频", "kuaishou/videos/search", 0.02, {"published_within": "month"}),
]
SOURCE, BUDGET = "gh-answer-vendor-api", sum(call[2] for call in CALLS)

spent, unsure = 0.0, []  # 记进这次预算的钱；没法确认扣没扣的几次各按多少记的

def get(path, price, **params):
    """取一页，返回服务端的回答，code 不是 ok 就是没取到。重试都带同一个幂等键，不会扣第二次；
    先按最高价占住预算，服务端明说扣了多少、没扣，才照实改。"""
    global spent
    if not spent + price <= BUDGET + 1e-9:
        return {"code": "over_budget", "message_zh": f"这次的预算 ${BUDGET:g} 用完了"}
    spent += price
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    ask = urllib.request.Request(f"https://api.dataxapi.com/v1/{path}?{query}", headers={
        "Authorization": "Bearer " + os.environ["DATAXAPI_API_KEY"], "X-Max-Price": str(price),
        "Idempotency-Key": str(uuid.uuid4()), "X-Source": SOURCE})
    left, lost = 2, False  # 还能再试几次；有没有哪次没等到说得清的回答
    while True:
        try:
            try:
                with urllib.request.urlopen(ask, timeout=90) as r:
                    got = json.load(r)
            except urllib.error.HTTPError as e:
                got = json.load(e)
            if got["code"] == "ok":
                if not isinstance(got["data"], dict):
                    raise ValueError
                cost = float(got["meta"]["billing"]["amount"])
                if got["meta"].get("replayed"):  # 头一次其实扣过，只是回答丢了
                    unsure.append(price)
                else:
                    spent += cost - price
                return got
        except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError):
            got = {"code": "no_answer", "message_zh": "没等到完整的回答", "retry": "same_key"}
        clear = got.get("charged") is False or (got.get("charged") is True and got.get("amount") is not None)
        lost, retry, wait = lost or not clear, got.get("retry"), got.get("retry_after_seconds") or 3
        left = min(left, 1) if retry == "once" else left
        if retry not in ("yes", "once", "same_key") or left == 0 or wait > 60:
            break
        left -= 1
        time.sleep(wait)
    if lost:
        unsure.append(price)
    else:
        spent += float(got.get("amount") or 0) - price
    return got

def bill():
    line = f"这次扣费 ${spent - sum(unsure):.4f}"
    if unsure:
        line += f"；另有 {len(unsure)} 次没确认扣没扣，按最高价共 ${sum(unsure):.4f} 记进预算，请在控制台调用记录里核对"
    return line

def cell(value):
    """= + - @ 开头的文字，Excel 会当公式算，前面加个单引号。"""
    return "'" + value if isinstance(value, str) and value.lstrip()[:1] in ("=", "+", "-", "@") else value

rows, missing = [], []
for name, path, price, params in CALLS:
    got = get(path, price, query=word, **params)
    if got["code"] != "ok":
        missing.append(name)
        print(f"{name}：没取到（{got.get('message_zh') or got['code']}）")
        continue
    items = got["data"].get("items") or []
    print(f"{name}：{len(items)} 条")
    for x in items:
        m = x.get("metrics") or {}
        rows.append([name, (x.get("title") or x.get("text") or "")[:60], (x.get("author") or {}).get("name") or (x.get("shop") or {}).get("id"),
                     x.get("price"), m.get("views"), m.get("likes"), x.get("published_at"), x.get("url")])

if rows:  # 文件名带词和时间，不会盖掉上一次的
    out = f"market-{re.sub(r'[^0-9A-Za-z_一-鿿]+', '_', word)}-{datetime.now():%Y%m%d-%H%M%S}.csv"
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["来源", "标题", "作者或店铺编号", "价格(元)", "播放", "点赞", "发布时间", "链接"])
        w.writerows([map(cell, row) for row in rows] + [[name, "这次没取到"] for name in missing])
    print(f"写入 {out} {len(rows)} 行" + (f"，缺 {'、'.join(missing)}" if missing else ""))
print(bill())
sys.exit(1 if missing or not rows else 0)
```

```bash
export DATAXAPI_API_KEY=你的Key
python3 market.py 便携咖啡机
```

2026-12-23 实际运行：

```text
抖音商品：3 条
抖音视频：7 条
小红书笔记：20 条
快手视频：7 条
写入 market-便携咖啡机-20261223-205802.csv 37 行
这次扣费 $0.0850
```

表里的几行（作者名和链接这里省略）：

| 来源 | 标题 | 价格(元) | 播放 | 点赞 | 发布时间 |
|---|---|---:|---:|---:|---|
| 抖音商品 | 小型MINI便携式手摇咖啡机 304不锈钢磨豆机 手动研磨机陶瓷机芯 | 39 |  |  |  |
| 抖音商品 | 便携电动意式咖啡机磨粉机套装 | 269 |  |  |  |
| 抖音视频 | 199元的非增压便携咖啡机 灵兽Model Q无广测评 |  |  | 6880 | 2026-07-01 |
| 抖音视频 | 平价58mm便携咖啡机是什么水准？ |  |  | 2448 | 2026-09-03 |
| 小红书笔记 | 咖啡党现磨方案｜从磨豆到出杯只要 5 分钟 |  |  | 906 | 2026-12-01 |
| 小红书笔记 | 不用称重，随时随地现磨一杯咖啡 |  |  | 360 | 2026-10-18 |
| 快手视频 | 四只猫云南速溶咖啡，特浓拿铁蓝山卡布奇诺都有，提神就靠它了！ |  | 31 | 0 | 2026-11-28 |

- 文件名带词和时间，换个词、过几天再跑，都不会盖掉上一份。
- 哪一处没取到，表末留一行“这次没取到”，最后一行写明缺哪家，命令以状态 1 退出；四处都没取到就不写文件。
- 一页返回几条由平台定，同一天早些时候跑，抖音商品那一页是 10 条。
- 商品价格是搜索卡片上的展示价，会随活动变。快手返回的范围比较宽，按标题再筛一遍。

## 按真实用量算

| 用量 | 算法 | 一个月（30 天） |
|---|---|---:|
| 盯 5 个词，每天取一次上面这四处 | 5 × 30 × $0.085 | $12.75 |
| 盯 5 个词，每周一次 | 5 × 4 × $0.085 | $1.70 |
| 查 200 位星图达人的报价 | 4 × $0.004 | $0.016 |

## DataXAPI 适合谁

- 要把几个平台的公开数据放进自己的表格、数据库或系统：一把 Key，各平台字段的写法一样。
- 只要某几个词、某几个人，或者隔一阵才查一次：按次付费，不用包年。

销售额估算、逐场直播走势和现成的榜单页面，不在这些接口里。

## 常见问题

**能用脚本登录这些工具，把数据抓下来吗？** 先看各家的会员协议。千瓜的协议写明，预估数据“仅供您企业内部用于合理商业目的参考和分析”。

**接口的数和这些工具上的一样吗？** 不一定。接口返回的点赞、评论、粉丝、挂牌价，是取数那一刻平台上的数；这些工具各自什么时候取、怎么处理，我们没有逐项对过。销售额、场观走势是它们自己估算的，接口不提供。

## 出处

2026-12-23 读取：[蝉妈妈开放平台](https://www.chanmama.com/open-platform/)、[蝉妈妈数据查询 Skill](https://work.chanmama.com/skills)、[新榜首页](https://www.newrank.cn/)、[千瓜](https://www.qian-gua.com/)、飞瓜[抖音版](https://dy.feigua.cn/)和[快手版](https://ks.feigua.cn/)、[灰豚帮助](https://huitun.com/help)。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [官方开放平台各能拿到什么](official-open-platforms.md) · [官网上的对照页](https://dataxapi.com/zh/answers/chanmama-qiangua-newrank-api/?ref=gh-answer-vendor-api)

DataXAPI 团队
