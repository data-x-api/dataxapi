# 抖音搜索指数等于搜索次数吗？

不等于。巨量算数在自己的指标说明里写明，“搜索指数并不等于实际搜索量”：它是平台把这个词和相关内容的搜索量加权求和算出的分数。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数等 | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 / 次 |
| 按一个关键词取它在抖音上某一周的关联词（巨量算数）：搜索里一起出现的词和内容里一起出现的词，各带相关度、相关度名次等 | [`douyin.index.keywords.related`](../apis/douyin/index/keywords/related.md) | $0.002 / 次 |
| 取巨量算数的实时热点榜或飙升热点榜，各约 30 条：名次、热点名称、热点指数、相关视频数、播放数和分类 | [`douyin.index.trends.list`](../apis/douyin/index/trends/list.md) | $0.002 / 次 |
| 取抖音的热点榜单：热搜榜、实时上升热点、话题热榜、热门搜索词或音乐榜，带名次和热度 | [`douyin.trends.list`](../apis/douyin/trends/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 两种关键词指数

据巨量算数站内的指标说明，关键词指数分两种，分别衡量综合声量和搜索热度。**综合指数**由相关内容量、用户观看、搜索等行为数据加权求和得出；**搜索指数**由关键词及相关内容的搜索量加权求和得出。权重没有公布。

所以指数适合拿一个词和它自己的过去比，或者和抖音上的另一个词比。它说明不了有多少人搜过，和别的平台的指数也不在一个尺度上。

## 名字相近的其他数

巨量算数自己的热点榜有热点指数，DataXAPI 的 `douyin.index.trends.list` 把它放在 `heat` 里。抖音 App 热榜有自己的热度值，`douyin.trends.list` 也放在 `heat` 里，但取自另一个榜单的另一个字段。没有公开的说明把这两个数放在同一个尺度上。

## 怎么取指数

`douyin.index.keywords.history` 收一个 `keyword`，或者至多 5 个 `keywords`，加上 `since` 和 `until`，返回逐日的 `points`，每天一项，带 `search_index` 和 `composite_index`。日期按中国时间（UTC+8）的自然日算，每天的数通常晚一到两天出。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音巨量算数关键词热度趋势，$0.006 / 次
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

# 抖音巨量算数关联词，$0.002 / 次
npx dataxapi call douyin.index.keywords.related 'keyword=露营' 'until=2026-10-04T00:00:00Z'

# 抖音巨量算数实时热点，$0.002 / 次
npx dataxapi call douyin.index.trends.list
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- [巨量算数：算数指数页](https://trendinsight.oceanengine.com/arithmetic-index)
- 巨量算数站内指标说明（指数口径）
- 巨量算数站内指标说明（指数口径，续）

## 接着看

- [抖音热点数据怎么用程序拉](douyin-hot-topics-by-program.md)
- [抖音热门 BGM 每天怎么自动取？抖音音乐榜 API](douyin-trending-bgm.md)
- [投放前怎么看抖音、小红书的关键词热度](douyin-xiaohongshu-keyword-heat.md)
- [中国社媒营销数据工具大全：巨量算数、蒲公英、星图、微信指数等官方工具和数据接口](chinese-social-media-marketing-data-tools.md)
- [抖音数据接口有哪些？第三方接口和开放平台的区别，能取什么](douyin-third-party-data-apis.md)
- 教程：[一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](../guides/hot-lists-to-one-table.md)
- 各平台一张表：[热榜和关键词指数接口：抖音、微博、知乎、B 站、小红书、快手、X 的热搜，加巨量算数和微信指数](../data-types/trends.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-search-index-vs-search-count/
