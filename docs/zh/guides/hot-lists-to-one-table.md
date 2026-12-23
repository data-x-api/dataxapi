# 一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表

能，一个脚本一次取 6 张榜，存成一张 CSV。每跑一次 $0.03：抖音、微博、知乎、B 站、快手各 $0.002，小红书 $0.02。每天跑 3 次，一个月 $2.70。只想看一眼，打开[免费热榜页](https://dataxapi.com/zh/tools/hot-search/?ref=gh-guide-hot-lists)就行，不用登录；愿意自己部署，开源的 DailyHotApi 免费，但它的列表里没有小红书。

核对日期：2026-12-23。

## 三步跑起来

1. 装好 Python 3.9 以上；在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-hot-lists)建一把 Key。新账户免费试用最多 333 次、共 $0.10，不用绑卡，够跑 3 次。
2. 把下面这段存成 `hot.py`：

```python
"""把各平台热榜存成一张表：hot.csv，每跑一次往后追加一批。只用 Python 标准库。"""
import csv, json, os, sys, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

BOARDS = [  # 平台、接口、参数、这一次最多花多少（美元）
    ("抖音热搜", "douyin/trends/list", {"board": "hot_search"}, "0.002"),
    ("微博热搜", "weibo/trends/list", {}, "0.002"),
    ("知乎热榜", "zhihu/trends/list", {}, "0.002"),
    ("B站热搜", "bilibili/trends/list", {}, "0.002"),
    ("快手热榜", "kuaishou/trends/list", {}, "0.002"),
    ("小红书热搜", "xiaohongshu/trends/list", {"board": "hot_search"}, "0.02"),
]
HEAD = {"Authorization": "Bearer " + os.environ["DATAXAPI_API_KEY"], "X-Source": "gh-guide-hot-lists"}

def fetch(board):
    name, path, params, cap = board
    url = f"https://api.dataxapi.com/v1/{path}?{urllib.parse.urlencode(params)}"
    for wait in (3, 8, 0):  # 临时出错再试两次
        try:
            req = urllib.request.Request(url, headers={**HEAD, "X-Max-Price": cap})
            with urllib.request.urlopen(req, timeout=60) as r:
                return name, json.load(r), None
        except urllib.error.HTTPError as e:
            error = json.loads(e.read() or b"{}")
            if error.get("retry") in ("no", "after_fix"):
                break
        except OSError as e:
            error = {"code": str(e)}
        time.sleep(wait)
    return name, None, error.get("code")

now, spent, rows = datetime.now().strftime("%Y-%m-%d %H:%M"), 0.0, []
with ThreadPoolExecutor(6) as pool:
    for name, got, error in pool.map(fetch, BOARDS):
        if error:
            print(f"{name}：这次没取到（{error}），下次再取")
            continue
        items, spent = got["data"]["items"], spent + float(got["meta"]["billing"]["amount"])
        rows += [[now, name, i, x["name"], x.get("heat") or ""] for i, x in enumerate(items, 1)]
        print(f"{name}：{len(items)} 条")

out = Path(sys.argv[1] if len(sys.argv) > 1 else "hot.csv")
new = not out.exists()
with out.open("a", newline="", encoding="utf-8-sig" if new else "utf-8") as f:
    w = csv.writer(f)
    if new:
        w.writerow(["取数时间", "平台", "榜上位置", "标题", "热度"])
    w.writerows(rows)
print(f"写入 {out} {len(rows)} 行，扣费 ${spent:.4f}")
```

3. 运行：

```bash
export DATAXAPI_API_KEY=你的Key
python3 hot.py
```

2026-12-23 20:12 实际运行：

```text
抖音热搜：51 条
微博热搜：50 条
知乎热榜：30 条
B站热搜：50 条
快手热榜：51 条
小红书热搜：20 条
写入 hot.csv 252 行，扣费 $0.0300
```

`hot.csv` 用 Excel、WPS、飞书表格都能直接打开，里面是这样（每个平台挑了两行）：

| 取数时间 | 平台 | 榜上位置 | 标题 | 热度 |
|---|---|---:|---|---:|
| 2026-12-23 20:12 | 抖音热搜 | 3 | LPL联盟之夜 | 11417599 |
| 2026-12-23 20:12 | 抖音热搜 | 10 | 宋瓷那么多为啥哥窑最具神秘感 | 9235329 |
| 2026-12-23 20:12 | 微博热搜 | 16 | 恋与深空三周年 | 311942 |
| 2026-12-23 20:12 | 微博热搜 | 18 | 上海回应近期网约车运营情况 | 283228 |
| 2026-12-23 20:12 | 知乎热榜 | 3 | 英特尔获字节、阿里、腾讯超 200 万颗 AI 芯片采购承诺，能填补英伟达留下的空缺吗？ | 3930000 |
| 2026-12-23 20:12 | 知乎热榜 | 7 | 外国网友送修 96GB 内存电脑，折腾四个月却因内存涨价只能重新配到 32GB，这样的售后合理吗？ | 2600000 |
| 2026-12-23 20:12 | B站热搜 | 4 | BLG联盟之夜荣耀时刻 | 985594 |
| 2026-12-23 20:12 | B站热搜 | 7 | SpaceX星舰首次实现一塔双捕 | 694750 |
| 2026-12-23 20:12 | 快手热榜 | 9 | 就好像你曾在我隔壁的班级翻唱 | 11049135 |
| 2026-12-23 20:12 | 快手热榜 | 19 | 朱一龙成都街拍 | 9759211 |
| 2026-12-23 20:12 | 小红书热搜 | 1 | 用万能旅行拍照姿势美美出片 | 9475000 |
| 2026-12-23 20:12 | 小红书热搜 | 4 | 超日常美食教程速来get | 8860000 |

再跑一次就往后追加一批，靠第一列的取数时间区分。某个平台临时没取到，会单独说一声，别的平台照常写进去。

## 只取一张榜，一条命令

```bash
curl -G "https://api.dataxapi.com/v1/zhihu/trends/list" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "X-Source: gh-guide-hot-lists"
```

返回（截了第 1 条，2026-12-23）：

```json
{
  "code": "ok",
  "data": {
    "items": [
      {
        "id": "2118671348075713768",
        "name": "成都市民捞鱼发现古钱币，官方呼吁捡拾市民主动上交，逾期将依法追究责任，对此，你怎么看？",
        "rank": 1,
        "heat": 7350000
      }
    ]
  },
  "page": { "next_cursor": null, "returned": 30 },
  "meta": { "capability": "zhihu.trends.list", "billing": { "amount": "0.002", "currency": "USD" } }
}
```

## 一个月多少钱

| 频率 | 6 张榜都取 | 不要小红书（5 张） |
|---|---:|---:|
| 每天 1 次 | $0.90 | $0.30 |
| 每天 3 次 | $2.70 | $0.90 |
| 每小时 1 次 | $21.60 | $7.20 |

小红书这一张占了大头，想省钱就让它单独每天取一次。

| 接口 | 榜 | 一次 |
|---|---|---|
| [`douyin.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/trends/list.md) | 抖音热搜；换 `board` 还有上升热点、话题榜、音乐榜 | $0.002 |
| [`weibo.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/weibo/trends/list.md) | 微博热搜 | $0.002 |
| [`zhihu.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/zhihu/trends/list.md) | 知乎热榜 | $0.002 |
| [`bilibili.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/bilibili/trends/list.md) | B 站热搜 | $0.002 |
| [`kuaishou.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/kuaishou/trends/list.md) | 快手热榜 | $0.002 |
| [`xiaohongshu.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/trends/list.md) | 小红书热点 | $0.02 |
| [`toutiao.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/toutiao/trends/list.md) | 今日头条热榜（脚本里没放，要的话在 `BOARDS` 里加一行） | $0.03 |

各平台的热度是自己算的分，只能在同一个平台里比大小，不能拿微博的数和抖音的数比。

## 每天自己跑，推到群里

用 cron 每天 8、12、18 点各跑一次：

```bash
5 8,12,18 * * * cd /你的目录 && DATAXAPI_API_KEY=你的Key python3 hot.py >> hot.log 2>&1
```

推到飞书群，可以直接拿[公众号那篇脚本](wechat-to-rss-and-feishu.md#完整脚本)里的 `push` 函数用。想在看板里点着做，见[在 n8n 里怎么接](social-data-in-dify-coze-n8n.md)。

## 别的办法，分别适合谁

| 办法 | 花费 | 特点 | 适合 |
|---|---|---|---|
| [免费热榜页](https://dataxapi.com/zh/tools/hot-search/?ref=gh-guide-hot-lists) | 免费 | 打开就能看，每天的榜单都存档 | 人看，不进程序 |
| [DailyHotApi](https://github.com/imsyy/DailyHotApi) | 软件免费，要自己的服务器 | Docker 或 Node 部署，有微博、知乎、抖音、快手、B 站、头条等；README 的列表里没有小红书；平台改版后要等作者更新 | 会部署、不要小红书 |
| [TrendRadar](https://github.com/sansan0/TrendRadar) | 软件免费 | 按关键词筛热点，能推送到飞书等 | 只关心某几个词，要推送 |
| 本篇的脚本 | 一次 $0.03 | 6 个平台一张表，同一种格式 | 要进表格、数据库或给 AI 用，不想维护 |

## 拿到热榜之后

看某个热点下面大家发了什么，用搜索接口按词再搜：小红书、抖音一页 $0.02，微博、B 站一页 $0.002。知乎热榜每条的 `id` 可以直接传给 `zhihu.questions.answers.list` 取回答。

让 AI 每天看完榜单给你挑选题：[给 AI 助手接数据](data-for-ai-assistants.md)。

## 出处

2026-12-23 读取：[DailyHotApi](https://github.com/imsyy/DailyHotApi) 和 [TrendRadar](https://github.com/sansan0/TrendRadar) 的 README。

更多：[按任务找教程](README.md) · [每个榜的接口和返回字段](https://dataxapi.com/zh/answers/china-trending-api/?ref=gh-guide-hot-lists)

DataXAPI 团队
