# 如何获取视频号视频评论

用 2 个接口：微信视频号作品详情 → 微信视频号作品评论。下面的示例一共 4 次调用，合计 $0.08；失败的调用不收费。

拿到一条视频号作品下面的评论，一页一页往下翻：正文、评论者昵称、点赞数、发布时间、IP 属地，再加上这条作品自己的点赞、评论、转发、收藏数。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按作品编号、搜索结果的 export/ 编号或分享链接取一条视频号作品：文案、作者、发布时间、点赞、评论、转发、收藏数等 | [`wechat_channels.videos.get`](../apis/wechat_channels/videos/get.md) | $0.02 / 次 |
| 按作品编号取一页视频号作品的一级评论：正文、评论者、点赞数、发布时间、IP 属地 | [`wechat_channels.videos.comments.list`](../apis/wechat_channels/videos/comments/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一步一步做

### 第 1 步：微信视频号作品详情

按作品编号（一串数字，作品列表里的 `id`，比如账号的作品或它某个合集里的视频）取这条作品。`metrics.comments` 是评论数，能大致估出要翻几页；下一步用同一个编号。（[微信视频号作品详情](../apis/wechat_channels/videos/get.md)，$0.02 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.wechat_channels.videos.get(id="14559898883113486609")
print(result["data"]["item"])
```

### 第 2 步：微信视频号作品评论

按作品编号取评论。翻下一页时把 `page.next_cursor` 作为 `cursor` 传进去，直到 `page.has_more` 为 false。（[微信视频号作品评论](../apis/wechat_channels/videos/comments/list.md)，$0.02 / 一次）

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.wechat_channels.videos.comments.list(id="14559898883113486609")
print(result["data"]["items"])
```

## 示例花多少钱

取一次作品详情，再翻三页评论

| 接口 | 调用次数 | 单价 | 小计 |
| --- | --- | --- | --- |
| [微信视频号作品详情](../apis/wechat_channels/videos/get.md) | 1 | $0.02 | $0.02 |
| [微信视频号作品评论](../apis/wechat_channels/videos/comments/list.md) | 3 | $0.02 | $0.06 |
| 合计 | 4 |  | $0.08 |

价格是生成本页时的现行价格。失败的调用不收费。

## 要知道的

- 要连回复一起导成表格，用我们开源的命令行工具 [wechat-channels-video-comments](https://github.com/data-x-api/wechat-channels-video-comments)：装了 uv 就能用，`uvx wechat-channels-video-comments 分享链接`，评论和回复存成 CSV，先报价再取。分享链接在微信里点视频的分享，选“复制链接”就有。
- 每页约 24 条，最多 30 条；游标一小时内有效。
- 只返回一级评论，也不带每条的回复数。评论者有昵称和头像，没有账号名；`author.id` 是平台给评论区生成的匿名编号，对应不到账号。
- 作品详情里没有播放数，也没有链接。微信显示成“10万+”的数会返回 100002，并在 `approximate` 里标成下限。
- 评论平台给不出这条作品时（当天发的作品可能这样），按出错返回，可以重试一次，不计费。

## 不写代码，用命令行

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信视频号作品详情，$0.02 / 次
npx dataxapi call wechat_channels.videos.get 'id=14559898883113486609'

# 微信视频号作品评论，$0.02 / 次
npx dataxapi call wechat_channels.videos.comments.list 'id=14559898883113486609'

# 微信视频号作品评论连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat_channels.videos.comments.list 'id=14559898883113486609' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat_channels.videos.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | 1月1日，星期三。今天是2025年的第一天。曙光初照，晨曦辉映。… |
| 作者 | 人… |
| 赞 | 42,702 |
| 评论 | 140 |
| 分享 | 576,642 |
| 发布时间 (UTC) | 2024-12-31 20:00 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

可以这样说：

> 用 DataXAPI 取视频号作品 14559898883113486609 下面前三页评论，告诉我大家最常抱怨什么。

## 接着看

- [微信视频号评论可以导出吗](../answers/export-wechat-channels-comments.md)
- [视频号数据怎么采集？视频号助手、搜一搜、数据接口怎么选](../answers/how-to-collect-wechat-channels-data.md)
- [视频号数据怎么获取？](../answers/how-to-get-wechat-channels-data.md)
- [视频号账号全部作品怎么导出](../answers/export-wechat-channels-account-videos.md)
- [社媒数据接口常见问题：按平台说清能取什么、不能取什么](../answers/social-media-data-api-faq.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/guides/wechat-channels-video-comments/
