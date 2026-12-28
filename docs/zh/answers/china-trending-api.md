# 热榜 API：抖音热搜、微博热搜、知乎热榜、B站热门怎么用程序取

每个平台一个热榜接口，一次取整张榜：微博热搜 50 个词、知乎热榜、B站热搜和综合热门、抖音热搜榜、快手热榜、小红书热点。DataXAPI 一把 Key 都能调，微博、知乎、B站、抖音、快手每次 $0.002；不写代码的话，站上的免费热榜页每天更新。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 取微博当前的热搜榜，50 个词，带名次、热度和标签（新、热等） | [`weibo.trends.list`](../apis/weibo/trends/list.md) | $0.002 / 次 |
| 取知乎热榜：上榜的问题、名次、热度（约数）、回答数、关注数、提问时间、摘要和配图 | [`zhihu.trends.list`](../apis/zhihu/trends/list.md) | $0.002 / 次 |
| 取 B 站当前的热搜词榜，最多 50 个词，带名次、热度和榜单上显示的那句话 | [`bilibili.trends.list`](../apis/bilibili/trends/list.md) | $0.002 / 次 |
| 取一页 B 站综合热门视频：标题、简介、UP 主、播放、点赞、投币、收藏、弹幕数、时长、分区、IP 属地、推荐理由 | [`bilibili.videos.trending`](../apis/bilibili/videos/trending.md) | $0.002 / 次 |
| 取抖音的热点榜单：热搜榜、实时上升热点、话题热榜、热门搜索词或音乐榜，带名次和热度 | [`douyin.trends.list`](../apis/douyin/trends/list.md) | $0.002 / 次 |
| 取快手热榜：50 个热点词连同平台置顶的条目，带名次和热度 | [`kuaishou.trends.list`](../apis/kuaishou/trends/list.md) | $0.002 / 次 |
| 取小红书创作灵感里的热点话题：名称和平台给的热度值 | [`xiaohongshu.trends.list`](../apis/xiaohongshu/trends/list.md) | $0.02 / 次 |
| 按问题编号或链接取该知乎问题下排在最前的 20 条回答：正文、作者、赞同数、评论数、收藏数 | [`zhihu.questions.answers.list`](../apis/zhihu/questions/answers/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每个平台用哪个接口？

大多带名次和热度；小红书热点只有热度、没有名次，B站综合热门给的是视频和播放数；热度是平台算出的分，不同平台之间不能直接比。

| 榜 | 接口 | 价格 |
| --- | --- | --- |
| 微博热搜 | `weibo.trends.list` | $0.002 |
| 知乎热榜 | `zhihu.trends.list` | $0.002 |
| B站热搜、综合热门 | `bilibili.trends.list`、`bilibili.videos.trending` | $0.002 |
| 抖音热搜，换 `board` 还有上升热点、话题榜、音乐榜 | `douyin.trends.list` | $0.002 |
| 快手热榜 | `kuaishou.trends.list` | $0.002 |
| 小红书热点 | `xiaohongshu.trends.list` | $0.02 |
| 今日头条热榜 | `toutiao.trends.list` | $0.03 |

## 真取一次是什么样？

2026 年 12 月 23 日 20:12，我们一次取了六张榜：抖音热搜 51 条、微博热搜 50 条、知乎热榜 30 条、B站热搜 50 条、快手热榜 51 条、小红书热点 20 条，一共 252 行，合计 $0.03。下面是 21:02 那一次里的几行：

| 平台 | 名次 | 标题 | 热度 |
| --- | --- | --- | --- |
| 抖音 | 2 | LPL联盟之夜 | 11,299,723 |
| 微博 | 7 | 微博时尚盛典红毯 | 496,001 |
| B站 | 1 | BLG全员当选年度最佳阵容 | 2,178,709 |
| 快手 | 5 | 2026这一年的你辛苦了 | 11,698,547 |
| 小红书 | 不标 | 用万能旅行拍照姿势美美出片 | 9,475,000 |

## 存成表格要注意什么？

抖音和快手的置顶条目没有名次，`rank` 是空的，所以各有 51 条。存的时候把返回顺序和平台名次分两列，别拿名次当行号。

接口取的是此刻的榜，要做历史对比就从今天开始按时间存。已经过去的日子，先看站上按天存的[热搜存档页](https://dataxapi.com/zh/tools/hot-search/?ref=gh-answers)，免费。

## 每小时取一次要多少钱？

按次预付，无月费。[状态页](https://dataxapi.com/zh/status/?ref=gh-answers)公开，按[服务条款](https://dataxapi.com/zh/terms/?ref=gh-answers)不提供 SLA 赔付。微博、知乎、B站、抖音、快手 5 张榜每小时各取一次，一个月 3,600 次，每次 $0.002，$7.2。只要每天早晚两次，$0.6。加上小红书，六张榜每天取 3 次是 $2.7。失败不收费。

## 取到热点以后呢？

热榜只给词和热度。要看每个热点下的内容，再用搜索接口按词搜，比如 `weibo.posts.search`、`douyin.videos.search`；知乎热榜的编号可以直接传给 `zhihu.questions.answers.list` 取回答。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微博热搜榜，$0.002 / 次
npx dataxapi call weibo.trends.list

# 知乎热榜，$0.002 / 次
npx dataxapi call zhihu.trends.list

# B站热搜榜，$0.002 / 次
npx dataxapi call bilibili.trends.list
```

## 返回长什么样

`bilibili.videos.trending` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| 跟着AI教学能否实现薯条自… | 蚊… | 42,209 | 586 | 1,059 | 536,856 | 2026-10-12 03:00 |
| 【A2O】A2O LITE 'NEON' Official Vi… | A… | 31,751 | 5,340 | 8,816 | 344,011 | 2026-10-12 12:30 |
| deepseek 翻唱《人是猫》真完整版，大肥鱼觉得人和猫一样可… | 星… | 81,122 | 1,741 | 5,204 | 539,071 | 2026-10-11 14:17 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-06。

- [微博热搜榜](https://s.weibo.com/top/summary)
- [B 站综合热门](https://www.bilibili.com/v/popular/all)
- [抖音热点宝](https://douhot.douyin.com/)

## 接着看

- [有没有能让 Claude 查小红书、抖音、公众号的 MCP？](china-social-data-mcp.md)
- [知乎 MCP：在 Claude、Cursor 里查知乎问答](zhihu-mcp.md)
- [B站 MCP：在 Claude、Cursor 里查 B站视频和评论](bilibili-mcp.md)
- [B站 API 有哪些？视频、评论、UP 主数据怎么取](bilibili-data-apis.md)
- [中国社媒营销数据工具大全：巨量算数、蒲公英、星图、微信指数等官方工具和数据接口](chinese-social-media-marketing-data-tools.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[热榜和关键词指数接口：抖音、微博、知乎、B 站、小红书、快手、X 的热搜，加巨量算数和微信指数](../data-types/trends.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/china-trending-api/
