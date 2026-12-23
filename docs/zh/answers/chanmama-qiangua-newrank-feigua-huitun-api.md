# 蝉妈妈、千瓜、新榜、飞瓜、灰豚有没有 API？没有的话怎么拿到同类数据

五家里，蝉妈妈有，要企业版及以上会员；新榜写着可以做“定制 API”，要找商务谈；灰豚在帮助里写明“目前不提供任何 api 接口服务”；千瓜和飞瓜的公开页面上没找到 API 说明。想用程序取抖音、小红书、公众号、快手上公开的商品、内容和达人数据，不买会员也行：用 DataXAPI 按次付费，搜一页 $0.02 左右。下面的脚本按一个词把抖音商品、抖音视频、小红书笔记、快手视频各取一页存成表，一次 $0.085。

核对日期：2026-12-23，都来自各家自己的页面；没有公开写的就标“没查到”。

## 逐家查到了什么

| 哪家 | 有没有 API | 公开的价格 |
|---|---|---|
| 蝉妈妈 | 有。[开放平台页](https://www.chanmama.com/open-platform/)写着抖音电商数据 API、Agent Skills 和企业方案，要咨询；[数据查询 Skill](https://work.chanmama.com/skills) 用 `CMM_API_KEY` 给 AI 助手调用，仅限企业版及以上会员 | API 没公开价。Skill 按积分扣：达人、商品 1~5 积分一次，直播、短视频 1~10，小店 2~20，品牌 6~30 |
| 新榜 | [首页](https://www.newrank.cn/)的增值服务里列了“定制 API”；`open.newrank.cn` 打开后是企业微信扫码登录，看不到文档 | 没查到 |
| 千瓜 | 首页和导航里没有 API 入口，有定制报告和商务顾问 | 没查到 |
| 飞瓜 | 抖音版首页和帮助里没看到 API 说明；快手版有“定制化数据服务” | 没查到 |
| 灰豚 | 没有。[帮助页](https://huitun.com/help)第 10 问：“目前不提供任何 api 接口服务，如需使用数据请直接开通会员”。同一页写着，右上角有导出按钮的页面能导 Excel | 会员按平台分开买 |

## 它们的数据，换成接口怎么取

这些工具给的东西分两种。**平台上公开的内容和数字**，接口可以直接取；**它们自己估算和积累的**，比如销售额估算、逐场直播的走势、几年前的榜单，要买它们的会员。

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
"""按一个词，把抖音商品、抖音视频、小红书笔记、快手视频各取一页，存成 market.csv。只用 Python 标准库。
  python3 market.py 便携咖啡机"""
import csv, json, os, sys, time, urllib.error, urllib.parse, urllib.request, uuid
from concurrent.futures import ThreadPoolExecutor

word = sys.argv[1]
CALLS = [  # 名字、接口、参数、一次最多花多少（美元）
    ("抖音商品", "douyin/shop/products/search", {"sort": "most_sold"}, "0.025"),
    ("抖音视频", "douyin/videos/search", {"sort": "popular", "published_within": "half_year"}, "0.02"),
    ("小红书笔记", "xiaohongshu/notes/search", {"sort": "popular", "published_within": "half_year"}, "0.02"),
    ("快手视频", "kuaishou/videos/search", {"published_within": "month"}, "0.02"),
]

def fetch(one):
    name, path, more, cap = one
    url = f"https://api.dataxapi.com/v1/{path}?" + urllib.parse.urlencode({"query": word, **more})
    head = {"Authorization": "Bearer " + os.environ["DATAXAPI_API_KEY"], "X-Max-Price": cap,
            "Idempotency-Key": str(uuid.uuid4()), "X-Source": "gh-answer-vendor-api"}  # 重发不会重复扣费
    for wait in (3, 8, 0):  # 临时出错再试两次
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=90) as r:
                got = json.load(r)
            return name, got["data"]["items"], float(got["meta"]["billing"]["amount"]), None
        except urllib.error.HTTPError as e:
            error = json.loads(e.read() or b"{}")
            if error.get("retry") in ("no", "after_fix"):
                break
        except OSError as e:
            error = {"message_zh": str(e)}
        time.sleep(wait)
    return name, [], float(error.get("amount") or 0), error.get("message_zh")

spent, rows = 0.0, []
with ThreadPoolExecutor(4) as pool:
    for name, items, cost, error in pool.map(fetch, CALLS):
        spent += cost
        print(f"{name}：这次没取到（{error}）" if error else f"{name}：{len(items)} 条，${cost}")
        for x in items:
            m = x.get("metrics") or {}
            rows.append([name, (x.get("title") or x.get("text") or "")[:60], (x.get("author") or {}).get("name") or (x.get("shop") or {}).get("id"),
                         x.get("price"), m.get("views"), m.get("likes"), x.get("published_at"), x.get("url")])
with open("market.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["来源", "标题", "作者或店铺编号", "价格(元)", "播放", "点赞", "发布时间", "链接"])
    w.writerows(rows)
print(f"写入 market.csv {len(rows)} 行，扣费 ${spent:.3f}")
```

```bash
export DATAXAPI_API_KEY=你的Key
python3 market.py 便携咖啡机
```

2026-12-23 实际运行：

```text
抖音商品：10 条，$0.025
抖音视频：7 条，$0.02
小红书笔记：20 条，$0.02
快手视频：8 条，$0.02
写入 market.csv 45 行，扣费 $0.085
```

`market.csv` 里的几行（作者名和链接这里省略）：

| 来源 | 标题 | 价格(元) | 播放 | 点赞 | 发布时间 |
|---|---|---:|---:|---:|---|
| 抖音商品 | 【奇趣咖啡】Cliton便携式咖啡机旅行小型家用户外露营意式s2便携咖啡机 | 219 |  |  |  |
| 抖音商品 | 小型MINI便携式手摇咖啡机 304不锈钢磨豆机 手动研磨机陶瓷机芯 | 39 |  |  |  |
| 抖音视频 | 199元的非增压便携咖啡机 灵兽Model Q无广测评 |  |  | 6877 | 2026-07-01 |
| 抖音视频 | 平价58mm便携咖啡机是什么水准？ |  |  | 2448 | 2026-09-03 |
| 小红书笔记 | 咖啡党现磨方案｜从磨豆到出杯只要 5 分钟 |  |  | 906 | 2026-12-01 |
| 小红书笔记 | 不用称重，随时随地现磨一杯咖啡 |  |  | 360 | 2026-10-18 |
| 快手视频 | 四只猫云南速溶咖啡，特浓拿铁蓝山卡布奇诺都有，提神就靠它了！ |  | 31 | 0 | 2026-11-28 |

商品价格是搜索卡片上的展示价，会随活动变。快手返回的范围比较宽，按标题再筛一遍。

## 按真实用量算

| 用量 | 算法 | 一个月（30 天） |
|---|---|---:|
| 盯 5 个词，每天取一次上面这四处 | 5 × 30 × $0.085 | $12.75 |
| 盯 5 个词，每周一次 | 5 × 4 × $0.085 | $1.70 |
| 查 200 位星图达人的报价 | 4 × $0.004 | $0.016 |

## 怎么选

- **天天打开网页选品、选人，要看销售额估算和现成榜单**：买会员。蝉妈妈、飞瓜、灰豚偏抖音和直播电商，千瓜偏小红书，新榜偏公众号和多平台榜单。
- **已经是蝉妈妈企业版会员，想让 AI 直接查**：用它自己的 Skill，数据范围和你的会员一致。
- **一年只查几次，或只要某几个词、某几个人**：按次付费，不用包年。
- **要进自己的表格、数据库、系统，或一次看几个平台**：用接口。一把 Key，各平台字段的写法一样。

## 常见问题

**能用脚本登录这些工具，把数据抓下来吗？** 不建议。千瓜的保密协议写明，预估数据只供企业内部参考分析，不得用于其他目的；各家的会员协议也要先看清；账号被封，会员费就白花了。

**接口的数和这些工具上的一样吗？** 点赞、评论、粉丝、挂牌价这类平台页面上有的数，来源都是平台，差别只在取数时间。销售额、场观走势这类估算值，各家算法不同，彼此之间也不一样。

## 出处

2026-12-23 读取：[蝉妈妈开放平台](https://www.chanmama.com/open-platform/)、[蝉妈妈数据查询 Skill](https://work.chanmama.com/skills)、[新榜首页](https://www.newrank.cn/)、[千瓜](https://www.qian-gua.com/)、飞瓜[抖音版](https://dy.feigua.cn/)和[快手版](https://ks.feigua.cn/)、[灰豚帮助](https://huitun.com/help)。

更多：[按任务找教程](../guides/README.md) · [官方开放平台各能拿到什么](official-open-platforms.md) · [官网上的对照页](https://dataxapi.com/zh/answers/chanmama-qiangua-newrank-api/?ref=gh-answer-vendor-api)

DataXAPI 团队
