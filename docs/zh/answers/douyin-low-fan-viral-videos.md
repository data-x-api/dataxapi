# 抖音低粉爆款怎么找？能批量拉吗

低粉爆款指粉丝不多、播放或点赞却很高的视频，适合找可复制的选题。能批量拉：DataXAPI 的抖音视频榜带 board=low_fan，返回最近一天的低粉爆款，含播放数、点赞数和作者粉丝数，一页 $0.002。要按行业找，用关键词搜索，一页 $0.02，再按作者粉丝数筛。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 取抖音最近一天的视频榜：低粉爆款、高点赞率、高完播率或高涨粉率，带播放数、点赞数、作者粉丝数 | [`douyin.videos.trending`](../apis/douyin/videos/trending.md) | $0.002 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按视频编号取一条抖音视频此刻的数字：播放数、点赞数 | [`douyin.videos.metrics`](../apis/douyin/videos/metrics.md) | $0.002 / 次 |
| 按账号编号或主页链接取抖音用户资料：显示名、抖音号、简介、粉丝数、关注数、作品数、获赞总数、是否认证 | [`douyin.users.get`](../apis/douyin/users/get.md) | $0.002 / 次 |
| 按视频编号取一页抖音评论：正文、评论者、点赞数、回复数、发布时间 | [`douyin.videos.comments.list`](../apis/douyin/videos/comments/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 两种拉法

榜单便宜、现成；搜索可以指定方向。

| 比什么 | 视频榜 | 关键词搜索 |
| --- | --- | --- |
| 接口 | `douyin.videos.trending`，`board=low_fan` | `douyin.videos.search`，`sort=popular`，可加 `published_within` |
| 谁定什么算低粉 | 榜单定，没有参数能改 | 你定：按 `author.followers` 筛 |
| 按行业、话题 | 不能，它不收关键词 | 能 |
| 播放数 | 返回里有 | 返回里没有，用 `douyin.videos.metrics`，每条 $0.002 |

## 一个月多少钱

视频榜每天取一页，30 × $0.002，一个月 $0.06；四个榜（`low_fan`、`high_like`、`high_completion`、`high_follow`）都取是 $0.24。10 个词每天各搜一页是 300 次，每次 $0.02，$6。筛出的 50 条再查播放数，加 $0.1。

## 要知道的

视频榜只给最近一天，不能选日期，要回看就每天存一份。一页通常 9 条，`page.has_more` 为真时用 `cursor` 继续翻，每页算一次调用。参考一下，实录的一条结果里，作者约 5.6 万粉，视频约 1.08 亿播放。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频榜，$0.002 / 次
npx dataxapi call douyin.videos.trending

# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# 抖音视频播放量，$0.002 / 次
npx dataxapi call douyin.videos.metrics 'id=7694940173372575014'

# 抖音视频榜连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.trending --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`douyin.videos.trending` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| 对抗路选手… | 小… | 3,791,034 | 107,542,051 | 2026-10-10 12:20 |
| 谁的小时候还没有个八音盒的生日礼物了 八音盒pro plus m… | 大… | 1,133,508 | 27,009,178 | 2026-10-05 10:09 |
| 日常“挂壁” 不是在八卦 就是在八卦的… | 牛… | 1,962,890 | 36,065,853 | 2026-10-08 13:39 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [抖音开放平台能查别人的视频和评论吗](douyin-open-platform-api.md)
- [抖音接口怎么选：搜索、账号、评论各用哪个](which-douyin-api-to-use.md)
- [抖音评论区的人都在哪个省？评论 IP 属地批量导出和统计](douyin-comment-ip-location-stats.md)
- [抖音数据接口有哪些？第三方接口和开放平台的区别，能取什么](douyin-third-party-data-apis.md)
- [怎么每天自动看抖音同行发了什么：新视频、涨得快的那条，推到飞书](douyin-competitor-monitor-daily.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-low-fan-viral-videos/
