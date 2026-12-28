# 中国社媒营销数据工具大全：巨量算数、蒲公英、星图、微信指数等官方工具和数据接口

各平台都有自己的官方数据工具：抖音看巨量算数和星图，小红书看蒲公英，微信看微信指数，热点看各家热榜。它们在网页上手动查很好用；要批量、定时或接进程序和 AI，DataXAPI 一把 Key 能取这些工具里的大部分数据。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数等 | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 / 次 |
| 按星图达人编号取这位达人各种合作形式的报价和结算方式 | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |
| 按一个关键词取它在小红书上最近约三个月逐日的搜索指数（蒲公英），并带每天和这个词有关的笔记数、曝光数、阅读数和互动数 | [`xiaohongshu.pgy.keywords.history`](../apis/xiaohongshu/pgy/keywords/history.md) | $0.04 / 次 |
| 按关键词取它最近 30 天的微信指数，一天一个数 | [`wechat.index.keywords.history`](../apis/wechat/index/keywords/history.md) | $0.1 / 次 |
| 取抖音的热点榜单：热搜榜、实时上升热点、话题热榜、热门搜索词或音乐榜，带名次和热度 | [`douyin.trends.list`](../apis/douyin/trends/list.md) | $0.002 / 次 |
| 取微博当前的热搜榜，50 个词，带名次、热度和标签（新、热等） | [`weibo.trends.list`](../apis/weibo/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 官方工具和对应的接口

工具都是平台自己的，网址见页末出处；右边一列是 DataXAPI 里取同类数据的接口。

| 工具 | 看什么 | 要什么 | 对应接口 |
| --- | --- | --- | --- |
| [巨量算数接口](../apis/douyin/index/keywords/history.md) · [在线查询](https://dataxapi.com/zh/tools/douyin-index/?ref=gh-answers) | 关键词热度、关联词、人群画像、品牌指数 | 登录查看 | `douyin.index.keywords.history` 等，$0.006 起 |
| 巨量星图 | 抖音达人报价、粉丝画像、传播数据 | 商家或机构账号 | `douyin.xingtu.creators.rates.get` 等 |
| 小红书蒲公英 | 博主报价、粉丝画像、关键词搜索指数 | 品牌账号 | `xiaohongshu.pgy.creators.get`、`xiaohongshu.pgy.keywords.history` |
| [微信指数接口](../apis/wechat/index/keywords/history.md) · [在线查询](https://dataxapi.com/zh/tools/wechat-index/?ref=gh-answers) | 关键词近 30 天的热度 | 在微信里查 | `wechat.index.keywords.history`，$0.1 |
| 抖音热点宝 | 抖音热点和上升话题 | 登录查看 | `douyin.trends.list`、`douyin.index.trends.list` |
| 微博热搜、知乎热榜、B站热门 | 当下的热点 | 打开就能看 | `weibo.trends.list`、`zhihu.trends.list`、`bilibili.trends.list` |

## 什么时候该用接口？

要一次查几十上百个词和达人、每天定时看、存进表格，或者让 AI 帮你查，就用接口：一把 Key，不用在每个后台分别登录，按次付费，失败不收费。

## 一张跨平台周报，哪些数字能放在一起？

只复盘自己的号，直接看后台。临时给同事看几篇，手工导表并保留原链。要每周用同一个口径挑内容，可以让 DataXAPI 搜“露营装备”，在小红书、抖音按最新取近一周内容，在微信搜一搜取近一周文章，各一页共 $0.06。

2026 年 11 月 25 日这次，周表里“露营装备”一行填的是 19 篇笔记、7 条视频、36 篇文章。下一列写“各抽一页”，点开原链核题。公众号搜索没给互动数就留空。每个平台单独和上周同样的一页比，不把三列相加当市场总量。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音巨量算数关键词热度趋势，$0.006 / 次
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

# 抖音星图达人商业报价，$0.04 / 次
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# 小红书蒲公英博主详情，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-06。

- [巨量算数](https://trendinsight.oceanengine.com/)
- [巨量星图](https://www.xingtu.cn/)
- [小红书蒲公英](https://pgy.xiaohongshu.com/)
- [微信指数](https://index.weixin.qq.com/)
- [抖音热点宝](https://douhot.douyin.com/)

## 接着看

- [用中国社媒数据做投研（另类数据）：能取哪些信号，怎么取](chinese-social-media-alternative-data.md)
- [抖音搜索指数等于搜索次数吗？](douyin-search-index-vs-search-count.md)
- [抖音热点数据怎么用程序拉](douyin-hot-topics-by-program.md)
- [小红书关键词搜索指数怎么查？能批量查吗](xiaohongshu-keyword-search-index.md)
- [抖音 MCP：在 Claude、Cursor 里查抖音视频和评论](douyin-mcp.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/chinese-social-media-marketing-data-tools/
