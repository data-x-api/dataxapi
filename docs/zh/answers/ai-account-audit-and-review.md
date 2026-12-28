# 怎么用 AI 给账号做诊断和复盘

1 个抖音账号复盘一次约 $0.026：douyin.users.get 取资料，douyin.users.videos.list 取最新约 20 条视频，douyin.users.history 取 7 天或 30 天的变化，douyin.videos.metrics 取 10 条的播放数。小红书用 xiaohongshu.users.notes.list，一页 $0.02。数字由接口给，AI 来读，你来核对它的判断。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按账号编号或主页链接取抖音用户资料：显示名、抖音号、简介、粉丝数、关注数、作品数、获赞总数、是否认证 | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 / 次 |
| 按账号编号取一页这个抖音账号发布的视频，从新到旧：文案、互动数、发布时间 | [`douyin.users.videos.list`](../apis/douyin/users/videos/list.md) | $0.002 / 次 |
| 按抖音账号的数字编号取最近 7 天或 30 天的变化（巨量算数）：净增粉丝、新增点赞、评论、分享和发布数等 | [`douyin.users.history`](../apis/douyin/users/history.md) | $0.002 / 次 |
| 按视频编号取一条抖音视频此刻的数字：播放数、点赞数 | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 / 次 |
| 按用户编号或主页链接取一页该账号发布的小红书笔记：标题、正文、互动数、图片、是否置顶 | [`xiaohongshu.users.notes.list`](../apis/xiaohongshu/users/notes/list.md) | $0.02 / 次 |
| 按用户编号或主页链接取小红书账号资料：昵称、小红书号、简介、粉丝数、关注数、笔记数、是否认证等 | [`xiaohongshu.users.get`](../apis/xiaohongshu/users/get.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每个接口给什么

收 `url` 的接口，链接原样贴就行：下面的抖音、小红书接口都收，`douyin.users.history` 除外。

| 接口 | 给什么 | 每次 |
| --- | --- | --- |
| `douyin.users.get` | 粉丝、关注、作品数。加 `view=full` 多 `ext.likes` 和 `ext.uid` | $0.002 |
| `douyin.users.videos.list` | 每页约 20 条，从新到旧：文案、时间、点赞、评论、分享、收藏。没有播放数 | $0.002 |
| `douyin.videos.metrics` | 一条视频此刻的播放数和点赞数 | $0.002 |
| `douyin.users.history` | 7 天或 30 天（`window`）：新增数 `gained`、和上一周期比的变化 `change`、现在的总数 `totals`。是一个周期的合计，不是逐日 | $0.002 |
| `xiaohongshu.users.get` | 粉丝、关注、笔记数。加 `view=full` 多 `ext.likes` 和 `ext.favorites` | $0.02 |
| `xiaohongshu.users.notes.list` | 每页约 20 篇：标题、正文前 100 字、点赞、收藏、评论、分享、是否置顶。没有阅读数 | $0.02 |

## 账号历史要注意什么

它要账号的数字编号，就是 `douyin.users.get` 加 `view=full` 返回的 `ext.uid`，不是抖音号，虽然抖音号也常常是一串数字。实测三万粉丝以上的账号取得到。

`ids` 一次不超过 5 个账号，每次 $0.002，正好放你的号和 4 个同行。一批失败时，逐个查能找出是哪一个。

## 怎么跟 AI 说

接好 DataXAPI 后这样说：“复盘这个抖音号。取资料、30 天的变化、最新一页视频和最新 10 条的播放数。做一张表：日期、文案、播放、点赞、评论、分享、收藏。然后告诉我哪些视频高于这个号的中位数、它们有什么共同点，发布量和涨粉比上一周期是涨是跌。只用这些数字，缺什么就说缺什么。”

不让 AI 写调用：`dataxapi run account-audit platform=douyin account=账号编号 --out audit.csv`，写出一张表，每条视频一行，带账号自己的数字。2 次调用，$0.004，`account` 是 `MS4w` 开头的编号。小红书传 24 位的用户编号，2 次调用 $0.04。

| 看到 | 可能说明（我们的建议，不是定论） |
| --- | --- |
| `change.followers` 和 `change.posts` 都在跌 | 可以先看是不是发得少了 |
| `change.posts` 涨，`change.likes` 跌 | 发得多了，单条变弱 |
| 少数几条远高于中位数 | 比一比它们和其他视频有什么不同 |

## 多少钱，要知道的

取到的是读取那一刻的数，下周再取一次来比。接口只读公开数据。

| 要做的 | 调用 | 合计 |
| --- | --- | --- |
| 一个抖音号，每周一次，一个月 | 52 × $0.002 | $0.104 |
| 你的抖音号和 4 个同行 | 5 × $0.002 + 5 × $0.002 + 1 × $0.002 | $0.022 |
| 一个小红书号，5 页笔记，约 100 篇 | 1 × $0.02 + 5 × $0.02 | $0.12 |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音用户资料，$0.002 / 次
npx dataxapi call douyin.users.get 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# 抖音用户视频，$0.002 / 次
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8'

# 抖音达人互动与粉丝趋势，$0.002 / 次
npx dataxapi call douyin.users.history 'id=66598046050'

# 抖音用户视频连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.users.videos.list 'id=MS4wLjABAAAAZ0aPDJzFhBrs0q3wVsp2a9WWrBuAUMsVyygoaO0bCw8' --pages 5 --max-spend 0.01 --out 结果.json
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

- [怎么把一个抖音博主所有视频的口播文案批量提取出来：四种做法和 50 条的总价](douyin-creator-videos-transcripts-bulk.md)
- [怎么每天自动看抖音同行发了什么：新视频、涨得快的那条，推到飞书](douyin-competitor-monitor-daily.md)
- [不开年费，怎么让 AI 每周盯同行的公众号、小红书和抖音](track-competitors-with-ai-pay-per-lookup.md)
- [抖音接口怎么选：搜索、账号、评论各用哪个](which-douyin-api-to-use.md)
- [抖音博主所有视频数据怎么导出](export-douyin-creator-videos.md)
- 教程：[每天盯同行的小红书、抖音、公众号：谁发了新的，哪条在涨，推到飞书、企业微信、钉钉](../guides/watch-competitors-on-xiaohongshu-douyin-wechat.md)
- 各平台一张表：[一个账号发过什么：各平台账号作品列表接口](../data-types/account-posts.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/ai-account-audit-and-review/
