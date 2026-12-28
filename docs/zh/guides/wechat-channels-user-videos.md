# 如何获取视频号账号的全部作品

用 1 个接口：微信视频号用户作品。下面的示例一共 2 次调用，合计 $0.04；失败的调用不收费。

拿到一个视频号账号发过的作品，从新到旧，一页一页往前翻：每条作品的编号、文案、发布时间，以及点赞、评论、转发、收藏数。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频号账号编号取一页它发布的视频，从新到旧：文案、发布时间、点赞、评论、转发、收藏数、视频时长 | [`wechat_channels.users.videos.list`](../apis/wechat_channels/users/videos/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：微信视频号用户作品

按账号编号（以 `@finder` 结尾的那串）取作品列表。每条的 `id` 是作品编号，取作品详情和评论时要用；`metrics` 里是互动数。翻下一页时把 `page.next_cursor` 作为 `cursor` 传进去，直到 `page.has_more` 为 false。（[微信视频号用户作品](../apis/wechat_channels/users/videos/list.md)，$0.02 / 一次）

## 示例花多少钱

一个账号的两页作品

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [微信视频号用户作品](../apis/wechat_channels/users/videos/list.md) | 2 | $0.02 | $0.04 |
| 合计 | 2 |  | $0.04 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 只知道视频号的名字时，先查编号：用 `wechat_channels.users.search`，`query` 填一字不差的名字。同名的账号都会返回，带简介、头像和是否认证，加 `view=full` 还有认证信息，用来认出是哪一个；它的 `id`（以 `@finder` 结尾）就是上面要填的 `id`。编号记下来，下次不用再查。
- `page.next_cursor` 一小时内有效，要接着翻就在这之内用。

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

ACCOUNT = "v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder"
PAGES = 2

# The account's videos, newest first, page after page.
rows, cursor = [], None
for _ in range(PAGES):
    page = run("wechat_channels.users.videos.list", {"id": ACCOUNT, **({"cursor": cursor} if cursor else {})})
    for video in page["data"]["items"]:
        counts = video.get("metrics", {})
        rows.append([video["id"], video.get("published_at"), counts.get("likes"), counts.get("comments"), counts.get("shares"), counts.get("favorites"), video.get("text")])
    cursor = page["page"]["next_cursor"]
    if not page["page"]["has_more"]:
        break

fetched = len(rows)
with open("channels-videos.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["id", "published_at", "likes", "comments", "shares", "favorites", "text"], *(map(safe, row) for row in rows)])

print(f"calls: {calls}, items: {fetched}, charged: ${charged}")
```

2026-10-29 真实跑过一次：调用 2 次，写出 30 行，扣费 $0.04。失败的调用不收费。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信视频号用户作品，$0.02 / 次
npx dataxapi call wechat_channels.users.videos.list 'id=v2_060000231003b20faec8c5e5811dc3ddce02ec30b0772029a703e1b9f446ba147658bbcfab81@finder'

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

> 用 DataXAPI 取这个视频号账号最近的作品，每条带点赞和评论数，整理成一张表。

## 接着看

- [视频号账号全部作品怎么导出](../answers/export-wechat-channels-account-videos.md)
- [微信视频号评论可以导出吗](../answers/export-wechat-channels-comments.md)
- [公众号关联的视频号怎么查？同一家的公众号和视频号一起盯](../answers/wechat-official-account-linked-channels.md)
- [视频号数据怎么导出](../answers/export-wechat-channels-data.md)
- [视频号数据怎么采集？视频号助手、搜一搜、数据接口怎么选](../answers/how-to-collect-wechat-channels-data.md)
- 教程：[查一个视频号的直播回放：标题、时长、点赞和转发，导出成表](../guides/wechat-channels-live-replays.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/wechat-channels-user-videos/
