# 批量查达人报价和数据：星图、蒲公英一次查一批博主

能一次查一批。手上有星图编号，50 位一次 $0.004，200 位 4 次共 $0.016，带植入和定制视频报价、预估播放；小红书蒲公英要逐位查，一位 $0.04，200 位 $8；手上没有名单、按词搜，搜 10 页最多 200 位，星图 $0.04，蒲公英 $0.40。下面一个脚本两边都查，结果存成同一张表。不用星图、蒲公英的账号。

核对日期：2026-12-23。报价是达人在平台上挂的价，单位是人民币元；调用费单位是美元。

## 三步跑起来

1. 装好 Python 3.9 以上；在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-creator-rates)建一把 Key。新账户免费试用最多 333 次、共 $0.10，不用绑卡。
2. 把[文末的脚本](#完整脚本)存成 `creators.py`。
3. 选一种用法运行：

```bash
export DATAXAPI_API_KEY=你的Key

# 找人：抖音星图，两个词分别按昵称搜再合在一起，10 万到 100 万粉，每个词取 5 页
python3 creators.py xingtu 美食 探店 --pages 5 --min 100000 --max 1000000

# 找人：小红书蒲公英，写过“露营”的博主，1 万到 10 万粉，取 2 页
python3 creators.py pgy 露营 --pages 2 --min 10000 --max 100000

# 手上已有名单，两个平台各一份：星图每行一个编号，小红书每行一个主页链接
python3 creators.py xingtu --ids 星图名单.txt --out 名单报价.csv
python3 creators.py pgy --ids 小红书名单.txt --out 名单报价.csv --budget 8
```

- `--budget` 是这次最多花多少美元，默认 1，到了就停，已经取到的都在表里。没法确认扣没扣的那几次，也按最高价算进去，不会超。
- `--out` 是存到哪个文件，不写就是 `creators.csv`。
- 用名单查，花钱之前先去重，再去掉表里已有的编号：没查完就把同一条命令再跑一次，会接着往下查。平台没有的编号也记进表，“备注”那列写明，不会再查第二次。名单里有认不出的行，会先报出是第几行，这时还没花钱。
- 按词搜索，每次都从第 1 页开始取、重新计费，表里已有的达人不重复写。
- 过一阵要更新报价，换个文件名重新取。
- 免费试用的 $0.10 够跑完第一条命令（$0.04），再取一页蒲公英（$0.04）。

2026-12-23 实际运行：

```text
$ python3 creators.py xingtu 美食 探店 --pages 5 --min 100000 --max 1000000
新增 198 位达人，写进 creators.csv。这次扣费 $0.0400

$ python3 creators.py pgy 露营 --pages 2 --min 10000 --max 100000
新增 40 位达人，写进 creators.csv。这次扣费 $0.0800

$ python3 creators.py xingtu --ids 星图名单.txt --out 名单报价.csv
名单 198 行，去重和去掉已在表里的，还要查 198 位
新增 198 位达人，写进 名单报价.csv。这次扣费 $0.0160

$ python3 creators.py xingtu --ids 星图名单.txt --out 名单报价.csv        # 同一条命令再跑一次
名单 198 行，去重和去掉已在表里的，还要查 0 位
新增 0 位达人，写进 名单报价.csv。这次扣费 $0.0000

$ python3 creators.py pgy --ids 小红书名单.txt --out 名单报价.csv --budget 0.08   # 故意给少一点
名单 40 行，去重和去掉已在表里的，还要查 40 位
第 3 位起的 1 位：没取到（这次的预算 $0.08 用完了）
还有 38 位没查到，同样的命令再跑一次会接着查
新增 2 位达人，写进 名单报价.csv。这次扣费 $0.0800
```

`creators.csv` 里的几行（名字和编号这里遮掉了，你跑出来是完整的；最后还有一列“备注”，正常的都空着）：

| 平台 | 编号 | 名字 | 所在地 | 类目 | 粉丝 | 图文报价(元) | 视频报价(元) | 定制视频报价(元) | 预估播放 | 阅读中位数 | 互动中位数 |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 星图 | 7087… | 美\*\* | 怀化 | 美食 | 756329 | | 7710 | 12000 | 50279 | | |
| 星图 | 6629… | 美\*\* | 安徽省 宿州市 | 美食 | 902903 | | 11800 | 15200 | 20781 | | |
| 星图 | 7349… | 美\*\* | 濮阳 | 生活 | 112432 | | 3600 | 5000 | 2853 | | |
| 蒲公英 | 533b… | 可\*\* | 北京 | 出行旅游/时尚 | 59185 | 7500 | 12000 | | | 7734 | 469 |
| 蒲公英 | 621e… | S\*\* | 广东 广州 番禺区 | 影视综资讯/时尚 | 44459 | 1500 | 1500 | | | 6250 | 324 |

这次 198 位星图达人里，127 位挂了视频报价；40 位蒲公英博主都有图文报价。空着的格子是达人没挂这一项，或平台没给这个数。

**两个平台的搜法不一样。** 星图按昵称里的词找，搜“美食”得到的是名字带“美食”的号；蒲公英按博主写的内容找，搜“露营”得到的是写过露营的博主。所以找星图达人时多换几个词，或者先有名单再批量查。

## 查 200 个达人一共多少钱

| 要什么 | 抖音星图 | 小红书蒲公英 |
|---|---:|---:|
| 按关键词搜，最多 200 位，带报价 | 10 页，$0.04 | 10 页，$0.40 |
| 已有 200 位的名单，查报价 | 4 次，$0.016 | 200 次，$8 |
| 再加每人近 30 天的数据表现 | 200 次，$0.80 | 200 次，$8 |
| 再加每人的粉丝画像 | 200 次，$0.80 | 200 次，$8 |

省钱的做法是先搜 10 页，拿到报价和粉丝数，筛到 20 位左右，再查这 20 位的数据表现和画像。后一步星图加 $0.16、蒲公英加 $1.60，连同前面的搜索，一共 $0.20 和 $2.00。

| 用到的接口 | 做什么 | 一次 |
|---|---|---|
| [`douyin.xingtu.creators.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/xingtu/creators/search.md) | 按昵称找星图达人，一页 20 位，加 `view=full` 带报价 | $0.004 |
| [`douyin.xingtu.creators.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/xingtu/creators/get.md) | 传 `ids`，一次最多 50 位，带报价 | $0.004 |
| [`douyin.xingtu.creators.metrics`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/xingtu/creators/metrics.md) | 一位达人近 30 或 90 天的播放中位数、互动率、完播率 | $0.004 |
| [`douyin.xingtu.creators.audience.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/douyin/xingtu/creators/audience/get.md) | 一位达人的粉丝画像 | $0.004 |
| [`xiaohongshu.pgy.creators.search`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/pgy/creators/search.md) | 按内容找蒲公英博主，一页 20 位，加 `view=full` 带报价 | $0.04 |
| [`xiaohongshu.pgy.creators.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/pgy/creators/get.md) | 一位博主的报价和阅读、互动中位数 | $0.04 |
| [`xiaohongshu.pgy.creators.metrics`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/pgy/creators/metrics.md) | 一位博主近 30 或 90 天的数据表现 | $0.04 |
| [`xiaohongshu.pgy.creators.audience.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/xiaohongshu/pgy/creators/audience/get.md) | 一位博主的粉丝画像 | $0.04 |

## 名单里的编号从哪来

- **小红书**：博主主页链接 `xiaohongshu.com/user/profile/` 后面那段 24 位编号，就是蒲公英的博主编号。整条链接贴进名单就行，脚本会自己取。
- **抖音**：星图编号和抖音号不是一回事，是一串 19 位左右的数字，在星图达人页的网址里。没有编号就按昵称搜，表里“编号”那一列就是。用 Excel、WPS 打开 CSV 时，把“编号”这一列按文本导入，直接双击打开，19 位数字的末几位会变成 0，再拿去查就不对了。

## 别的办法

| 办法 | 花费 | 能做到哪 | 要准备什么、有什么限制 |
|---|---|---|---|
| 星图后台 | 没查到收费说明 | 找达人、下单；榜单页“找达人 → 榜单 → 导出数据”能下载，有次数限制 | 没做资质认证时只能看 5 位达人；认证要企业资质，个体工商户执照不行 |
| 蒲公英后台 | 没查到收费说明 | 博主广场筛选、看单个博主，批量联系用“招募合作” | 帮助文档里没看到导出名单 |
| 蒲公英官方 API | 没查到 | 授权博主的报价、投后数据、订单 | 品牌账号创建应用，要近一年在蒲公英累计消耗 500 万元 |
| 蝉妈妈、灰豚等会员工具 | 会员费 | 网页上看达人分析，部分支持导出 | 各家会员；见[这几家有没有 API](../answers/chanmama-qiangua-newrank-feigua-huitun-api.md) |
| 本篇的脚本 | 已有 200 个星图编号 $0.016；按词搜一页，星图 $0.004、蒲公英 $0.04 | 一批达人的报价和数据进表格或自己的系统；不能下单 | 一把 Key、Python |

DataXAPI 适合要批量比价、定期更新一份名单，或把达人数据交给自己的系统和 AI 的人。

最后成交价以平台下单页为准：达人随时会改价，下单前再查一次。

## 完整脚本

```python
"""把星图、蒲公英的达人报价存成一张表。只用 Python 标准库（3.9 以上）。
  python3 creators.py xingtu 美食 探店 --pages 5 --min 100000 --max 1000000
  python3 creators.py pgy 露营 --pages 10 --min 10000 --max 100000
  python3 creators.py xingtu --ids 星图名单.txt     手上已有名单：每行一个星图编号
  python3 creators.py pgy --ids 小红书名单.txt      每行一个小红书主页链接，或链接里那段 24 位编号"""
import argparse, csv, http.client, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request, uuid
from pathlib import Path

arg = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
arg.add_argument("platform", choices=["xingtu", "pgy"])
arg.add_argument("words", nargs="*", help="搜索词，每个词分别搜，结果合在一起")
arg.add_argument("--ids", help="名单文件")
arg.add_argument("--pages", type=int, default=1, help="每个词取几页")
arg.add_argument("--min", type=int, help="粉丝数不少于")
arg.add_argument("--max", type=int, help="粉丝数不多于")
arg.add_argument("--budget", type=float, default=1.0, help="这次最多花多少美元")
arg.add_argument("--out", default="creators.csv", help="存到哪个文件；已在里面的达人不会再买")
a = arg.parse_args()
if not 0 <= a.budget <= 1000 or bool(a.words) == bool(a.ids):
    arg.error("--budget 填 0 到 1000 的数；搜索词和 --ids 二选一")
BASE, PRICE, NAME, ID = {
    "xingtu": ("douyin/xingtu/creators", 0.004, "星图", r"(?<![0-9A-Za-z])\d{15,20}(?![0-9A-Za-z])"),
    "pgy": ("xiaohongshu/pgy/creators", 0.04, "蒲公英", r"(?<![0-9A-Za-z])[0-9a-f]{24}(?![0-9A-Za-z])"),
}[a.platform]
SOURCE, BUDGET = "gh-guide-creator-rates", a.budget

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

COLUMNS = ["平台", "编号", "名字", "所在地", "类目", "粉丝", "图文报价(元)", "视频报价(元)", "定制视频报价(元)", "预估播放", "阅读中位数", "互动中位数", "备注"]
GONE = "平台没有这个编号"
out, new, failed = Path(a.out), 0, 0

def table():
    if not out.exists():
        return []
    with out.open(newline="", encoding="utf-8-sig") as f:
        return [row for row in csv.reader(f) if row]

seen = {row[1] for row in table()}

def cell(value):
    """= + - @ 开头的文字，Excel 会当公式算，前面加个单引号。"""
    return "'" + value if isinstance(value, str) and value.lstrip()[:1] in ("=", "+", "-", "@") else value

def save(rows):
    """每取到一页就写进表，表里已有的不重复写。"""
    global new
    fresh = not out.exists()
    with out.open("a", newline="", encoding="utf-8-sig" if fresh else "utf-8") as f:
        w = csv.writer(f)
        if fresh:
            w.writerow(COLUMNS)
        for row in rows:
            if row[1] not in seen:
                seen.add(row[1])
                w.writerow(map(cell, row))
                new += not row[-1]

def line(c):
    x = c.get("ext") or {}
    return [NAME, c["id"], c.get("name"), c.get("location"), "/".join(c.get("categories") or []), (c.get("metrics") or {}).get("followers"),
            x.get("rate_image_note"), x.get("rate_integrated") or x.get("rate_video_note"), x.get("rate_custom"),
            x.get("expected_views"), x.get("median_reads"), x.get("median_engagements"), ""]

def no(got, what):
    """没取到：说清是哪一次。返回要不要停：预算用完，或累计三次没取到。"""
    global failed
    failed += 1
    print(f"{what}：没取到（{got.get('message_zh') or got['code']}）")
    return got["code"] == "over_budget" or failed >= 3

if a.ids:
    ids, bad = [], []
    for n, text in enumerate(Path(a.ids).read_text("utf-8-sig").splitlines(), 1):
        if text.strip():
            found = re.search(ID, text)
            ids.append(found[0]) if found else bad.append(n)
    if bad:
        sys.exit(f"{a.ids} 第 {'、'.join(map(str, bad))} 行认不出{NAME}编号，改好再跑；还没有花钱")
    todo = [one for one in dict.fromkeys(ids) if one not in seen]  # 先去重、去掉表里已有的，再花钱
    print(f"名单 {len(ids)} 行，去重和去掉已在表里的，还要查 {len(todo)} 位")
    size = 50 if a.platform == "xingtu" else 1  # 星图一次能查 50 位
    for i in range(0, len(todo), size):
        part = todo[i:i + size]
        got = get(f"{BASE}/get", PRICE, view="full", **({"ids": ",".join(part)} if size > 1 else {"id": part[0]}))
        if got["code"] == "ok":
            data = got["data"]
            save(map(line, data.get("items") or ([data["item"]] if data.get("item") else [])))
            gone = [m["id"] for m in data.get("missing") or [] if m.get("reason") == "not_found"]
        elif got["code"] == "not_found":
            gone = part
        elif no(got, f"第 {i + 1} 位起的 {len(part)} 位"):
            break
        else:
            continue
        save([NAME, one] + [""] * 10 + [GONE] for one in gone)  # 也记进表，下次不再花钱查
    left = [one for one in todo if one not in seen]
    gone = [row[1] for row in table() if row[-1] == GONE and row[1] in ids]
    if gone:
        print(f"平台没有这 {len(gone)} 个编号：{'、'.join(gone)}")
    if left:
        print(f"还有 {len(left)} 位没查到，同样的命令再跑一次会接着查")
else:
    left, stop = [], False
    for word in a.words:
        cursor = None
        for page in range(1, a.pages + 1):
            got = get(f"{BASE}/search", PRICE, view="full", query=word, followers_min=a.min, followers_max=a.max, cursor=cursor)
            if got["code"] != "ok":
                left.append(word)
                stop = no(got, f"“{word}”第 {page} 页")
                break
            save(map(line, got["data"].get("items") or []))
            if not (cursor := (got.get("page") or {}).get("next_cursor")):
                break
        if stop:
            break
print(f"新增 {new} 位达人，写进 {out}。{bill()}")
sys.exit(1 if left else 0)
```

## 出处

2026-12-23 读取：[星图新客户入驻必读手册](https://www.xingtu.cn/help-center/demander/109046)（2026-12-11 更新）、蒲公英帮助中心《博主广场使用指南》（2026-10-20 更新）、[小红书商业开放平台文档](https://ad-market.xiaohongshu.com/docs-center)。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · 只查蒲公英、还要粉丝画像报告：[pugongying-api](https://github.com/data-x-api/pugongying-api) · 不写代码先看一眼：[蒲公英博主查询](https://dataxapi.com/zh/tools/pgy-creator-search/?ref=gh-guide-creator-rates)

DataXAPI 团队
