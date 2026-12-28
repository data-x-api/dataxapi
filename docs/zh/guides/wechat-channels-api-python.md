# 视频号有 API 吗？用 Python 取账号作品和评论

微信没有给开发者读别人视频号作品和评论的接口；要用程序读，用第三方数据接口。下面用 DataXAPI 的 Python SDK 演示，按第一步的接口单价，试用金够调 1 次。用 3 个接口：微信视频号账号搜索 → 微信视频号用户作品 → 微信视频号作品评论。下面的示例一共 8 次调用，合计 $0.2；失败的调用不收费。

按名称找到视频号，取它最近两页作品，再取前 5 条的评论，写进一张 CSV：作品文案、点赞数、评论正文、评论点赞数、时间。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按名称找视频号账号：名称要一字不差，同名的都返回 | [`wechat_channels.users.search`](../apis/wechat_channels/users/search.md) | $0.06 / 次 |
| 按视频号账号编号取一页它发布的视频，从新到旧：文案、发布时间、点赞、评论、转发、收藏数、视频时长 | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 / 次 |
| 按作品编号取一页视频号作品的一级评论：正文、评论者、点赞数、发布时间、IP 属地 | [`wechat_channels.videos.comments.list`](../apis/wechat_channels/videos/comments/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：微信视频号账号搜索

按名称找视频号，名称要一字不差；`id` 是 v2_ 开头、@finder 结尾的账号编号。（[微信视频号账号搜索](../apis/wechat_channels/users/search.md)，$0.06 / 一次）

### 第 2 步：微信视频号用户作品

把账号编号放进 `id`，取一页作品，从新到旧；下一页用 `page.next_cursor`。每条的 `id` 是作品编号。（[微信视频号用户作品](../apis/wechat_channels/users/videos/list.md)，$0.02 / 一次）

### 第 3 步：微信视频号作品评论

把作品编号放进 `id`，取一页一级评论，带 IP 属地。（[微信视频号作品评论](../apis/wechat_channels/videos/comments/list.md)，$0.02 / 一次）

## 示例花多少钱

找号一次，两页作品，再取 5 条作品各一页评论

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [微信视频号账号搜索](../apis/wechat_channels/users/search.md) | 1 | $0.06 | $0.06 |
| [微信视频号用户作品](../apis/wechat_channels/users/videos/list.md) | 2 | $0.02 | $0.04 |
| [微信视频号作品评论](../apis/wechat_channels/videos/comments/list.md) | 5 | $0.02 | $0.1 |
| 合计 | 8 |  | $0.2 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 手里只有作品分享链接时，用 `wechat_channels.videos.get` 传链接，返回的 `author.id` 就是账号编号。
- 不用微信号，也不用扫码。
- 微信官方的视频号助手 API 只管授权给你的号，只有直播、橱窗商品、留资和带货数据，没有作品列表、点赞评论和搜索（[接口列表](https://developers.weixin.qq.com/doc/channels/api/channels)，2026-12-02 核对）。
- 不写代码也行：把 DataXAPI 接进 Claude 或 ChatGPT，用文末“让 AI 替你做”里的那句话。

## 完整脚本

上面这件事写成一个能直接跑的脚本：Python，用 SDK，Key 从 DATAXAPI_API_KEY 读。它写出一个 CSV 文件，最后打印调了几次、取到几条、扣了多少。

```python
# pip install dataxapi
# export DATAXAPI_API_KEY=dx_...   (your key)
import csv
from decimal import Decimal
from dataxapi import DataXAPI

dx = DataXAPI()
calls, fetched, charged = 0, 0, Decimal("0")

def run(capability, params):
    """One call; counts it and what it was charged."""
    global calls, charged
    result = dx.call(capability, params)
    calls += 1
    charged += Decimal(str(result["meta"]["billing"]["amount"]))
    return result

def safe(value):
    """Text a spreadsheet would run as a formula gets a ' in front and shows as text."""
    return "'" + value if isinstance(value, str) and value.lstrip()[:1] in ("=", "+", "-", "@") else value

NAME = "央视新闻"
PAGES, VIDEOS = 2, 5

# 1. The account ID (v2_...@finder) for the exact name.
account = run("wechat_channels.users.search", {"query": NAME})["data"]["items"][0]["id"]

# 2. Its videos, newest first, page after page.
videos, cursor = [], None
for _ in range(PAGES):
    page = run("wechat_channels.users.videos.list", {"id": account, **({"cursor": cursor} if cursor else {})})
    videos += page["data"]["items"]
    cursor = page["page"]["next_cursor"]
    if not page["page"]["has_more"]:
        break

# 3. A page of comments under the first few.
rows = []
for video in videos[:VIDEOS]:
    for comment in run("wechat_channels.videos.comments.list", {"id": video["id"]})["data"]["items"]:
        rows.append([video.get("text"), video["metrics"].get("likes"), comment.get("text"), comment["metrics"].get("likes"), comment.get("published_at")])

fetched = len(rows)
with open("channels-comments.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["caption", "video_likes", "comment", "comment_likes", "published_at"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信视频号账号搜索，$0.06 / 次
npx dataxapi call wechat_channels.users.search 'query=央视新闻'

# 微信视频号用户作品，$0.02 / 次
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

# 微信视频号作品评论，$0.02 / 次
npx dataxapi call wechat_channels.videos.comments.list 'id=14559898883113486609'

# 微信视频号用户作品连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_channels.users.videos.list` 在 2026-10-17 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 《时空回响：云上的印加帝国》第8集·卡哈马卡的陷阱 仅仅一百六十… | 上… | 4 | 0 | 8 | 2026-10-17 04:01 |
| 《时空回响：云上的印加帝国》第7集·兄弟相残 瓦斯卡尔与阿塔瓦尔… | 上… | 17 | 0 | 20 | 2026-10-16 03:57 |
| 《时空回响：云上的印加帝国》第6集·神的惩罚 预言中长胡须的白人… | 上… | 20 | 0 | 22 | 2026-10-15 03:54 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 找到“央视新闻”视频号，取最近 20 条作品的文案和点赞数，再把点赞最多的 5 条的评论整理成一张表。

## 接着看

- [微信视频号评论可以导出吗](../answers/export-wechat-channels-comments.md)
- [视频号数据怎么采集？视频号助手、搜一搜、数据接口怎么选](../answers/how-to-collect-wechat-channels-data.md)
- [视频号账号全部作品怎么导出](../answers/export-wechat-channels-account-videos.md)
- [公众号关联的视频号怎么查？同一家的公众号和视频号一起盯](../answers/wechat-official-account-linked-channels.md)
- [视频号数据怎么导出](../answers/export-wechat-channels-data.md)
- 教程：[查一个视频号的直播回放：标题、时长、点赞和转发，导出成表](../guides/wechat-channels-live-replays.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/wechat-channels-api-python/
