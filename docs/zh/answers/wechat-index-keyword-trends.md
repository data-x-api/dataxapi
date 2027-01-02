# 微信指数怎么查趋势，能批量取吗

20 个词一轮 $2：wechat.index.keywords.history 取一个词最近 30 天的微信指数，一天一个数，每个词 $0.1。DataXAPI 有 7 个微信搜一搜接口，一次 $0.02 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词取它最近 30 天的微信指数，一天一个数 | [`wechat.index.keywords.history`](../apis/wechat/index/keywords/history.md) | $0.1 / 次 |
| 按关键词取微信搜一搜在搜索框里给的联想推荐词，按搜一搜列出的顺序排，一次约 10 个 | [`wechat.keywords.related`](../apis/wechat/keywords/related.md) | $0.1 / 次 |
| 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频 | [`wechat.posts.search`](../apis/wechat/posts/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 手动在哪看

微信自己的页面写的是“微信指数已升级为小程序”，并给了小程序码（2026-11-04 读取）。所以手动就是在微信里查。词多，或者要留一张长期的表，就用一把 Key 取。

## 两个接口给什么

`wechat.index.keywords.history` 每次传一个 `keyword`，返回 `points`：每个 `date` 和它的 `composite_index`。范围固定是最近 30 天，不能自选，要更长的线就每个月取一次存下来：一个词一年 12 × $0.1，$1.2。

`wechat.keywords.related` 给微信搜一搜在搜索框里联想的词，约 10 个，按它列出的顺序。只有词和名次，没有指数：挑出想看的，再查它们的指数。一个种子词加 10 个联想词是 11 次调用，每次 $0.1，$1.1。

## 怎么看

微信指数是微信综合搜索、文章、朋友圈等算出的热度分，不是搜索次数，也不能和抖音、小红书的指数比。只比同一个词的不同时间，或者微信上的不同词。日期是中国时间（UTC+8）的自然日。

接好 DataXAPI 的 AI 可以这样问：“查这 5 个词的微信指数，告诉我最近 30 天哪个在涨，哪几天突然跳高。”这是 5 次调用，$0.5。跳高的日子值得对照当天发生了什么，用 `wechat.posts.search` 搜这个词就能看到大家在写什么。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 微信指数，$0.1 / 次
npx dataxapi call wechat.index.keywords.history 'keyword=咖啡'

# 微信搜一搜推荐词，$0.1 / 次
npx dataxapi call wechat.keywords.related 'keyword=咖啡'

# 微信搜一搜综合搜索，$0.02 / 次
npx dataxapi call wechat.posts.search 'query=咖啡店开业'

# 微信搜一搜综合搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call wechat.posts.search 'query=咖啡店开业' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`wechat.posts.search` 在 2026-10-17 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 发布时间 (UTC) |
| --- | --- | --- | --- |
| 大象鹭岛营地平谷近郊一站式露营好去处。露营装备可租赁，实现“拎包… | 平… | 1 | 2026-10-15 06:55 |
| 一处挑不出问题的露营地｜2026露营圆满收官… | 言… | — | 2026-10-16 10:25 |
| 京西宝藏山野营地｜门头沟39公里露营地，藏着北京最美秋日山野… | 门… | — | 2026-10-14 08:06 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [微信搜一搜联想词（下拉词）怎么批量取？](wechat-search-suggestions-api.md)
- [微信搜一搜怎么只搜公众号文章，不要视频号？](wechat-search-articles-only.md)
- [怎么让 AI 每周从公众号里收集一类信息（优惠活动、招聘、招标）？](wechat-weekly-keyword-collection.md)
- [如何查看某个行业的公众号爆款文章](wechat-official-account-hit-articles-by-industry.md)
- [抖音、小红书搜索框的联想词（下拉词）怎么用 API 批量取？](douyin-xiaohongshu-search-suggestions-api.md)
- 教程：[如何用接口查微信搜一搜的结果](../guides/wechat-search-posts.md)
- 教程：[每天盯同行的小红书、抖音、公众号：谁发了新的，哪条在涨，推到飞书、企业微信、钉钉](../guides/watch-competitors-on-xiaohongshu-douyin-wechat.md)
- 各平台一张表：[热榜和关键词指数接口：抖音、微博、知乎、B 站、小红书、快手、X 的热搜，加巨量算数和微信指数](../data-types/trends.md)

---

价格是 2027-01-02 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/wechat-index-keyword-trends/
