# 批量查达人报价和数据：星图、蒲公英一次查一批博主

能一次查一批。手上有星图编号，50 位一次 $0.004，200 位 4 次共 $0.016，带植入和定制视频报价、预估播放；小红书蒲公英要逐位查，一位 $0.04，200 位 $8；按关键词找人便宜得多，一页 20 位 $0.04，200 位 $0.40。下面一个脚本两边都查，结果存成同一张表。不用星图、蒲公英的账号。

核对日期：2026-12-23。报价是达人在平台上挂的价，单位是人民币元；调用费单位是美元。

## 三步跑起来

1. 装好 Python 3.9 以上；在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-creator-rates)建一把 Key。新账户免费试用最多 333 次、共 $0.10，不用绑卡。
2. 把[文末的脚本](#完整脚本)存成 `creators.py`。
3. 选一种用法运行：

```bash
export DATAXAPI_API_KEY=你的Key

# 找人：抖音星图，昵称里带这两个词、10 万到 100 万粉，每个词取 5 页
python3 creators.py xingtu 美食 探店 --pages 5 --min 100000 --max 1000000

# 找人：小红书蒲公英，写过“露营”的博主，1 万到 10 万粉，取 2 页
python3 creators.py pgy 露营 --pages 2 --min 10000 --max 100000

# 手上已有名单：ids.txt 每行一个星图编号，或一个小红书主页链接
python3 creators.py xingtu --ids ids.txt --out 名单报价.csv
python3 creators.py pgy --ids ids.txt --out 名单报价.csv --budget 8
```

- `--budget` 是这次最多花多少美元，默认 1，到了就停，已经取到的都在表里。
- `--out` 是存到哪个文件，不写就是 `creators.csv`。同一个文件里已有的达人不会重复写；过一阵要更新报价，换个文件名重新取。
- 免费试用的 $0.10 够跑完第一条命令，再取一页蒲公英。

2026-12-23 实际运行：

```text
$ python3 creators.py xingtu 美食 探店 --pages 5 --min 100000 --max 1000000
新增 199 位达人，写进 creators.csv，扣费 $0.0400

$ python3 creators.py pgy 露营 --pages 2 --min 10000 --max 100000
新增 38 位达人，写进 creators.csv，扣费 $0.0800

$ python3 creators.py xingtu --ids ids.txt --out 名单报价.csv        # 名单里 199 个星图编号
新增 199 位达人，写进 名单报价.csv，扣费 $0.0160
```

`creators.csv` 里的几行（名字和编号这里遮掉了，你跑出来是完整的）：

| 平台 | 编号 | 名字 | 所在地 | 类目 | 粉丝 | 图文报价(元) | 视频报价(元) | 定制视频报价(元) | 预估播放 | 阅读中位数 | 互动中位数 |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 星图 | 7087… | 美\*\* | 怀化 | 美食 | 756329 | | 7710 | 12000 | 50279 | | |
| 星图 | 6629… | 美\*\* | 安徽省 宿州市 | 美食 | 902903 | | 11800 | 15200 | 20781 | | |
| 星图 | 7349… | 美\*\* | 濮阳 | 生活 | 112432 | | 3600 | 5000 | 2853 | | |
| 蒲公英 | 533b… | 可\*\* | 北京 | 出行旅游/时尚 | 59185 | 7500 | 12000 | | | 7734 | 469 |
| 蒲公英 | 621e… | S\*\* | 广东 广州 番禺区 | 影视综资讯/时尚 | 44459 | 1500 | 1500 | | | 6250 | 324 |

这次 199 位星图达人里，129 位挂了视频报价；38 位蒲公英博主都有图文报价。空着的格子是达人没挂这一项，或平台没给这个数。

**两个平台的搜法不一样。** 星图按昵称里的词找，搜“美食”得到的是名字带“美食”的号；蒲公英按博主写的内容找，搜“露营”得到的是写过露营的博主。所以找星图达人时多换几个词，或者先有名单再批量查。

## 查 200 个达人一共多少钱

| 要什么 | 抖音星图 | 小红书蒲公英 |
|---|---:|---:|
| 按关键词找 200 位，带报价 | 10 页，$0.04 | 10 页，$0.40 |
| 已有 200 位的名单，查报价 | 4 次，$0.016 | 200 次，$8 |
| 再加每人近 30 天的数据表现 | 200 次，$0.80 | 200 次，$8 |
| 再加每人的粉丝画像 | 200 次，$0.80 | 200 次，$8 |

省钱的做法是先用搜索拿到报价和粉丝数，筛到 20 位左右，再查这 20 位的数据表现和画像：星图共 $0.16，蒲公英共 $1.60。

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

- **小红书**：博主主页链接 `xiaohongshu.com/user/profile/` 后面那段 24 位编号，就是蒲公英的博主编号。整条链接贴进 `ids.txt` 就行，脚本会自己取。
- **抖音**：星图编号和抖音号不是一回事，是一串 19 位左右的数字，在星图达人页的网址里。没有编号就按昵称搜，表里“编号”那一列就是。

## 别的办法，分别适合谁

| 办法 | 花费 | 能做到哪 | 适合 |
|---|---|---|---|
| 星图后台 | 免费 | 找达人、下单；榜单页“找达人 → 榜单 → 导出数据”能下载，有次数限制。没做资质认证时只能看 5 位达人，认证要企业资质，个体工商户执照不行 | 有企业主体，本来就在星图投放 |
| 蒲公英后台 | 免费 | 博主广场筛选、看单个博主；帮助文档里没看到导出名单，批量联系用“招募合作” | 有品牌账号，要直接下单合作 |
| 蒲公英官方 API | 按官方规则 | 授权博主的报价、投后数据、订单；文档写着创建应用要近一年在蒲公英累计消耗 500 万元 | 大品牌、大代理商自建系统 |
| 蝉妈妈、灰豚等会员工具 | 会员费 | 网页上看达人分析，部分支持导出 | 天天选人、想要现成榜单，见[这几家有没有 API](../answers/chanmama-qiangua-newrank-feigua-huitun-api.md) |
| 本篇的脚本 | 200 位 $0.016 起 | 一批达人的报价和数据进表格或自己的系统；不能下单 | 要批量比价、定期更新名单、给 AI 用 |

最后成交价以平台下单页为准：达人随时会改价，下单前再查一次。

## 完整脚本

```python
"""把星图、蒲公英的达人报价存成一张表。只用 Python 标准库（3.9 以上）。
  python3 creators.py xingtu 美食 探店 --pages 5 --min 100000 --max 1000000
  python3 creators.py pgy 露营 --pages 10 --min 10000 --max 100000
  python3 creators.py xingtu --ids ids.txt        手上已有名单：每行一个星图编号
  python3 creators.py pgy --ids ids.txt           每行一个小红书主页链接，或链接里那段 24 位编号"""
import argparse, csv, json, os, re, time, urllib.error, urllib.parse, urllib.request, uuid
from pathlib import Path

arg = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
arg.add_argument("platform", choices=["xingtu", "pgy"])
arg.add_argument("words", nargs="*")
arg.add_argument("--ids")
arg.add_argument("--pages", type=int, default=1)
arg.add_argument("--min", type=int)
arg.add_argument("--max", type=int)
arg.add_argument("--budget", type=float, default=1.0, help="这次最多花多少美元")
arg.add_argument("--out", default="creators.csv", help="存到哪个文件；已在里面的达人不重复写")
a = arg.parse_args()
BASE = {"xingtu": "douyin/xingtu/creators", "pgy": "xiaohongshu/pgy/creators"}[a.platform]
PRICE = {"xingtu": 0.004, "pgy": 0.04}[a.platform]
spent = 0.0

def get(action, **params):
    global spent
    if spent + PRICE > a.budget + 1e-9:
        raise SystemExit(f"到了预算 ${a.budget}，停在这里；已经取到的都在表里")
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None} | {"view": "full"})
    head = {"Authorization": "Bearer " + os.environ["DATAXAPI_API_KEY"], "X-Max-Price": str(PRICE),
            "Idempotency-Key": str(uuid.uuid4()), "X-Source": "gh-guide-creator-rates"}  # 重发不会重复扣费
    for wait in (3, 10, None):
        try:
            req = urllib.request.Request(f"https://api.dataxapi.com/v1/{BASE}/{action}?{query}", headers=head)
            with urllib.request.urlopen(req, timeout=60) as r:
                got = json.load(r)
            spent += float(got["meta"]["billing"]["amount"])
            return got
        except urllib.error.HTTPError as e:
            error = json.loads(e.read() or b"{}")
            spent += float(error.get("amount") or 0)
            if error.get("retry") in ("no", "after_fix") or wait is None:
                print("没取到：", error.get("message_zh") or error.get("code"))
                return None
        except OSError as e:
            if wait is None:
                print("没取到：", e)
                return None
        time.sleep(wait)

def pages():
    if a.ids:
        ids = [re.search(r"[0-9a-f]{24}|\d{15,}", line)[0] for line in Path(a.ids).read_text().splitlines() if line.strip()]
        if a.platform == "xingtu":  # 星图一次能查 50 位
            for i in range(0, len(ids), 50):
                yield (get("get", ids=",".join(ids[i:i + 50])) or {"data": {"items": []}})["data"]["items"]
        else:
            for one in ids:
                yield [got["data"]["item"]] if (got := get("get", id=one)) else []
        return
    for word in a.words:
        cursor = None
        for _ in range(a.pages):
            got = get("search", query=word, followers_min=a.min, followers_max=a.max, cursor=cursor)
            if not got:
                break
            yield got["data"]["items"]
            if not (cursor := got["page"]["next_cursor"]):
                break

COLUMNS = ["平台", "编号", "名字", "所在地", "类目", "粉丝", "图文报价(元)", "视频报价(元)", "定制视频报价(元)", "预估播放", "阅读中位数", "互动中位数"]
out, new = Path(a.out), not Path(a.out).exists()
seen = set() if new else {row[1] for row in csv.reader(out.open(encoding="utf-8-sig"))}
rows = 0
with out.open("a", newline="", encoding="utf-8-sig" if new else "utf-8") as f:
    w = csv.writer(f)
    if new:
        w.writerow(COLUMNS)
    for page in pages():
        for c in page:
            if c["id"] in seen:
                continue
            seen.add(c["id"])
            x = c.get("ext") or {}
            w.writerow([{"xingtu": "星图", "pgy": "蒲公英"}[a.platform], c["id"], c["name"], c.get("location"), "/".join(c.get("categories") or []),
                        c["metrics"]["followers"], x.get("rate_image_note"), x.get("rate_integrated") or x.get("rate_video_note"),
                        x.get("rate_custom"), x.get("expected_views"), x.get("median_reads"), x.get("median_engagements")])
            rows += 1
        f.flush()
print(f"新增 {rows} 位达人，写进 {out}，扣费 ${spent:.4f}")
```

## 出处

2026-12-23 读取：[星图新客户入驻必读手册](https://www.xingtu.cn/help-center/demander/109046)（2026-12-11 更新）、蒲公英帮助中心《博主广场使用指南》（2026-10-20 更新）、[小红书商业开放平台文档](https://ad-market.xiaohongshu.com/docs-center)。

更多：[按任务找教程](README.md) · 只查蒲公英、还要粉丝画像报告：[pugongying-api](https://github.com/data-x-api/pugongying-api) · 不写代码先看一眼：[蒲公英博主查询](https://dataxapi.com/zh/tools/pgy-creator-search/?ref=gh-guide-creator-rates)

DataXAPI 团队
