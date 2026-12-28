# 抖音热点数据怎么用程序拉

3 个接口，每次 $0.002：douyin.trends.list 取热搜和上升热点，douyin.index.trends.list 取巨量算数的实时和飙升热点，douyin.videos.trending 取最近一天的视频榜。全部 11 个榜每小时各取一页，一个月 $15.84。只想手动看，热点宝的地址是 douhot.douyin.com，打开要用抖音账号扫码登录。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 取抖音的热点榜单：热搜榜、实时上升热点、话题热榜、热门搜索词或音乐榜，带名次和热度 | [`douyin.trends.list`](../apis/douyin/trends/list.md) | $0.002 / 次 |
| 取巨量算数的实时热点榜或飙升热点榜，各约 30 条：名次、热点名称、热点指数、相关视频数、播放数和分类 | [`douyin.index.trends.list`](../apis/douyin/index/trends/list.md) | $0.002 / 次 |
| 取抖音最近一天的视频榜：低粉爆款、高点赞率、高完播率或高涨粉率，带播放数、点赞数、作者粉丝数 | [`douyin.videos.trending`](../apis/douyin/videos/trending.md) | $0.002 / 次 |
| 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数等 | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 / 次 |
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 手动看，还是留一张表

2026-11-04 打开 douhot.douyin.com，会跳到抖音账号扫码登录页，页面上写的名字是“生活服务热点中心”。我们没有登录，里面有什么这里不写。下面的接口是用来定时留一张表的，一把 Key，不用你的抖音账号。

## 哪个榜给什么

`board` 选榜。`heat` 都是平台自己算的分，不是搜索次数。

| 接口 | `board` | 返回什么 |
| --- | --- | --- |
| `douyin.trends.list` | `hot_search` | 一次约 50 条，带名称、名次、热度。加 `view=full` 多 `ext.videos` 和 `ext.views` |
| `douyin.trends.list` | `rising`、`topics` | 每页 10 条，按页计费，带名称、名次、热度。加 `view=full` 多 `ext.videos`，`topics` 还多 `ext.views` |
| `douyin.trends.list` | `searches` | 每页 10 个热门搜索词和热度，没有名次 |
| `douyin.trends.list` | `music` | 音乐榜，没有名次；加 `view=full` 多 `ext.artist` |
| `douyin.index.trends.list` | `topics`、`rising` | 约 30 条，带名称、名次、热点指数。加 `view=full` 多 `ext.views`、`ext.videos`、`ext.category` |
| `douyin.videos.trending` | `low_fan`、`high_like`、`high_completion`、`high_follow` | 每页约 9 条视频：文案、链接、作者昵称和粉丝数、播放、点赞。加 `view=full` 多 `ext.new_followers`、`ext.like_rate`、`ext.follow_rate` |

## 留历史

每次拿到的是当前的榜，每 10 分钟刷新一次，`meta.fetched_at` 写明是什么时候取的。问得更勤也是同一份。要看什么在涨，就把每次的结果连同时间存下来，比较名次。

一次跑完：`dataxapi run trends platforms=douyin,weibo,bilibili --out trends.csv`，把三个平台默认的榜写进一张表，3 次调用，$0.006。要看榜上的词是不是一直有热度，用 `douyin.index.keywords.history` 取逐日指数，$0.006。

| 一个月 | 调用 | 合计 |
| --- | --- | --- |
| 热搜榜，每小时一次 | 720 × $0.002 | $1.44 |
| 热搜、上升热点和巨量算数飙升榜，每小时一次 | 2,160 × $0.002 | $4.32 |
| 全部 11 个榜，每小时一次 | 7,920 × $0.002 | $15.84 |
| 全部 11 个榜，每天一次 | 330 × $0.002 | $0.66 |

## 从榜单到选题

接好 DataXAPI 的 AI 可以这样说：“读抖音的热搜和上升热点，去掉和护肤没关系的，剩下的每个给 3 个角度。”这是 2 次调用，$0.004。榜上给的是词，要看视频，就拿这个词用 `douyin.videos.search` 搜，$0.02。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音热榜，$0.002 / 次
npx dataxapi call douyin.trends.list

# 抖音巨量算数实时热点，$0.002 / 次
npx dataxapi call douyin.index.trends.list

# 抖音视频榜，$0.002 / 次
npx dataxapi call douyin.videos.trending

# 抖音热榜连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.trends.list --pages 5 --max-spend 0.01 --out 结果.json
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

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [douhot.douyin.com（跳到抖音登录页）](https://douhot.douyin.com/)

## 接着看

- [抖音搜索指数等于搜索次数吗？](douyin-search-index-vs-search-count.md)
- [抖音数据接口有哪些？第三方接口和开放平台的区别，能取什么](douyin-third-party-data-apis.md)
- [抖音数据怎么导出？](export-douyin-data.md)
- [抖音 MCP：在 Claude、Cursor 里查抖音视频和评论](douyin-mcp.md)
- [中国社媒营销数据工具大全：巨量算数、蒲公英、星图、微信指数等官方工具和数据接口](chinese-social-media-marketing-data-tools.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 各平台一张表：[热榜和关键词指数接口：抖音、微博、知乎、B 站、小红书、快手、X 的热搜，加巨量算数和微信指数](../data-types/trends.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-hot-topics-by-program/
