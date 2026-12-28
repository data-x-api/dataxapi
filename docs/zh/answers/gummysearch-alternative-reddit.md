# GummySearch 的 Reddit 产品已关停，Reddit 研究现在用什么

GummySearch 的 Reddit 产品已在 2025-11-30 关停，终身版用户的最后使用期限是 2026-11-30（据其官网，2026-12-02 核对）。要接着做，可以用 DataXAPI 读 Reddit 的公开帖子和评论，让你自己的 AI 来分析，一次 $0.002 起。DataXAPI 有十几个Reddit接口，一次 $0.0008 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页 Reddit 帖子，可按相关、最新或最高分排，可限定发布时间 | [`reddit.posts.search`](../apis/reddit/posts/search.md) | $0.002 / 次 |
| 按社区名取一页该 Reddit 社区的帖子，可按热门、最新或最高分排 | [`reddit.subreddits.posts.list`](../apis/reddit/subreddits/posts/list.md) | $0.002 / 次 |
| 按帖子编号或链接取一页 Reddit 评论：正文、评论者、得分、回复数、发布时间，含前几层回复 | [`reddit.posts.comments.list`](../apis/reddit/posts/comments/list.md) | $0.002 / 次 |
| 按社区名取 Reddit 社区的资料：简介、成员数、最近一周的活跃用户数和发帖评论数、创建时间 | [`reddit.subreddits.get`](../apis/reddit/subreddits/get.md) | $0.002 / 次 |
| 取 Reddit 当天的趋势搜索词，按平台给出的先后排名次 | [`reddit.trends.list`](../apis/reddit/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 它为什么关

它的创始人说，GummySearch 依赖 Reddit 的数据 API，谈过商业授权但没谈成，于是选择关停，不在没有授权的情况下继续。这是 GummySearch 对自己情况的说法。

DataXAPI 读的是公开可见的内容。

## 每件事用哪个接口

你拿到的是帖子和评论，由你自己的 AI 归类。

| 要做的 | 接口 | 每页 |
| --- | --- | --- |
| 按话题搜帖子，可按时间和得分 | `reddit.posts.search` | 约 7 条，最多 25 条 |
| 读一个社区的帖子 | `reddit.subreddits.posts.list` | 约 25 条 |
| 读帖子的评论 | `reddit.posts.comments.list` | 约 8 条，最多 200 条 |
| 看社区大小：成员数；加 `view=full` 有最近一周活跃用户 | `reddit.subreddits.get` | 1 个 |
| 看当天的趋势词 | `reddit.trends.list` | 约 6 个 |

## 一轮多少钱

都是每次 $0.002：10 个社区各 2 页、20 次搜索、50 个帖子的评论，共 90 次调用，$0.18。可以这样问 AI：“读 r/skincare 和这些搜索结果里关于防晒的讨论，列出大家的抱怨、出现次数和一句原话。”失败不收费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Reddit 帖子搜索，$0.002 / 次
npx dataxapi call reddit.posts.search 'query=saturn rings'

# Reddit 社区帖子，$0.002 / 次
npx dataxapi call reddit.subreddits.posts.list 'id=nasa'

# Reddit 帖子评论，$0.002 / 次
npx dataxapi call reddit.posts.comments.list 'id=t3_1nnrvkr'

# Reddit 帖子搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call reddit.posts.search 'query=saturn rings' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`reddit.posts.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 评论 | 发布时间 (UTC) |
| --- | --- | --- | --- |
| The James Webb telescope recentl… | T… | 213 | 2024-11-22 01:25 |
| The James Webb Telescope discove… | P… | 1,291 | 2022-07-08 18:30 |
| Do we live inside a massive blac… | T… | 71 | 2026-10-08 11:10 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-02。

- GummySearch 的关停说明
- GummySearch：已停止经营

## 接着看

- [Reddit 的帖子和评论怎么批量抓取：不写代码的做法、脚本和价格](reddit-posts-comments-bulk.md)
- [怎么用 API 取一个 Reddit 社区历来或今年最高分的帖子？](reddit-top-posts-all-time.md)
- [做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比](social-media-data-api-price-per-1000-posts.md)
- [海外社媒数据接口怎么选：TikTok、Instagram、YouTube、X、Reddit、LinkedIn、Facebook、Threads 一张表说清](overseas-social-media-data-api-how-to-choose.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/gummysearch-alternative-reddit/
