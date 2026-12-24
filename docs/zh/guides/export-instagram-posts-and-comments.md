# 导出一个 Instagram 账号的帖子，连评论一起

能，公开、当前打得开的账号就行，不用登录 Instagram。给一个账号名，下面的脚本把帖子和评论各存成一张表。一页 12 篇帖子 $0.002，一页评论 $0.002（最多约 15 条）：24 篇帖子加每篇一页评论，实际扣了 $0.052；100 篇帖子、每篇 3 页评论，约 $0.62。你自己的专业账号，可以用 Meta 官方接口取。

核对日期：2026-12-23。

## 三步跑起来

1. 装好 Python 3.9 以上；在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-instagram)建一把 Key。新账户免费试用最多 333 次、共 $0.10，不用绑卡，够把下面的例子跑一遍。
2. 把[文末的脚本](#完整脚本)存成 `instagram.py`。
3. 运行，把 `nasa` 换成你要的账号名（不带 @）：

```bash
export DATAXAPI_API_KEY=你的Key
python3 instagram.py nasa --posts 24 --comment-pages 1 --budget 0.10
```

第一条命令跑了约 4 分钟，因为评论是一页一页取的。要 100 篇、每篇 3 页评论，把预算也写够：

```bash
python3 instagram.py nasa --posts 100 --comment-pages 3 --budget 0.65
```

2026-12-23 实际运行（中间省略）：

```text
$ python3 instagram.py nasa --posts 24 --comment-pages 1 --budget 0.10
DgqSvVqn29N 第 1 页评论：10 条
DhQo1NFjCwr 第 1 页评论：9 条
DhOfe18DDlr 第 1 页评论：12 条
……
DgNWTVJhPJX 第 1 页评论：10 条
帖子共 24 篇，这次新增评论 270 条。这次扣费 $0.0520
```

`nasa-posts.csv`：

| 短码 | 链接 | 类型 | 发布时间 | 点赞 | 评论数 | 播放 | 文案 |
|---|---|---|---|---:|---:|---:|---|
| DgqSvVqn29N | instagram.com/p/DgqSvVqn29N/ | image | 2026-12-07T20:31:10Z | 1503316 | 7063 | | The Nancy Grace Roman Space Telescope’s first images are here! … |
| DhQo1NFjCwr | instagram.com/p/DhQo1NFjCwr/ | image | 2026-12-22T17:55:28Z | 422417 | 1948 | | Jupiter, you’re glowing! … |
| DhDfBOmjwUS | instagram.com/p/DhDfBOmjwUS/ | image | 2026-12-17T15:19:33Z | 514600 | 2629 | | Oh, Io! … |

`nasa-comments.csv`（评论者的名字这里遮掉了）：

| 帖子短码 | 评论编号 | 评论者 | 点赞 | 时间 | 评论 |
|---|---|---|---:|---|---|
| DhGd-I6Dw11 | 1812… | （遮掉） | 0 | 2026-12-23T10:54:25Z | This looks like the inside of a brain |
| DhDfBOmjwUS | 1794… | （遮掉） | 0 | 2026-12-23T03:54:36Z | I thought this was sourdough. |
| DhDfBOmjwUS | 1793… | （遮掉） | 0 | 2026-12-23T07:33:50Z | Why its pink on the surface? |

- `--budget` 是这次最多花多少美元，到了就停。没法确认扣没扣的那几次，也按最高价算进去，不会超。
- 没取完，再跑一遍同样的命令，从停下的地方接着取，取过的页不再花钱。同一天把预算设成 $0.02 试过：第一次扣 $0.0200 停下，第二次加大预算接着取，扣 $0.0320，第三次已经取完，扣 $0.0000。
- 进度记在 `nasa-progress.json`。翻页位置只保留 1 小时，隔久了再接，会提示加 `--again`：那几篇从第一页重新取，重新花钱，表里不会有重复的评论。
- 想多要几页，把 `--comment-pages` 调大再跑，会接在后面取。想重新取一份，把 `nasa-` 开头的三个文件移走。
- 没取完或一篇都没取到，命令以状态 1 退出；一篇都没取到时，原来的表不动。
- 评论从新到旧。上面第一篇有 7,063 条评论，只取 1 页就只有最新的 10 条。一页几条由 Instagram 定，最多 15 条左右，这次 24 页平均 11 条；关了评论的帖子取不到。
- 图片类帖子没有播放数，那一列是空的。

## 按真实用量算

帖子页数 = 篇数 ÷ 12；评论页数 = 篇数 × 每篇几页；每页 $0.002。

| 要导出的 | 帖子 | 评论 | 合计 |
|---|---:|---:|---:|
| 24 篇，每篇 1 页评论（这次一共 270 条） | 2 页 | 24 页 | $0.052 |
| 100 篇，每篇 3 页评论（每篇最多约 45 条） | 9 页 | 300 页 | $0.618 |
| 100 篇，不要评论 | 9 页 | 0 | $0.018 |
| 20 个账号，每个 50 篇、每篇 1 页评论 | 100 页 | 1,000 页 | $2.20 |

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`instagram.users.posts.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/instagram/users/posts/list.md) | 一个账号的帖子，一页 12 篇，`type=reel` 只要 Reels | $0.002 |
| [`instagram.posts.comments.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/instagram/posts/comments/list.md) | 一篇帖子的评论，一页最多约 15 条 | $0.002 |
| [`instagram.comments.replies.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/instagram/comments/replies/list.md) | 一条评论下的回复（脚本没用到） | $0.002 |

## 别的办法

| 办法 | 花费 | 能拿到什么 | 要准备什么、有什么限制 |
|---|---|---|---|
| Instagram 官方接口，管自己的号 | 没查到单独的收费说明 | 授权账号自己的帖子、评论和数据洞察，还能回复、隐藏评论 | 专业账号，建 Meta 应用并授权 |
| 官方的 [Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery) | 没查到单独的收费说明 | 别的专业账号的粉丝数、帖子和每条的互动数 | 同上；没有评论内容，年龄受限的账号不返回 |
| [Instaloader](https://github.com/instaloader/instaloader) | 免费，MIT 许可 | 命令行下载帖子、图片和评论 | 不少内容要用自己的账号登录；文档专门讲了碰到 429 限流怎么办 |
| Apify 的 Instagram 抓取工具 | 每月有 $5 免费额度；帖子免费档 $2.70/千条，评论免费档 $2.60/千条，付费档更低 | 帖子、评论，网页上点着跑 | Apify 账号 |
| 本篇的脚本 | 帖子约 $0.17/千条；评论按上面那次实跑，270 条花了 24 页，约 $0.18/千条 | 公开账号的帖子和评论 | 一把 Key、Python |

DataXAPI 适合要看多个别人的公开账号、定期更新，或把结果接给程序和 AI 的人。

非公开账号的内容取不到，本篇只用于公开账号。评论里有别人的用户名和发言，拿去发布或长期保存前，先看你所在地区的隐私规定。

## 完整脚本

```python
"""把一个 Instagram 账号的帖子连评论存成两张表。只用 Python 标准库（3.9 以上）。
  python3 instagram.py nasa --posts 24 --comment-pages 1 --budget 0.10
没取完就再跑一遍同样的命令，从停下的地方接着取。文件名都带账号名：
  nasa-posts.csv 帖子，nasa-comments.csv 评论，nasa-progress.json 取到哪了。要重新取一份，把这三个文件移走。"""
import argparse, csv, http.client, json, os, sys, time, urllib.error, urllib.parse, urllib.request, uuid
from pathlib import Path

arg = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
arg.add_argument("username")
arg.add_argument("--posts", type=int, default=24, help="前多少篇，每页 12 篇")
arg.add_argument("--comment-pages", type=int, default=1, help="每篇取几页评论，每页约 15 条")
arg.add_argument("--budget", type=float, default=0.10, help="这次最多花多少美元")
arg.add_argument("--again", action="store_true", help="翻页位置过期的，从第一页重新取，会重新花钱")
a = arg.parse_args()
a.username = a.username.strip().lstrip("@")
if not 0 <= a.budget <= 1000 or "/" in a.username:
    arg.error("--budget 填 0 到 1000 的数；账号名不带网址")
PRICE, SOURCE, BUDGET = 0.002, "gh-guide-instagram", a.budget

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

POSTS, COMMENTS, PROGRESS = (Path(f"{a.username}-{end}") for end in ("posts.csv", "comments.csv", "progress.json"))
START = {"pages": 0, "next": None, "end": False}  # 取了几页、下一页的位置、是不是到头了
done = json.loads(PROGRESS.read_text("utf-8")) if PROGRESS.exists() else {"posts": dict(START), "ids": [], "comments": {}}

def table(path, head, column):
    """已在表里的编号；表还没有就先写表头。"""
    if not path.exists():
        with path.open("w", newline="", encoding="utf-8-sig") as f:
            csv.writer(f).writerow(head)
    with path.open(newline="", encoding="utf-8-sig") as f:
        return {row[column].lstrip("'") for row in csv.reader(f) if len(row) > column}

def next_page(at, path, what, **params):
    """接着 at 记的位置取下一页。取到了返回这一页的条目，没取到返回 None。"""
    global fails
    got = get(path, PRICE, cursor=at["next"], **params)
    if got["code"] in ("cursor_expired", "cursor_invalid") and a.again:
        at["next"] = None
        got = get(path, PRICE, **params)
        at["pages"] = 0
    if got["code"] == "not_found":
        at["end"] = True
        return []
    if got["code"] != "ok":
        stale = got["code"] in ("cursor_expired", "cursor_invalid")
        fails += 3 if got["code"] == "over_budget" else 0 if stale else 1
        print(f"{what}：没取到（{got.get('message_zh') or got['code']}{'；加 --again 会从第一页重新取、重新花钱' if stale else ''}）")
        return None
    at["pages"], at["next"] = at["pages"] + 1, (got.get("page") or {}).get("next_cursor")
    at["end"] = not at["next"]
    return got["data"].get("items") or []

def cell(value):
    """= + - @ 开头的文字，Excel 会当公式算，前面加个单引号。"""
    return "'" + value if isinstance(value, str) and value.lstrip()[:1] in ("=", "+", "-", "@") else value

def save(path, rows):
    """这一页先写进表、落到硬盘，再记进度：中途断了，最多重取一页，不会漏。"""
    with path.open("a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(map(cell, row) for row in rows)
        f.flush()
        os.fsync(f.fileno())
    Path(f"{PROGRESS}.tmp").write_text(json.dumps(done, ensure_ascii=False), "utf-8")
    os.replace(f"{PROGRESS}.tmp", PROGRESS)

fails = 0  # 累计 3 次没取到，或预算用完，就停
while len(done["ids"]) < a.posts and not done["posts"]["end"]:
    items = next_page(done["posts"], "instagram/users/posts/list", "帖子", username=a.username)
    if items is None:
        break
    if not items and not done["ids"]:
        break  # 没有这个账号，或它没发过帖子
    have = table(POSTS, ["短码", "链接", "类型", "发布时间", "点赞", "评论数", "播放", "文案"], 0)
    done["ids"] += [p["id"] for p in items if p["id"] not in done["ids"]]
    items = [p for p in items if p["id"] not in have]
    m = [p.get("metrics") or {} for p in items]
    save(POSTS, [[p["id"], p.get("url"), p.get("type"), p.get("published_at"), n.get("likes"), n.get("comments"), n.get("views"), p.get("text")] for p, n in zip(items, m)])
if not done["ids"]:
    print(f"一篇帖子都没取到，没有写文件。{bill()}")
    sys.exit(1)

count, wanted = 0, done["ids"][:a.posts]
have = table(COMMENTS, ["帖子短码", "评论编号", "评论者", "点赞", "时间", "评论"], 1) if a.comment_pages else set()
for post in wanted:
    at = done["comments"].setdefault(post, dict(START))
    while fails < 3 and at["pages"] < a.comment_pages and not at["end"]:
        items = next_page(at, "instagram/posts/comments/list", f"{post} 第 {at['pages'] + 1} 页评论", id=post)
        if items is None:
            break
        items = [c for c in items if c["id"] not in have]
        have.update(c["id"] for c in items)
        save(COMMENTS, [[post, c["id"], (c.get("author") or {}).get("username"), (c.get("metrics") or {}).get("likes"), c.get("published_at"), c.get("text")] for c in items])
        count += len(items)
        print(f"{post} 第 {at['pages']} 页评论：{len(items)} 条", flush=True)
todo = [post for post in wanted if done["comments"][post]["pages"] < a.comment_pages and not done["comments"][post]["end"]]
short = len(done["ids"]) < a.posts and not done["posts"]["end"]
print(f"帖子共 {len(done['ids'])} 篇，这次新增评论 {count} 条。{bill()}")
if short or todo:
    print(f"没取完：{'帖子还不够 ' + str(a.posts) + ' 篇，' if short else ''}{len(todo)} 篇的评论没取够。再跑一遍同样的命令会接着取，翻页位置只保留 1 小时")
sys.exit(1 if short or todo else 0)
```

## 出处

2026-12-23 读取：[Business Discovery 文档](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery)（2026-08-12 更新）、[Instaloader 仓库](https://github.com/instaloader/instaloader)和[限流说明](https://instaloader.github.io/troubleshooting.html)、Apify 的 [Instagram Scraper](https://apify.com/apify/instagram-scraper) 和 [Comment Scraper](https://apify.com/apify/instagram-comment-scraper) 价格。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [Instagram 数据的 5 种采集办法](https://dataxapi.com/zh/answers/how-to-collect-instagram-data/?ref=gh-guide-instagram) · [Instagram 全部接口](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/instagram.md)

DataXAPI 团队
