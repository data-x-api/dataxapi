# 抖音上搜某个词的都是什么人？关键词人群画像（年龄、性别、地域、兴趣、TGI）怎么查

1 次调用 $0.002：douyin.index.keywords.audience.get 传一个关键词和起止日期，返回巨量算数里关注这个词的人群，按年龄、性别、省份、城市、城市等级、兴趣分组，每组带占比和 TGI；配 douyin.index.keywords.history 看同一段时间的热度走势。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词和起止日期，取抖音上关注这个词的人群画像（巨量算数）：按年龄、性别、省份、城市、城市等级、兴趣各分一组等 | [`douyin.index.keywords.audience.get`](../apis/douyin/index/keywords/audience/get.md) | $0.002 / 次 |
| 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数等 | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 / 次 |
| 按一个关键词取它在抖音上某一周的关联词（巨量算数）：搜索里一起出现的词和内容里一起出现的词，各带相关度、相关度名次等 | [`douyin.index.keywords.related`](../apis/douyin/index/keywords/related.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 返回什么？

`age`、`gender`、`province`、`city`、`city_tier`、`interest` 各是一组，每项有 `label`（平台原话）、`share`（0 到 1 的占比）和 `tgi`。TGI 是这一组对这个词的偏好，100 是全平台平均，高于 100 是更偏好。城市只给占比最高的一批，加起来不到 1；兴趣各项加起来也不等于 1。

`since` 和 `until` 按中国时间的自然日算，含首尾；平台的数通常晚一到两天出。

## 做跨境或选品调研怎么配？

先用 `douyin.index.keywords.history` 一次比 1 到 5 个词的逐日搜索指数和综合指数（$0.006 一次），看哪个词在涨；再对涨的词取人群画像，看是哪个年龄段、哪些省份在搜；`douyin.index.keywords.related` 给关联词，找下一批词。

10 个词各取一个月的画像是 10 次调用。指数是平台算出的热度分，不是搜索次数。

## 小红书能查关键词人群吗？

目前不能。小红书这边能取的是蒲公英关键词的逐日搜索指数和关联词，以及博主的粉丝画像。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“比较抖音上‘露营’‘飞盘’‘骑行’最近三个月的搜索指数，对涨得最快的那个词取上个月的人群画像，说说是哪些年龄和省份的人在搜”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音巨量算数关键词人群画像，$0.002 / 次
npx dataxapi call douyin.index.keywords.audience.get 'keyword=咖啡' 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z'

# 抖音巨量算数关键词热度趋势，$0.006 / 次
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

# 抖音巨量算数关联词，$0.002 / 次
npx dataxapi call douyin.index.keywords.related 'keyword=露营' 'until=2026-10-04T00:00:00Z'
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [投放前怎么看抖音、小红书的关键词热度](douyin-xiaohongshu-keyword-heat.md)
- [抖音搜索指数等于搜索次数吗？](douyin-search-index-vs-search-count.md)
- [不写代码，怎么让 AI 帮你取公众号、小红书、抖音数据（可复制的话）](get-social-data-with-ai-no-code.md)
- [抖音数据怎么导出？](export-douyin-data.md)
- [抖音热点数据怎么用程序拉](douyin-hot-topics-by-program.md)
- 各平台一张表：[热榜和关键词指数接口：抖音、微博、知乎、B 站、小红书、快手、X 的热搜，加巨量算数和微信指数](../data-types/trends.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-keyword-audience/
