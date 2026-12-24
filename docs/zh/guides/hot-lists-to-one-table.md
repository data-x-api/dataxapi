# 一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表

能，一个脚本一次取 6 张榜，存成一张 CSV。每跑一次 $0.03：抖音、微博、知乎、B 站、快手各 $0.002，小红书 $0.02。每天跑 3 次，一个月 $2.70。只想看一眼，打开[免费热榜页](https://dataxapi.com/zh/tools/hot-search/?ref=gh-guide-hot-lists)就行，不用登录。开源的 DailyHotApi 软件免费，要自己部署，README 的列表里没有小红书。

核对日期：2026-12-24。

## 三步跑起来

1. 装好 Python 3.9 以上；在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-hot-lists)建一把 Key。新账户免费试用最多 333 次、共 $0.10，不用绑卡，够跑 3 次。
2. 把下面这段存成 `hot.py`：

```python
"""把各平台热榜存成一张表：hot.csv，每跑一次往后追加一批。只用 Python 标准库（3.9 以上）。"""
import csv, http.client, json, os, sys, time, urllib.error, urllib.parse, urllib.request, uuid
from datetime import datetime
from pathlib import Path

BOARDS = [  # 平台、接口、一次的价格（美元）、参数
    ("抖音热搜", "douyin/trends/list", 0.002, {"board": "hot_search"}),
    ("微博热搜", "weibo/trends/list", 0.002, {}),
    ("知乎热榜", "zhihu/trends/list", 0.002, {}),
    ("B站热搜", "bilibili/trends/list", 0.002, {}),
    ("快手热榜", "kuaishou/trends/list", 0.002, {}),
    ("小红书热搜", "xiaohongshu/trends/list", 0.02, {"board": "hot_search"}),
]
SOURCE, BUDGET = "gh-guide-hot-lists", sum(board[2] for board in BOARDS)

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

now, rows, missing = datetime.now().strftime("%Y-%m-%d %H:%M"), [], []
for name, path, price, params in BOARDS:
    got = get(path, price, **params)
    items = got["data"].get("items") if got["code"] == "ok" else None
    if not items:
        missing.append(name)
        print(f"{name}：没取到（{got.get('message_zh') or '返回是空的'}）")
        continue
    rows += [[now, name, i, x.get("rank"), x.get("name"), x.get("heat")] for i, x in enumerate(items, 1)]
    print(f"{name}：{len(items)} 条")

if rows:
    out = Path("hot.csv")
    new = not out.exists()
    with out.open("a", newline="", encoding="utf-8-sig" if new else "utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["取数时间", "平台", "返回顺序", "平台标的名次", "标题", "热度"])
        w.writerows(map(cell, row) for row in rows)
    print(f"写入 {out} {len(rows)} 行" + (f"，缺 {'、'.join(missing)}" if missing else ""))
print(bill())
sys.exit(1 if missing else 0)
```

3. 运行：

```bash
export DATAXAPI_API_KEY=你的Key
python3 hot.py
```

2026-12-24 08:09 实际运行，六张都取到：抖音 51 条、微博 50 条、知乎 30 条、B 站 50 条、快手 51 条、小红书 20 条，一共 252 行，扣费 $0.0300。屏幕上会逐张打印取到多少条，最后一行是这次扣费。

`hot.csv` 用 Excel、WPS、飞书表格都能直接打开，里面是这样（这一批里挑的几行）：

| 取数时间 | 平台 | 返回顺序 | 平台标的名次 | 标题 | 热度 |
|---|---|---:|---:|---|---:|
| 2026-12-24 08:09 | 抖音热搜 | 7 | 6 | 冬天的牛羊肉火锅馋很久了 | 10243373 |
| 2026-12-24 08:09 | 抖音热搜 | 12 | 11 | 2026最会用AI的普通人出现了 | 7828675 |
| 2026-12-24 08:09 | 微博热搜 | 6 | 6 | C罗夺得沙特超级杯冠军 | 260498 |
| 2026-12-24 08:09 | 微博热搜 | 14 | 14 | 沈阳保洁大叔广告接到手软 | 172848 |
| 2026-12-24 08:09 | 知乎热榜 | 3 | 3 | 为什么古人名字可以叫夫差、勾践、庆忌、要离，和现在名字完全不一样？ | 3240000 |
| 2026-12-24 08:09 | B站热搜 | 1 | 1 | 寒潮又来了 | 238397 |
| 2026-12-24 08:09 | B站热搜 | 4 | 4 | DDR5现货价格持续下跌 | 229942 |
| 2026-12-24 08:09 | 快手热榜 | 5 | 4 | 41岁C罗首夺沙超杯冠军 | 13210415 |
| 2026-12-24 08:09 | 快手热榜 | 8 | 7 | 回望2026年100个经典瞬间 | 12994595 |
| 2026-12-24 08:09 | 小红书热搜 | 1 | | 用万能旅行拍照姿势美美出片 | 9475000 |
| 2026-12-24 08:09 | 小红书热搜 | 4 | | 超日常美食教程速来get | 8860000 |

再跑一次就往后追加一批，靠第一列的取数时间区分。几处要知道的：

- **返回顺序**是接口给的先后，**平台标的名次**是平台自己写的。抖音、快手置顶的那条没有名次，小红书不标名次，那一格就空着。
- 某个平台临时没取到，别的照常写进去，最后一行写明“缺 某某榜”，命令以状态 1 退出，定时任务能据此提醒你。六张都没取到就不写文件。
- 回答在半路丢了，脚本带同一个幂等键再问一次，不会扣第二次。没法确认扣没扣的，会打印“有几次没确认”，去控制台的调用记录里核对。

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

推到飞书群的写法，见[公众号那篇脚本](wechat-to-rss-and-feishu.md#完整脚本)的最后一段。想在看板里点着做，见[在 n8n 里怎么接](social-data-in-dify-coze-n8n.md)。

## 别的办法

| 办法 | 花费 | 有什么 | 要准备什么 |
|---|---|---|---|
| [免费热榜页](https://dataxapi.com/zh/tools/hot-search/?ref=gh-guide-hot-lists) | 免费 | 打开就能看，每天的榜单都存档；给人看，不进程序 | 不用准备 |
| [DailyHotApi](https://github.com/imsyy/DailyHotApi) | 软件免费 | 微博、知乎、抖音、快手、B 站、头条等；README 的列表里没有小红书 | 自己的服务器，用 Docker 或 Node 部署 |
| [TrendRadar](https://github.com/sansan0/TrendRadar) | 软件免费 | 按关键词筛热点，能推送到飞书等 | 自己部署、配置 |
| 本篇的脚本 | 一次 $0.03 | 6 个平台一张表，同一种格式 | 一把 Key、Python |

DataXAPI 适合要把几个平台的榜单定时存进表格、数据库，或交给 AI 接着处理的人。

## 拿到热榜之后

看某个热点下面大家发了什么，用搜索接口按词再搜：小红书、抖音一页 $0.02，微博、B 站一页 $0.002。知乎热榜每条的 `id` 可以直接传给 `zhihu.questions.answers.list` 取回答。

让 AI 每天看完榜单给你挑选题：[给 AI 助手接数据](data-for-ai-assistants.md)。

## 出处

2026-12-23 读取：[DailyHotApi](https://github.com/imsyy/DailyHotApi) 和 [TrendRadar](https://github.com/sansan0/TrendRadar) 的 README。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [每个榜的接口和返回字段](https://dataxapi.com/zh/answers/china-trending-api/?ref=gh-guide-hot-lists)

DataXAPI 团队
