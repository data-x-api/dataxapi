# 导出一个 Instagram 账号的帖子，连评论一起

能，公开账号都行，不用登录 Instagram。给一个账号名，下面的脚本把帖子存成 `posts.csv`、评论存成 `comments.csv`。一页 12 篇帖子 $0.002，一页约 15 条评论 $0.002：24 篇帖子加每篇一页评论，实际扣了 $0.052；100 篇帖子、每篇 3 页评论，约 $0.62。如果是你自己的专业账号，用 Meta 官方接口免费取。

核对日期：2026-12-23。

## 三步跑起来

1. 装好 Python 3.9 以上；在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-guide-instagram)建一把 Key。新账户免费试用最多 333 次、共 $0.10，不用绑卡，够把下面的例子跑一遍。
2. 把[文末的脚本](#完整脚本)存成 `instagram.py`。
3. 运行，把 `nasa` 换成你要的账号名（不带 @）：

```bash
export DATAXAPI_API_KEY=你的Key
python3 instagram.py nasa --posts 24 --comment-pages 1 --budget 0.10
```

2026-12-23 实际运行：

```text
$ python3 instagram.py nasa --posts 24 --comment-pages 1 --budget 0.10
24 篇帖子、273 条评论，0 篇的评论没取到（再跑一遍会补），扣费 $0.0520
```

`posts.csv`：

| 短码 | 链接 | 类型 | 发布时间 | 点赞 | 评论数 | 播放 | 文案 |
|---|---|---|---|---:|---:|---:|---|
| DgqSvVqn29N | instagram.com/p/DgqSvVqn29N/ | image | 2026-12-07T20:31:10Z | 1502986 | 7061 | | The Nancy Grace Roman Space Telescope’s first images are here! … |
| DhQo1NFjCwr | instagram.com/p/DhQo1NFjCwr/ | image | 2026-12-22T17:55:28Z | 408522 | 1895 | | Jupiter, you’re glowing! … |
| DhDfBOmjwUS | instagram.com/p/DhDfBOmjwUS/ | image | 2026-12-17T15:19:33Z | 513515 | 2626 | | Oh, Io! … |

`comments.csv`（评论者的名字这里遮掉了）：

| 帖子短码 | 评论编号 | 评论者 | 点赞 | 时间 | 评论 |
|---|---|---|---:|---|---|
| DhGd-I6Dw11 | 1812… | （遮掉） | 0 | 2026-12-23T10:54:25Z | This looks like the inside of a brain |
| DhDfBOmjwUS | 1794… | （遮掉） | 0 | 2026-12-23T03:54:36Z | I thought this was sourdough. |
| DhDfBOmjwUS | 1793… | （遮掉） | 0 | 2026-12-23T07:33:50Z | Why its pink on the surface? |

- `--budget` 是这次最多花多少美元，到了就停。
- 断了就再跑一遍同样的命令：取过评论的帖子会跳过，评论部分不重复花钱。要重新取，删掉 `done.txt` 和 `comments.csv`。
- 评论从新到旧。上面第一篇有 7,061 条评论，只取 1 页就只有最新的十几条；要更多就把 `--comment-pages` 调大。
- 图片类帖子没有播放数，那一列是空的。

## 按真实用量算

帖子页数 = 篇数 ÷ 12；评论页数 = 篇数 × 每篇几页；每页 $0.002。

| 要导出的 | 帖子 | 评论 | 合计 |
|---|---:|---:|---:|
| 24 篇，每篇 1 页评论（约 15 条） | 2 页 | 24 页 | $0.052 |
| 100 篇，每篇 3 页评论（约 45 条） | 9 页 | 300 页 | $0.618 |
| 100 篇，不要评论 | 9 页 | 0 | $0.018 |
| 20 个账号，每个 50 篇、每篇 1 页评论 | 100 页 | 1,000 页 | $2.20 |

| 接口 | 做什么 | 一次 |
|---|---|---|
| [`instagram.users.posts.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/instagram/users/posts/list.md) | 一个账号的帖子，一页 12 篇，`type=reel` 只要 Reels | $0.002 |
| [`instagram.posts.comments.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/instagram/posts/comments/list.md) | 一篇帖子的评论，一页约 15 条 | $0.002 |
| [`instagram.comments.replies.list`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/instagram/comments/replies/list.md) | 一条评论下的回复（脚本没用到） | $0.002 |

## 别的办法，分别适合谁

| 办法 | 花费 | 能拿到什么 | 适合 |
|---|---|---|---|
| Instagram 官方接口，管自己的号 | 免费 | 授权账号自己的帖子、评论和数据洞察，还能回复、隐藏评论；账号要是专业账号，要建 Meta 应用 | 自己的号、客户授权给你的号 |
| 官方的 [Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery) | 免费 | 别的专业账号的粉丝数、帖子和每条的互动数；没有评论内容，年龄受限的账号不返回 | 只要竞品的数字，不要评论 |
| [Instaloader](https://github.com/instaloader/instaloader) | 免费，MIT 许可 | 命令行下载帖子、图片和评论；文档专门讲了碰到 429 限流怎么办，不少内容要用自己的账号登录 | 量小、偶尔用、能接受用自己的账号 |
| Apify 的 Instagram 抓取工具 | 每月有 $5 免费额度；帖子免费档 $2.70/千条，评论免费档 $2.60/千条，付费档更低 | 帖子、评论，网页上点着跑 | 已经在用 Apify，一次性导一批 |
| 本篇的脚本 | 帖子约 $0.17/千条，评论约 $0.14/千条 | 任意公开账号的帖子和评论 | 多个账号、定期更新、接给程序或 AI |

非公开账号的内容取不到，本篇只用于公开账号。评论里有别人的用户名和发言，拿去发布或长期保存前，先看你所在地区的隐私规定。

## 完整脚本

```python
"""把一个 Instagram 公开账号的帖子连评论存成两张表：posts.csv、comments.csv。只用 Python 标准库（3.9 以上）。
  python3 instagram.py nasa --posts 24 --comment-pages 1 --budget 0.10
断了再跑一遍同样的命令：取过评论的帖子跳过，不重复花钱。"""
import argparse, csv, json, os, time, urllib.error, urllib.parse, urllib.request, uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

arg = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
arg.add_argument("username")
arg.add_argument("--posts", type=int, default=24, help="最近多少篇，每页 12 篇")
arg.add_argument("--comment-pages", type=int, default=1, help="每篇取几页评论，每页约 15 条")
arg.add_argument("--budget", type=float, default=0.10, help="这次最多花多少美元")
a = arg.parse_args()
PRICE, spent = 0.002, 0.0

def get(path, **params):
    global spent
    if spent + PRICE > a.budget + 1e-9:
        return None
    spent += PRICE  # 先占住预算，没扣成再退回
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    head = {"Authorization": "Bearer " + os.environ["DATAXAPI_API_KEY"], "X-Max-Price": str(PRICE),
            "Idempotency-Key": str(uuid.uuid4()), "X-Source": "gh-guide-instagram"}  # 重发不会重复扣费
    for wait in (3, 10, None):
        try:
            req = urllib.request.Request(f"https://api.dataxapi.com/v1/instagram/{path}?{query}", headers=head)
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            error = json.loads(e.read() or b"{}")
            spent += float(error.get("amount") or 0)
            if error.get("retry") in ("no", "after_fix") or wait is None:
                break
        except OSError:
            if wait is None:
                break
        time.sleep(wait)
    spent -= PRICE
    return None

def comments(post):
    rows, cursor = [], None
    for _ in range(a.comment_pages):
        got = get("posts/comments/list", id=post["id"], cursor=cursor)
        if not got:
            return post, rows, False
        rows += got["data"]["items"]
        if not (cursor := got["page"]["next_cursor"]):
            break
    return post, rows, True

posts, cursor = [], None
while len(posts) < a.posts:
    got = get("users/posts/list", username=a.username, cursor=cursor)
    if not got:
        break
    posts += got["data"]["items"]
    if not (cursor := got["page"]["next_cursor"]):
        break
posts = posts[:a.posts]
with open("posts.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["短码", "链接", "类型", "发布时间", "点赞", "评论数", "播放", "文案"])
    for p in posts:
        m = p["metrics"]
        w.writerow([p["id"], p["url"], p["type"], p["published_at"], m.get("likes"), m.get("comments"), m.get("views"), p["text"]])

done_file, out = Path("done.txt"), Path("comments.csv")
done = set(done_file.read_text().split()) if done_file.exists() else set()
new, count, missed = not out.exists(), 0, 0
with out.open("a", newline="", encoding="utf-8-sig" if new else "utf-8") as f, ThreadPoolExecutor(4) as pool:
    w = csv.writer(f)
    if new:
        w.writerow(["帖子短码", "评论编号", "评论者", "点赞", "时间", "评论"])
    for post, rows, ok in pool.map(comments, [p for p in posts if p["id"] not in done]):
        if not ok:
            missed += 1
            continue
        w.writerows([post["id"], c["id"], c["author"]["username"], c["metrics"].get("likes"), c["published_at"], c["text"]] for c in rows)
        count += len(rows)
        with done_file.open("a") as d:
            d.write(post["id"] + "\n")
print(f"{len(posts)} 篇帖子、{count} 条评论，{missed} 篇的评论没取到（再跑一遍会补），扣费 ${spent:.4f}")
```

## 出处

2026-12-23 读取：[Business Discovery 文档](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery)（2026-08-12 更新）、[Instaloader 仓库](https://github.com/instaloader/instaloader)和[限流说明](https://instaloader.github.io/troubleshooting.html)、Apify 的 [Instagram Scraper](https://apify.com/apify/instagram-scraper) 和 [Comment Scraper](https://apify.com/apify/instagram-comment-scraper) 价格。

更多：[按任务找教程](README.md) · [Instagram 数据的 5 种采集办法](https://dataxapi.com/zh/answers/how-to-collect-instagram-data/?ref=gh-guide-instagram) · [Instagram 全部接口](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis/instagram.md)

DataXAPI 团队
