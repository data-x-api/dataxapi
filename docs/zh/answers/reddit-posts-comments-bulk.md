# Reddit 的帖子和评论怎么批量抓取：不写代码的做法、脚本和价格

先按社区或关键词拿到帖子，再用帖子编号翻它的评论。用 DataXAPI 做，1,000 条社区帖子约 $0.08，1,000 条评论约 $0.25，不用 Reddit 账号，也不用申请官方接口；可以让 AI 助手直接出表，也可以用下面的脚本。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按社区名取一页该 Reddit 社区的帖子，可按热门、最新或最高分排 | [`reddit.subreddits.posts.list`](../apis/reddit/subreddits/posts/list.md) | $0.002 / 次 |
| 按帖子编号或链接取一页 Reddit 评论：正文、评论者、得分、回复数、发布时间，含前几层回复 | [`reddit.posts.comments.list`](../apis/reddit/posts/comments/list.md) | $0.002 / 次 |
| 按搜索词取一页 Reddit 帖子，可按相关、最新或最高分排，可限定发布时间 | [`reddit.posts.search`](../apis/reddit/posts/search.md) | $0.002 / 次 |
| 在一个 Reddit 社区里按搜索词找帖子，按相关度或最新排：标题、作者、得分、评论数、发布时间、链接 | [`reddit.subreddits.posts.search`](../apis/reddit/subreddits/posts/search.md) | $0.0008 / 次 |
| 按用户名取一页这个 Reddit 用户发过的评论，按最新或最高分排：正文、发布时间、得分，和它所在帖子的编号 | [`reddit.users.comments.list`](../apis/reddit/users/comments/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 不写代码，有哪些做法？

看你要多少：一个帖子的评论，用网页导出工具下成表格；一批帖子和评论，在 AI 助手里说一句话就能出表。

**只要一个帖子的评论。** 打开 [Reddit 评论导出](https://dataxapi.com/tools/reddit-comment-export/)（页面是英文的），粘贴帖子链接，前 100 条免费，不用登录，下载成 CSV。

**要看清谁回复谁。** 装了 uv 的，一行命令 `uvx reddit-thread-export 帖子链接`，原帖和评论存成 CSV，带回复层级，先报价再取。这是我们开源的 [reddit-thread-export](https://github.com/data-x-api/reddit-thread-export)。

**要一批帖子。** 给 AI 助手[接上 DataXAPI](https://dataxapi.com/zh/mcp/?ref=gh-answers)，说一句：“取 r/Notion 近 30 天得分最高的一页帖子，再把得分前 3 的帖子按最新把评论翻完。出两张表，用帖子编号对上。然后告诉我大家抱怨最多的五件事，每件给两句原话和链接。最多花 $0.15。”

**Reddit 站内搜索**不收费，按词列出帖子，一页页看。批量取多出来的是表格：能统计、能定期更新、能交给 AI 归类。

## 从哪里开始找帖子？

选错入口，后面抓再多也没用。先在社区里翻两页，看看大家说的是不是你要的事，再决定抓多少。条数是 2026 年 12 月 23 日实际返回的：

| 你手上有什么 | 用哪个接口 | 一次几条 | 1,000 条约多少钱 |
| --- | --- | --- | --- |
| 知道社区名 | [`reddit.subreddits.posts.list`](../apis/reddit/subreddits/posts/list.md)，可按热门、最新、得分排；按得分排时，能限定近 24 小时到全部时间 | 25 条 | $0.08 |
| 只在某个社区里搜一个词 | [`reddit.subreddits.posts.search`](../apis/reddit/subreddits/posts/search.md) | 通常 7 条 | $0.1144 |
| 只有关键词，不知道在哪个社区 | [`reddit.posts.search`](../apis/reddit/posts/search.md) | 7 条 | $0.286 |
| 有帖子链接，要评论 | [`reddit.posts.comments.list`](../apis/reddit/posts/comments/list.md) | 8 条，带回复关系 | $0.25 |
| 想看某个用户发过什么 | [`reddit.users.posts.list`](../apis/reddit/users/posts/list.md)、[`reddit.users.comments.list`](../apis/reddit/users/comments/list.md) | 按返回为准 | 每次 $0.002 |

## 真跑一次：r/Notion 三个热帖

2026 年 12 月 23 日，我们取 r/Notion 近 30 天得分最高的一页帖子，再把前三个帖子的评论翻到底。25 个帖子、325 条评论，43 次调用，扣费 $0.086。325 条里有 133 条是回复别人的，表里都写着回复的是哪一条；其中 3 条的上一级评论不在表里，按编号关联时把它们单独留着。

三个帖子有两个在说同一件事：免费版的 5,000 个块上限。我们另按默认排序取过第一个帖子的评论，排在最前的一条得分 248，大意是它没赚到投资人想要的钱，正在使劲挤用户。只看帖子标题，你只知道有人生气；翻了评论才看得到有人已经说要搬去 Obsidian。

| 帖子 | 页面写的评论数 | 按最新翻到底 | 翻了几页 |
| --- | --- | --- | --- |
| What do you mean 5k blocks… | 323 | 176 条 | 22 |
| CANCEL your Notion SUBSCRIPTION! | 173 | 122 条 | 16 |
| Notion's official MCP server injects… | 29 | 27 条 | 4 |

## 能直接跑的脚本

改 `COMMUNITY, POSTS, PAGES` 那一行的社区名和帖子数就能用。先取这个社区近 30 天得分最高的一页帖子，再把前几个帖子的评论按最新翻完，写出 `posts.csv` 和 `comments.csv`，都带得分和原链接。翻一页写一页，中途断了，已经取到的都在表里；等跑完再用 Excel 打开。

**每跑一次都会重新取、重新扣费。** 每次运行新建一个目录（例如 `reddit-1223-213005`），两批数据不会混。只想补缺的帖子，把脚本最后列出的帖子编号放在命令后面跑，只取这几个帖子的评论，从第一页翻起。上面三个帖子跑完约 6 分钟，交给 AI 助手运行的，让它在后台跑。

reddit_threads.py：

```python
# 存成 reddit_threads.py
# 安装：pip install requests
# 设 Key：export DATAXAPI_API_KEY=dx_...（Windows PowerShell 用 $env:DATAXAPI_API_KEY="dx_..."）
# 运行：python3 reddit_threads.py；只补几个帖子的评论：python3 reddit_threads.py 帖子编号 帖子编号
import csv, os, sys, time, uuid
import requests

COMMUNITY, POSTS, PAGES = "Notion", 3, 60   # 社区名、取前几个帖子的评论（最多 25）、每帖最多翻几页
API, KEY = "https://api.dataxapi.com/v1/reddit/", os.environ["DATAXAPI_API_KEY"]
FOLDER = time.strftime("reddit-%m%d-%H%M%S")   # 每次运行一个新目录
os.makedirs(FOLDER)
costs, unsure, stop, missing = [], [], [], []

def about(x):
    return (x.get("author") or {}).get("username"), x.get("published_at"), (x.get("ext") or {}).get("score")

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

# 第一步：社区近 30 天得分最高的一页帖子。命令后面给了帖子编号的，跳过这一步。
posts = [{"id": i} for i in dict.fromkeys(sys.argv[1:])]
if not posts:
    got = call("subreddits/posts/list", "0.002", id=COMMUNITY, sort="popular", window="30d", view="full")
    posts = got[0] if got else []
    if got:
        save("posts.csv", ["帖子编号", "标题", "作者", "发布时间", "得分", "评论数", "链接", "正文"],
             [[p["id"], p.get("title"), *about(p), (p.get("metrics") or {}).get("comments"), p.get("url"), p.get("text")] for p in posts])
        posts = posts[:POSTS]

# 第二步：一个个帖子按最新翻评论，翻一页写一页，按评论编号去重。
for p in posts:
    seen, cursor, pages = set(), None, 0
    while pages < PAGES:
        got = call("posts/comments/list", "0.002", id=p["id"], sort="latest", view="full", cursor=cursor)
        if not got:
            break
        new = {c["id"]: c for c in got[0] if c["id"] not in seen}
        save("comments.csv", ["帖子编号", "评论编号", "回复给谁", "作者", "发布时间", "得分", "链接", "正文"],
             [[p["id"], i, c.get("parent_id"), *about(c), c.get("url"), c.get("text")] for i, c in new.items()])
        seen.update(new)
        pages, cursor = pages + 1, got[1]
        if not cursor:
            break
    if not got or cursor:
        missing.append(p["id"])
    print(p["id"], (p.get("title") or "")[:40], "| 页面写", (p.get("metrics") or {}).get("comments", "—"), "条，取到", len(seen), "条，翻了", pages, "页")

print(f"{len(posts)} 个帖子的评论，扣费 ${sum(costs):.4f}")
if not posts:
    print("帖子没取到")
if unsure:
    print(f"另有 {len(unsure)} 次断过线，扣没扣以控制台的调用记录为准")
if missing:
    print("评论没取全，只补这几个（从第一页重新翻）：python3 reddit_threads.py", *missing)
if os.listdir(FOLDER):
    print("表在", FOLDER)
else:
    os.rmdir(FOLDER)   # 一条都没取到，不留空目录
sys.exit(1 if missing or not posts else 0)
```

上面的示例花了 $0.086，注册送的 $0.1 试用够跑一遍；先把 3 改成 1，那次只要 $0.046。接口也收 `limit`：评论写 `limit=80`，一次请求最多翻 10 页，按实际翻的页数收费。

## 我们踩到的坑

**别拿页面上的评论数当验收标准。** 那个数通常比能翻到的多。第一个帖子写 323 条，按最新翻到底是 176 条，按默认顺序翻是 168 条，两份合起来去重有 201 条。要尽量全，就两种排序各翻一遍，按评论编号去重；做归类和找原话，一遍就够。

**全站搜索按热度排，会跑题。** 搜 `notion alternative`，`sort=popular` 回来的头几条全是家庭纠纷帖，只是正文里碰巧有这几个词。用默认的相关度排序，或者先定社区再搜。

**同一篇文章会被发好几遍。** 我们搜 `notion alternative`，头五条标题一样、作者是同一个人，编号各不相同。按编号去重去不掉，还要按标题和作者再合并一次，否则一个人的话会被数成五个人的。

**得分不在默认字段里。** Reddit 给的是得分，也就是赞减去踩，不是点赞数。请求里加 `view=full`，在 `ext.score` 里。负分表示显示的净得分为负；0 分也可能是赞踩相等。

**游标一小时后失效。** 中断久了，要从第一页重新翻，重新翻的页照常扣费。要翻的评论多，就留出时间一次翻完。

## 官方接口和采集平台怎么比？

2026 年 12 月 23 日读取各家页面。商用之前先看清官方条款：Reddit 的 Data API 条款写明，商业用途要另外签协议，没有它的书面许可不能商用。

| 方式 | 1,000 条帖子 | 1,000 条评论 | 要准备什么 |
| --- | --- | --- | --- |
| **DataXAPI** | 社区列表约 $0.08 | 约 $0.25 | 一把 Key，或接好的 AI 助手；$10 起充，余额不过期 |
| Reddit Data API | 页面没有公开商用价 | 同左 | 注册应用；商业用途另签协议 |
| Apify（automation-lab 的 Reddit Scraper） | 免费套餐 $1.15，高档套餐 $0.6 | 免费套餐 $0.75，高档套餐 $0.39 | Apify 账号；有结果的运行每次另收 $0.003 |
| Bright Data | 按量 $1.5 | 按量 $1.5 | Bright Data 账号 |

## DataXAPI 适合哪些活？

**适合：** 出海产品找用户的抱怨和替代品讨论、盯自己品牌和竞品被怎么说、给内容和广告找用户原话、每周定时更新一张表。盯 10 个社区，每天各取一页新帖，一个月 300 次，$0.6。

**引用别人的话：** 附上原帖链接，不要公开整理某个人的发言记录。

GummySearch 的老用户，看[它停掉 Reddit 产品以后怎么接着做](gummysearch-alternative-reddit.md)；只想看一个社区历来最火的帖子，看 [Reddit 历史最热帖怎么取](reddit-top-posts-all-time.md)；还要别的海外平台，看[海外社媒数据接口怎么选](overseas-social-media-data-api-how-to-choose.md)。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Reddit 社区帖子，$0.002 / 次
npx dataxapi call reddit.subreddits.posts.list 'id=nasa'

# Reddit 帖子评论，$0.002 / 次
npx dataxapi call reddit.posts.comments.list 'id=t3_1nnrvkr'

# Reddit 帖子搜索，$0.002 / 次
npx dataxapi call reddit.posts.search 'query=saturn rings'

# Reddit 社区帖子连取 5 页，花到上限就停，存成文件
npx dataxapi call reddit.subreddits.posts.list 'id=nasa' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`reddit.subreddits.posts.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 评论 | 发布时间 (UTC) |
| --- | --- | --- | --- |
| FB marketplace Nasa Fi… | Z… | 30 | 2026-10-11 22:55 |
| NASA Artemis and CLPS lunar miss… | t… | 1 | 2026-10-12 12:59 |
| Vintage Apollo 11 phot… | O… | 4 | 2026-10-11 22:08 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-23。

- Reddit：Data API 条款
- Apify：Reddit Scraper（automation-lab）
- Bright Data：Web Scraper 价格

## 接着看

- [GummySearch 的 Reddit 产品已关停，Reddit 研究现在用什么](gummysearch-alternative-reddit.md)
- [怎么用 API 取一个 Reddit 社区历来或今年最高分的帖子？](reddit-top-posts-all-time.md)
- [做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比](social-media-data-api-price-per-1000-posts.md)
- [海外社媒数据接口怎么选：TikTok、Instagram、YouTube、X、Reddit、LinkedIn、Facebook、Threads 一张表说清](overseas-social-media-data-api-how-to-choose.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/reddit-posts-comments-bulk/
