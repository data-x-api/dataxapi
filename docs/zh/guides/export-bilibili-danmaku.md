# 导出 B 站视频弹幕：给 BV 号，存成 CSV

能，不用登录 B 站。给 BV 号或视频链接，一条命令把当前能看到的弹幕存成 CSV：弹幕内容、出现在第几秒、什么时候发的。一个视频两次调用，共 $0.004，不管有几千条：实测 3 个视频 3,692 条弹幕花了 $0.012。

核对日期：2026-12-25。

## 准备，只做一次

只用 Python 标准库，3.9 以上。Key 在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-bilibili-danmaku)建，新账户免费试用最多 333 次、共 $0.10，不用绑卡。

```bash
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/export.py
curl -O https://raw.githubusercontent.com/data-x-api/dataxapi/main/examples/export/dataxapi.py
export DATAXAPI_API_KEY=你的Key
```

## 一条命令

```bash
python3 export.py danmaku BV1ECeJ65EZS BV1iWtR6pEFP BV1xx411c7mD --out bili --yes
```

```text
B站视频详情 3 次 × $0.002，B站视频弹幕 3 次 × $0.002
大约 $0.012，最多 $0.012；预算 $1，到了就停。实际扣多少，跑完列出来。
“开箱我的AI账单” | bilibili Builder Club · B站Builder交流日主题分享 第 1 页：18 条
欢 迎 来 到 A G I 时 代 第 1 页：74 条
字幕君交流场所 第 1 页：3600 条
bili-弹幕.csv：3692 条
这次扣费 $0.012
```

| 视频 | 第几秒 | 弹幕 | 发送时间（UTC） |
|---|---:|---|---|
| BV1iWtR6pEFP | 0 | 视频搜索喝彩城堡 | 2026-09-08 11:42:00 |
| BV1iWtR6pEFP | 0.802 | 希望多些人也可以关注一下B站的吉祥物，名叫“22”和“33”（KY致歉）。 | 2026-10-06 11:20:33 |

- 不加 `--yes` 只报价，不调用。`--budget 0.5` 把这次封顶在 $0.5，不写就是 $1。
- 中断了或预算用完了，用同一条命令再跑，只取剩下的，取过的页不再付费。翻页位置保留 1 小时，隔久了换一个 `--out` 重取。

## 拿来做什么

数哪句话刷得最多、哪一段弹幕最密：

```python
import collections, csv
rows = [r for r in csv.DictReader(open("bili-弹幕.csv", encoding="utf-8-sig")) if r["视频"] == "BV1xx411c7mD"]
print(collections.Counter(r["弹幕"] for r in rows).most_common(5))
print(collections.Counter(int(float(r["第几秒"])) // 10 * 10 for r in rows).most_common(3))
```

BV1xx411c7mD 这个老视频，3,600 条里“考古”2,047 条、“合影”350 条；一半以上落在前 10 秒（1,828 条）。

## 自己写代码要注意 cid

弹幕按视频的 `cid` 取，不是 BV 号，所以要先取一次视频详情。`ext.cid` 是第一 P 的，`ext.parts` 是这个视频一共几 P；脚本只取第一 P。

```bash
npx dataxapi call bilibili.videos.get id=BV1ECeJ65EZS view=full        # 看 ext.cid
npx dataxapi call bilibili.videos.danmaku.list cid=41919578150 --out 弹幕.json
```

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`bilibili.videos.get`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/bilibili/videos/get.md) | 视频详情，`view=full` 带 cid 和分 P 数 | $0.002 |
| [`bilibili.videos.danmaku.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/bilibili/videos/danmaku/list.md) | 一个 cid 的全部可见弹幕，一次给完 | $0.002 |
| [`bilibili.videos.comments.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/bilibili/videos/comments/list.md) | 视频评论，一页最多 20 条 | $0.002 |

## 要知道的

- 热门视频只保留一部分弹幕：BV1xx411c7mD 的页面写着 12.9 万条，现在能看到、能导出的是 3,600 条。弹幕少的视频是全的，另外两个视频导出的条数和页面写的一样。
- 弹幕不带发送者。
- 自己直接请求 B 站，量一大常碰到 [-412](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/bilibili-412-wbi.md) 和 [-352](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/bilibili-352-risk-control.md)；走接口不用处理。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [脚本 export.py](https://github.com/data-x-api/dataxapi/blob/main/examples/export/export.py) · [B 站评论怎么导出](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/export-bilibili-comments.md) · [B 站全部接口](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/bilibili.md)

DataXAPI 团队
