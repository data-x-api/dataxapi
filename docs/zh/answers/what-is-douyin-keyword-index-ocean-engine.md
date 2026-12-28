# 巨量算数关键词指数是什么、能拿到什么？

巨量算数是巨量引擎的内容消费趋势工具，关键词指数是它给一个词按天打的分：搜索指数和综合指数，都是分数，不是次数。DataXAPI 能取抖音端的逐日指数、关联词、搜索人群画像和热点榜，不用登录巨量算数。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数等 | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 / 次 |
| 按一个关键词取它在抖音上某一周的关联词（巨量算数）：搜索里一起出现的词和内容里一起出现的词，各带相关度、相关度名次等 | [`douyin.index.keywords.related`](../apis/douyin/index/keywords/related.md) | $0.002 / 次 |
| 按关键词和起止日期，取抖音上关注这个词的人群画像（巨量算数）：按年龄、性别、省份、城市、城市等级、兴趣各分一组等 | [`douyin.index.keywords.audience.get`](../apis/douyin/index/keywords/audience/get.md) | $0.002 / 次 |
| 取巨量算数的实时热点榜或飙升热点榜，各约 30 条：名次、热点名称、热点指数、相关视频数、播放数和分类 | [`douyin.index.trends.list`](../apis/douyin/index/trends/list.md) | $0.002 / 次 |
| 按品牌名和起止日期，取这个品牌在抖音上逐日的搜索指数、内容指数和传播指数（巨量算数） | [`douyin.index.brands.history`](../apis/douyin/index/brands/history.md) | $0.002 / 次 |
| 按关键词取巨量算数给出的约 20 条高指数视频：文案、链接、作者昵称、点赞数、视频指数和分类 | [`douyin.index.videos.search`](../apis/douyin/index/videos/search.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 它是什么，谁在运营

巨量算数（trendinsight.oceanengine.com）自述是巨量引擎旗下内容消费趋势洞察品牌，依托今日头条、抖音、西瓜视频，提供算数指数、算数榜单等工具。指数查询页写的是“抖音、今日头条等多端热词指数查询”，关键词指数分抖音和头条两个端。

在站内查词没有看到收费说明。收费的是“建词权益”，也就是申请收录新词：新词从收录起有 1 年数据，不补收录前的历史，审批加出数要 3 到 7 个工作日。

## 各个指数的口径

据它站内的指标说明：**搜索指数**由关键词及相关内容的搜索量加权求和得出，并特别注明“搜索指数并不等于实际搜索量”；**综合指数**基于抖音热词指数模型，通过相关内容量、用户观看、搜索等行为数据加权求和得出。权重没有公布。

组合词是多个词去重后加权求和，从添加后第二天开始出数，不补之前的数据。其他指数也是加权算出的：话题热度指数看内容量、投稿、观看、点赞、分享、评论；视频指数看播放、点赞、分享、评论、吸粉；品牌指数综合品牌相关的内容、广告、搜索、直播数据。内容关联度 = 两个词共同出现的次数 ÷ 两个词各自出现次数之和。

## 把一周指数和同一个词的视频放在一起看

用 DataXAPI 查“烘焙”。在 `douyin.index.keywords.history` 里填 `keyword=烘焙`，取 2026 年 12 月 17 日至 23 日的 `search_index`，七天相加是 2,955,224。12 月 24 日再用 `douyin.videos.search` 查 `query=烘焙`，按最多点赞排近一周第一页，7 条视频的发布日期都落在这七天里，最高 104,490 赞。两次合计 $0.026。

自己复查时换成最近七个有数据的完整日，视频按发布时间筛进同一段。指数缺天就标出日期，不补零。左边看热度变化，右边点开作品找题材，不能把指数换算成搜索人数，也不能把这一页当全站视频量。

## 通过 DataXAPI 能拿到什么

`douyin.index.keywords.history` 按你给的日期取一个词逐日的 `search_index` 和 `composite_index`，一次至多 5 个词。`douyin.index.keywords.related` 取一周里和它一起被搜、或在内容里一起出现的词；`douyin.index.keywords.audience.get` 取这个词背后人群的年龄、性别、省份、城市和兴趣分布。

`douyin.index.trends.list` 取它的实时热点榜和飙升热点榜，`douyin.index.brands.history` 取品牌逐日的搜索、内容、传播指数，`douyin.index.videos.search` 取它按关键词推荐的高指数视频。不用你的巨量算数账号。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音巨量算数关键词热度趋势，$0.006 / 次
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

# 抖音巨量算数关联词，$0.002 / 次
npx dataxapi call douyin.index.keywords.related 'keyword=露营' 'until=2026-10-04T00:00:00Z'

# 抖音巨量算数关键词人群画像，$0.002 / 次
npx dataxapi call douyin.index.keywords.audience.get 'keyword=咖啡' 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z'
```

## 返回长什么样

`douyin.index.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 |
| --- | --- | --- |
| 请你最好的朋友喝蒜蓉美式☕️… | 顺… | 14,723 |
| 一代人有一代人的破烂一代人有一代人的秋天… | 星… | 2,481,027 |
| 真心酸阿… | 6… | 307,818 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- [巨量算数：首页](https://trendinsight.oceanengine.com/)
- [巨量算数：算数指数页](https://trendinsight.oceanengine.com/arithmetic-index)
- 巨量算数站内指标说明（指数口径）
- 巨量算数站内指标说明（指数口径，续）
- 巨量算数站内指标说明（其他指数）
- 巨量算数站内指标说明（关联度）

## 接着看

- [投放前怎么看抖音、小红书的关键词热度](douyin-xiaohongshu-keyword-heat.md)
- [抖音搜索指数等于搜索次数吗？](douyin-search-index-vs-search-count.md)
- [抖音热点数据怎么用程序拉](douyin-hot-topics-by-program.md)
- [用中国社媒数据做投研（另类数据）：能取哪些信号，怎么取](chinese-social-media-alternative-data.md)
- [不写代码，怎么让 AI 帮你取公众号、小红书、抖音数据（可复制的话）](get-social-data-with-ai-no-code.md)
- 各平台一张表：[热榜和关键词指数接口：抖音、微博、知乎、B 站、小红书、快手、X 的热搜，加巨量算数和微信指数](../data-types/trends.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/what-is-douyin-keyword-index-ocean-engine/
