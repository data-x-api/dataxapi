# 投放前怎么看抖音、小红书的关键词热度

抖音看官方的巨量算数（抖音指数），小红书看蒲公英的搜索指数，手动可以在它们自己的网页上查。词多或要定期看，用 DataXAPI 一把 Key 取：抖音一次最多 5 个词 $0.006，小红书一个词 $0.04。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数等 | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 / 次 |
| 按一个关键词取它在小红书上最近约三个月逐日的搜索指数（蒲公英），并带每天和这个词有关的笔记数、曝光数、阅读数和互动数 | [`xiaohongshu.pgy.keywords.history`](../apis/xiaohongshu/pgy/keywords/history.md) | $0.04 / 次 |
| 按一个关键词取它在抖音上某一周的关联词（巨量算数）：搜索里一起出现的词和内容里一起出现的词，各带相关度、相关度名次等 | [`douyin.index.keywords.related`](../apis/douyin/index/keywords/related.md) | $0.002 / 次 |
| 按一个关键词取小红书用户搜它之前和之后还会搜的词（蒲公英），各带相关度名次、搜索指数、相关笔记数和阅读数，用来拓词选题 | [`xiaohongshu.pgy.keywords.related`](../apis/xiaohongshu/pgy/keywords/related.md) | $0.04 / 次 |
| 按关键词和起止日期，取抖音上关注这个词的人群画像（巨量算数）：按年龄、性别、省份、城市、城市等级、兴趣各分一组等 | [`douyin.index.keywords.audience.get`](../apis/douyin/index/keywords/audience/get.md) | $0.002 / 次 |
| 按关键词取巨量算数给出的约 20 条高指数视频：文案、链接、作者昵称、点赞数、视频指数和分类 | [`douyin.index.videos.search`](../apis/douyin/index/videos/search.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 取什么，看什么

两边的指数都是平台算出的热度分，不是搜索次数。两个平台各算各的，所以只比同一平台上的不同词和不同时间，不要拿抖音的数去比小红书的数。

| 想知道 | 抖音 | 小红书 |
| --- | --- | --- |
| 在涨还是在跌 | `douyin.index.keywords.history`：自选日期的逐日指数，带上期和去年同期 | `xiaohongshu.pgy.keywords.history`：最近约三个月逐日，带相关笔记数、曝光、阅读和互动 |
| 还能投哪些词 | `douyin.index.keywords.related`：某一周的关联词 | `xiaohongshu.pgy.keywords.related`：用户搜它之前和之后还搜什么 |
| 谁在关注 | `douyin.index.keywords.audience.get`：年龄、性别、地域、兴趣 | 没有按词的人群画像 |

## 三个行业，查法一样

换成你自己的词就行。下面只是查什么的例子，不是结果。

一个行业 5 个词约 $0.25。抖音：一次趋势 $0.006、一次关联词 $0.002、一次人群 $0.002，共 $0.01。小红书：5 个词的趋势加一次关联词，每次 $0.04，共 $0.24。

| 行业 | 可以查的词 | 看什么 |
| --- | --- | --- |
| 美妆 | 防晒霜、粉底液、口红 | 这一季哪个品类词比去年同期涨得多 |
| 医美 | 水光针、热玛吉、光子嫩肤 | 关联词里有哪些你没想到的项目词 |
| 露营 | 露营装备、天幕、露营车 | 每年从哪天开始涨，好提前投 |

## 要知道的

抖音的数通常晚一到两天出，关联词按周出；平台没收录的词不在返回里。小红书的三个月范围由平台定，不能自选。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音巨量算数关键词热度趋势，$0.006 / 次
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

# 小红书蒲公英关键词逐日搜索指数，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.keywords.history 'keyword=面膜'

# 抖音巨量算数关联词，$0.002 / 次
npx dataxapi call douyin.index.keywords.related 'keyword=露营' 'until=2026-10-04T00:00:00Z'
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

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [巨量算数](https://trendinsight.oceanengine.com/)
- [小红书蒲公英](https://pgy.xiaohongshu.com/)

## 接着看

- [小红书关键词搜索指数怎么查？能批量查吗](xiaohongshu-keyword-search-index.md)
- [抖音搜索指数等于搜索次数吗？](douyin-search-index-vs-search-count.md)
- [抖音、小红书搜索框的联想词（下拉词）怎么用 API 批量取？](douyin-xiaohongshu-search-suggestions-api.md)
- [用中国社媒数据做投研（另类数据）：能取哪些信号，怎么取](chinese-social-media-alternative-data.md)
- [中国社媒营销数据工具大全：巨量算数、蒲公英、星图、微信指数等官方工具和数据接口](chinese-social-media-marketing-data-tools.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-xiaohongshu-keyword-heat/
