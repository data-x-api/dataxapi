# 抖音 sec_uid 怎么转 uid，uid 怎么转回 sec_uid

1 次调用就能转：把 sec_uid 填进 douyin.users.get 的 id，加 view=full，返回的 ext.uid 就是数字 uid，每次 $0.002。手里是主页链接，填到 url 也行。从 uid 转回来要 2 次调用，而且 douyin.users.history 要有这个账号的数据。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按账号编号或主页链接取抖音用户资料：显示名、抖音号、简介、粉丝数、关注数、作品数、获赞总数、是否认证 | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 / 次 |
| 按抖音账号的数字编号取最近 7 天或 30 天的变化（巨量算数）：净增粉丝、新增点赞、评论、分享和发布数等 | [`douyin.users.history`](../apis/douyin/users/history.md) | $0.002 / 次 |
| 按抖音账号的数字编号取巨量算数给的达人核心指标：最近一周和最近一个月平均每天新增的点赞、分享、评论数和平台口径的涨粉数等 | [`douyin.index.creators.metrics`](../apis/douyin/index/creators/metrics.md) | $0.002 / 次 |
| 按搜索词取一页抖音账号：账号编号、显示名、头像、粉丝数、作品数、获赞总数 | [`douyin.users.search`](../apis/douyin/users/search.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 从 sec_uid 到 uid

调 `https://api.dataxapi.com/v1/douyin/users/get`，`id` 填 `sec_uid`，再加 `view=full`。uid 在 `data.item.ext.uid`（要加 `view=full`，不加就没有 `ext`）。别把 `username` 当成它：那是抖音号，也常常是一串数字。

## 从 uid 转回 sec_uid

用 uid 调 `douyin.users.history`（`id` 填 uid），返回里的 `url` 是账号主页链接。把它填进 `douyin.users.get` 的 `url`，`data.item.id` 就是 `sec_uid`。一次 $0.002，一次 $0.002，共 $0.004。实测三万粉丝以上的账号取得到。

## 哪个接口要哪一种

这是同一个账号的两种编号，填错了接口会拒绝。

| 编号 | 样子 | 哪些接口要它 |
| --- | --- | --- |
| `sec_uid` | `MS4w` 开头的一长串 | `douyin.users.get`、`douyin.users.videos.list` 的 `id`。按名字找用 `douyin.users.search`，结果里就是它 |
| `uid` | 一串数字 | `douyin.users.history`、`douyin.index.creators.metrics` 的 `id` |

## 批量算一下

200 个账号取 uid 是 200 次，每次 $0.002，$0.4。再取它们最近 7 天的数据，加 200 次，每次 $0.002，$0.4，共 $0.8。失败不收费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音用户资料，$0.002 / 次
npx dataxapi call douyin.users.get 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# 抖音达人互动与粉丝趋势，$0.002 / 次
npx dataxapi call douyin.users.history 'id=66598046050'

# 抖音巨量算数达人核心指标，$0.002 / 次
npx dataxapi call douyin.index.creators.metrics 'id=66598046050'
```

## 返回长什么样

`douyin.users.get` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 名称 | 衡… |
| 粉丝 | 4,022 |
| 作品 | 1,094 |
| 关注 | 115 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么用 AI 给账号做诊断和复盘](ai-account-audit-and-review.md)
- [怎么查一个抖音号有没有商品橱窗、能不能直播带货、是不是蓝 V？](douyin-account-showcase-live-selling.md)
- [抖音接口怎么选：搜索、账号、评论各用哪个](which-douyin-api-to-use.md)
- [抖音评论区的人都在哪个省？评论 IP 属地批量导出和统计](douyin-comment-ip-location-stats.md)
- [怎么每天自动看抖音同行发了什么：新视频、涨得快的那条，推到飞书](douyin-competitor-monitor-daily.md)
- 各平台一张表：[热榜和关键词指数接口：抖音、微博、知乎、B 站、小红书、快手、X 的热搜，加巨量算数和微信指数](../data-types/trends.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-sec-uid-to-uid/
