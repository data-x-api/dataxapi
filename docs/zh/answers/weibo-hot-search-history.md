# 怎么查以前某一天的微博热搜？历史榜单免费下载，也能查一个话题哪天上过榜

想查某一天上过微博热搜的话题，可以直接下载 DataXAPI 从 2026 年 10 月 17 日开始整理的公开存档，按月提供 CSV，免费免注册。打开 2026 年 12 月的文件，筛出 12 月 24 日，就有 235 个话题，还能看到每个话题当天的最高名次。同一话题一天上榜多次会合在一行，最高名次和最后一次上榜的名次可能不同。

存档还包括抖音、知乎、B 站和快手。装了 uv 可以直接运行 `uvx hot-search-archive 微博 2026-12-24`。

下面的历史查询核对于 2026-12-25。

## 三种查法

| 想要的 | 怎么做 |
|---|---|
| 某一天的整张榜 | `uvx hot-search-archive 微博 2026-12-24` |
| 一个话题哪几天上过榜、最高第几 | `uvx hot-search-archive 微博 --search 考研`；把“微博”换成“全部”，五个榜一起查 |
| 一段时间存成 CSV 表 | `uvx hot-search-archive 全部 --from 2026-12-18 --csv 一周.csv` |

不想装东西，直接下载一个月的文件：[微博 2026 年 12 月](https://raw.githubusercontent.com/data-x-api/hot-search-archive/main/data/weibo/2026-12.csv)。其他平台把网址里的 `weibo` 换成 `douyin`、`zhihu`、`bilibili`、`kuaishou`，月份换成要的。全部文件在 [hot-search-archive](https://github.com/data-x-api/hot-search-archive)。

`--search 考研` 真跑的结果（节选）：

```text
微博热搜
2026-12-07  最高第  9  年前出考研成绩  热度 454344  15:58
2026-12-12  最高第 35  六级阅读 比考研难  热度 206178  20:00
2026-12-19  最高第  1  考研政治  热度 3176170  11:57–20:00
2026-12-19  最高第  1  考研  热度 1090840  08:05–16:05
```

## 每条记了什么

日期、话题、那天读到的最高名次、最高热度、第一次和最后一次在榜的时间、读到几次。时间都是北京时间。

每 4 小时读一次榜，两次之间上去又下来的可能没记到，真实的最高点也可能更高。2026-12-02 及以前每天只存一张。

## 要更密的记录，自己存

用接口定时取现在的榜，想多密就多密。微博一次一整张约 50 条，$0.002；每小时一次，一个月约 $1.44。

这是定时存榜的 Python 3 示例。把 Key 放进环境变量 `DATAXAPI_API_KEY`，每跑一次保存一张以 UTC 时间命名的 CSV。2027-01-01 实测一次取到 50 条，扣费 $0.002。

```python
import csv, json, os
from urllib.parse import urlencode
from urllib.request import Request, urlopen

def cell(value):
    """= + - @ 开头的文字，Excel 会当公式算，前面加个单引号。"""
    return "'" + value if isinstance(value, str) and value.lstrip()[:1] in ("=", "+", "-", "@") else value

def fetch(path, price, **params):
    url = "https://api.dataxapi.com/v1/" + path
    if params:
        url += "?" + urlencode(params)
    headers = {"Authorization": "Bearer " + os.environ["DATAXAPI_API_KEY"],
               "X-Max-Price": price}
    with urlopen(Request(url, headers=headers), timeout=90) as response:
        return json.load(response)["data"]["items"]

from datetime import datetime, timezone

rows = fetch("weibo/trends/list", "0.002")
stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
with open(f"weibo-{stamp}-UTC.csv", "w", encoding="utf-8-sig", newline="") as f:
    out = csv.writer(f)
    out.writerow(["名次", "话题", "热度"])
    for row in rows:
        out.writerow([cell(row["rank"]), cell(row["name"]), cell(row.get("heat"))])
```

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`weibo.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/weibo/trends/list.md) | 微博热搜榜 | $0.002 |
| [`douyin.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/trends/list.md) | 抖音热榜，另有音乐、热词等榜 | $0.002 |
| [`zhihu.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/zhihu/trends/list.md) | 知乎热榜 | $0.002 |
| [`bilibili.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/bilibili/trends/list.md) | B 站热搜 | $0.002 |
| [`kuaishou.trends.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/kuaishou/trends/list.md) | 快手热榜 | $0.002 |

几个榜合成一张表、每天自动跑的脚本：[热榜存成一张表](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/hot-lists-to-one-table.md)。Key 在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-answer-weibo-history)建，免费试用最多 333 次，出错不收费。

## 常见问题

**2026-10-17 以前的呢？** 这份存档没有。

**能看一个词每天有多热，不只看上没上榜吗？** 那是指数，不是热搜：抖音用[巨量算数关键词指数](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/douyin-keyword-trends.md)，按天给出搜索指数。

**能用在论文和报道里吗？** 能，注明出处、网址和访问日期。

DataXAPI 团队
