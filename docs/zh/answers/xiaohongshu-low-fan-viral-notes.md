# 小红书低粉爆文怎么找：筛选条件、真实结果和手工找法

低粉爆文就是账号没多少粉丝、单篇却跑出来的笔记。用 DataXAPI 的小红书热门笔记榜，输入你的赛道词，每页 $0.04，这次每个词首屏 34 条，都带粉丝数、阅读、点赞和收藏，按“粉丝不超过 5,000、点赞不低于 1,000、收藏不低于点赞的三成”筛一遍就有名单；不花钱也能在 App 里手工找，慢一些。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 取蒲公英内容广场的热门笔记榜：小红书热门、产品种草、电商推广、蒲公英合作等 8 个榜，看整榜或只看和某个词有关的，近 3等 | [`xiaohongshu.pgy.notes.trending`](../apis/xiaohongshu/pgy/notes/trending.md) | $0.04 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按用户编号或主页链接取小红书账号资料：昵称、小红书号、简介、粉丝数、关注数、笔记数、是否认证等 | [`xiaohongshu.users.get`](../apis/xiaohongshu/users/get.md) | $0.02 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 筛选条件怎么定？

先要看清一件事：点赞高不等于值得学。抽奖、领券、猎奇视频都能让小号冲出很高的阅读，照着做学不到东西。所以我们筛三道：

5,000、1,000、三成是我们拿两个赛道试过后定的起点，不是平台标准。小众赛道一条都筛不出来，就先把点赞降到 300；大赛道出来太多，把粉丝压到 1,000。只想要新笔记的，最后可以再按发布时间筛一步。

| 条件 | 起步值 | 为什么要有它 |
| --- | --- | --- |
| 粉丝数 | 不超过 5,000 | 大号有老粉托底，数据好不代表选题好 |
| 点赞 | 不低于 1,000 | 去掉只是阅读高、没人认可的 |
| 收藏 ÷ 点赞 | 不低于 0.3 | 愿意收藏，说明内容有用、以后还要看。做情绪和搞笑内容的，可以去掉这一条 |

## 真跑一次：同样的条件，两个词差很远

2026 年 12 月 23 日，我们用“早八通勤”和“露营”各取热门笔记榜的第一页，两次共 $0.08。30 天是榜单的统计期，不是发布时间；下面的结果只按粉丝、赞、收藏筛：

“露营”榜上也有 14 条小号笔记，但大多是搞笑、猎奇视频和领券帖，看的人多，收藏的人少。最后只剩一条“户外手搓一个柚子炉烤肉”：3,720 粉，10.7 万阅读，2,965 赞，1,736 收藏。“早八通勤”剩 13 条，是个值得继续挖的方向。只看点赞榜，看不出这个差别。要是再加一步，只留 11 月 23 日及以后发布的，早八通勤剩 5 条，露营一条不剩。

| 赛道词 | 首屏取回 | 粉丝 ≤ 5,000 | 再要点赞 ≥ 1,000 | 再要收藏够三成 |
| --- | --- | --- | --- | --- |
| 早八通勤 | 34 条 | 16 条 | 15 条 | **13 条** |
| 露营 | 34 条 | 14 条 | 11 条 | **1 条** |

## “早八通勤”筛出来的笔记

按“点赞是粉丝的几倍”从高到低排，取前八条：

放在一起看就有规律：标题几乎都不写“早八通勤”四个字，写的是一个具体结果，比如“显得上镜”“被同事夸了三天”“腿粗却上镜”。收藏最多的两条，一条是穿搭清单，一条是美甲合集，都是可以存下来照着做的。接下来该做的是打开这几条，看封面第一眼和评论区在问什么。

| 标题 | 粉丝 | 阅读 | 点赞 | 收藏 | 点赞是粉丝的几倍 |
| --- | --- | --- | --- | --- | --- |
| 终于知道她为什么这么上镜了 | 161 | 52.7 万 | 3,396 | 1,832 | 21.1 |
| 腿粗却非常上镜的穿搭必吃榜 | 2,323 | 41.7 万 | 26,431 | 24,789 | 11.4 |
| Mark一期美女必做纯色美甲 | 1,375 | 34.2 万 | 10,648 | 7,409 | 7.7 |
| 再说一万遍……真的太显气色了 | 568 | 45.2 万 | 3,082 | 1,461 | 5.4 |
| 接过小票那一刻，当场懵住了 | 2,913 | 62.5 万 | 10,674 | 4,098 | 3.7 |
| 姐再次next level波点了 | 1,719 | 20.8 万 | 5,135 | 1,809 | 3.0 |
| 懒得化妆的都给老娘去戴 | 1,162 | 17.6 万 | 2,335 | 945 | 2.0 |
| 开会穿了俩小时，被同事夸了三天 | 2,190 | 26.7 万 | 3,426 | 1,479 | 1.6 |

## 不用接口，怎么手工找？

**只用小红书 App。** 搜你的赛道词，在筛选里选“最多点赞”或“最多收藏”，时间选“一周内”或“半年内”。一条条点开，再点进作者主页看粉丝数，5,000 以下的记进表格。看 50 条大约能留下几条，适合一周找一次选题。

**小号的推荐页。** 一个账号只看、只赞、只收藏某个赛道的小号笔记，推荐页会越来越集中在这个赛道。不花钱，靠人一条条看，没有现成的表格。

**浏览器插件。** 社媒虾 MediaClaw 这类插件在你自己登录的小红书网页上采搜索结果，会员功能里有“批量筛选低粉爆款”，个人版季付 ¥99，折 ¥33/月。采的时候要开着电脑和浏览器。

**在 AI 助手里说一句话。** [接上 DataXAPI](https://dataxapi.com/zh/mcp/?ref=gh-answers) 后说：“取小红书近 30 天‘早八通勤’的热门笔记，只取第一页，留下粉丝不超过 5,000、点赞不低于 1,000、收藏不低于点赞三成的，按点赞除以粉丝排序，再总结这些标题有什么共同点。最多花 $0.05。”不用写代码。

## 能直接跑的脚本

命令后面跟你的赛道词，可以给几个：`python3 low_fan_notes.py 早八通勤 露营`，重复的词只取一次。脚本每个词只取第一页。结果存成 `low_fan_notes.csv`：取回的每条笔记都在，每个词内合条件的标着“是”、排在前面，带笔记编号、作者编号和原链接。想换阈值，直接在表里筛，不用再取一次。等跑完再用 Excel 打开。

**每跑一次都会重新取、重新扣费。** 每次运行新建一个目录（例如 `lowfan-1223-213005`），两批数据不会混。有词没取到的，把那个词放在命令后面单独跑。要取整榜，跟着返回里的 `page.next_cursor` 往下翻，每页 $0.04，先设好总预算。

low_fan_notes.py：

```python
# 存成 low_fan_notes.py
# 安装：pip install requests
# 设 Key：export DATAXAPI_API_KEY=dx_...（Windows PowerShell 用 $env:DATAXAPI_API_KEY="dx_..."）
# 运行：python3 low_fan_notes.py 早八通勤 露营；只补一个词：python3 low_fan_notes.py 露营
import csv, os, sys, time, uuid
import requests

WORDS = list(dict.fromkeys(sys.argv[1:])) or ["早八通勤"]   # 你的赛道词，可以给几个
FANS, LIKES, SAVES = 5000, 1000, 0.3   # 粉丝不超过、点赞不低于、收藏至少是点赞的几成
API, KEY = "https://api.dataxapi.com/v1/xiaohongshu/", os.environ["DATAXAPI_API_KEY"]
FOLDER = time.strftime("lowfan-%m%d-%H%M%S")   # 每次运行一个新目录
os.makedirs(FOLDER)
costs, unsure, stop, missing = [], [], [], []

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

for word in WORDS:
    got = call("pgy/notes/trending", "0.04", query=word, window="30d")   # 只取第一页
    if not got:
        missing.append(word)
        continue
    rows, small, liked, kept = [], 0, 0, 0
    for n in got[0]:
        who, m = n.get("author") or {}, n.get("metrics") or {}
        fans, likes, saves = who.get("followers"), m.get("likes"), m.get("favorites")   # 缺的留空，不当 0 算
        a = fans is not None and fans <= FANS
        b = a and (likes or 0) >= LIKES
        c = b and (saves or 0) >= SAVES * likes
        small, liked, kept = small + a, liked + b, kept + c
        rows.append([word, "是" if c else "", n.get("title"), fans, m.get("views"), likes, saves, m.get("comments"),
                     round(likes / fans, 1) if fans and likes is not None else "", (n.get("published_at") or "")[:10],
                     n.get("id"), who.get("name"), who.get("id"), n.get("url")])
    rows.sort(key=lambda r: (not r[1], -(r[8] or 0)))   # 每个词内入选的在前，再按“点赞是粉丝的几倍”从高到低
    save("low_fan_notes.csv", ["词", "入选", "标题", "粉丝", "阅读", "点赞", "收藏", "评论", "点赞是粉丝的几倍", "发布日期",
                               "笔记编号", "作者", "作者编号", "链接"], rows)
    print(f"{word}：{len(rows)} 条 → 粉丝≤{FANS} 的 {small} 条 → 点赞≥{LIKES} 的 {liked} 条 → 收藏够的 {kept} 条")

print(f"扣费 ${sum(costs):.2f}")
if unsure:
    print(f"另有 {len(unsure)} 次断过线，扣没扣以控制台的调用记录为准")
if missing:
    print("缺这几个词，只补它们：python3 low_fan_notes.py", *missing)
if os.listdir(FOLDER):
    print("表在", FOLDER)
else:
    os.rmdir(FOLDER)   # 一条都没取到，不留空目录
sys.exit(1 if missing else 0)
```

一个词取一页 $0.04，十个词 $0.4。注册送的 $0.1 试用够先跑 2 个词。

## 我们踩到的坑

**“近 30 天”不是发布时间。** 它是榜单统计的时间段。12 月 23 日查到的笔记里，有一条是 10 月 24 日发的，隔了两个月还在涨。只要新笔记，自己再按发布日期筛一遍。

**词是按全文匹配的，会混进不相干的。** “露营”榜上有两篇“88vip积分兑换”，一篇的作者 125 个粉丝、23.8 万阅读。它们靠福利起量，按低粉爆文算就全错了。收藏那道条件正好把它们挡掉。

**粉丝数是查询当天的，不是发笔记那天的。** 一篇笔记火了，作者会跟着涨粉。现在 4,000 粉的号，发的时候可能只有几百，所以上限别卡得太死。

**同一个作者会占好几个位置。** “露营”榜上有个 5,850 粉的号，两条标题一样的视频都在榜。统计有多少个账号跑出来时，按表里的作者编号去重。

## 几种找法怎么选？

价格和功能是 2026 年 12 月 23 日在各家页面上读到的。

| 找法 | 粉丝数怎么来 | 花多少 | 要准备什么 |
| --- | --- | --- | --- |
| **DataXAPI 热门笔记榜** | 每条自带，还有阅读数 | 每页 $0.04，这次每个词首屏 34 条；每周查 10 个词、各取一页，一个月 $1.6 | 一把 Key，或接好的 AI 助手 |
| DataXAPI 关键词搜索 | 搜索结果没有，按作者再查 | 搜索 $0.02 一次，查作者 $0.02 一位 | 同上；适合榜上没有的冷门词 |
| 小红书 App 手工找 | 点进主页看 | 不花钱，花时间 | 手机 |
| 社媒虾 MediaClaw | 插件采集时补全 | 个人版季付 ¥99，折 ¥33/月 | 电脑、浏览器插件、登录小红书网页版 |

## DataXAPI 适合哪些活？

**适合：** 每周给几个赛道各出一张低粉爆文表、给新号找对标账号、把标题和互动数据交给 AI 归类。每个榜最多给前 100 条。

**用到别人的内容：** 借的是选题和写法，要用原图和原文，先征得作者同意。

榜单还有哪几种、参数怎么填，看[小红书爆款笔记榜接口](xiaohongshu-trending-notes-api.md)；从一个词往外拓选题，看[小红书爆款选题怎么批量找](xiaohongshu-hit-topic-ideas.md)；抖音也想找低粉爆款，看[抖音低粉爆款怎么找](douyin-low-fan-viral-videos.md)；在比各种采集办法的，看[小红书数据怎么采集](how-to-collect-xiaohongshu-data.md)；找到对标账号后想拆它说了什么，看[批量提取抖音博主的口播文案](douyin-creator-videos-transcripts-bulk.md)。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英内容广场热门笔记，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.notes.trending

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书用户资料，$0.02 / 次
npx dataxapi call xiaohongshu.users.get 'id=63bed214000000002702b862'

# 小红书蒲公英内容广场热门笔记连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.notes.trending --pages 5 --max-spend 0.2 --out 结果.json
```

## 返回长什么样

`xiaohongshu.pgy.notes.trending` 在 2026-11-07 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 浏览 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 出差摸鱼，路上路过服装店，看到这个… | 7… | 7,175 | 2,836 | 1,966,848 | 2026-10-30 00:54 |
| 茶商早上醒来发现自己成大毒枭了… | 科… | 302,598 | 1,030 | 6,458,147 | 2026-10-30 04:07 |
| 遇到这种情况怎么啊！难得点到333的靓号…… | 盒… | 28,251 | 793 | 5,947,650 | 2026-10-27 10:39 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-23。

- MediaClaw：价格方案
- MediaClaw：小红书爆款分析

## 接着看

- [小红书爬虫总被封，自己维护和按次调用各要花多少](xiaohongshu-scraper-blocked-cost.md)
- [小红书笔记评论怎么批量导出，分析用户痛点](export-xiaohongshu-comments-pain-points.md)
- [扣子怎么接小红书数据](xiaohongshu-coze.md)
- [Dify 怎么接小红书数据（MCP）](xiaohongshu-dify.md)
- [小红书 MCP 报 300011 账号异常、海外服务器跳 rednote 怎么办](xiaohongshu-mcp-300011.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-low-fan-viral-notes/
