# 用中国社媒数据做投研（另类数据）：能取哪些信号，怎么取

从平台上直接取消费者和品牌的信号：抖音、微信、小红书的关键词和品牌热度，小红书笔记和商品评价，微博热议，达人投放。DataXAPI 有 500 多个接口，一把 Key；抖音品牌指数一次 $0.002，小红书笔记搜索一页 $0.02。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按品牌名和起止日期，取这个品牌在抖音上逐日的搜索指数、内容指数和传播指数（巨量算数） | [`douyin.index.brands.history`](../apis/douyin/index/brands/history.md) | $0.002 / 次 |
| 按一个关键词或一次 1 到 5 个关键词，加起止日期，取每个词在抖音上逐日的搜索指数和综合指数等 | [`douyin.index.keywords.history`](../apis/douyin/index/keywords/history.md) | $0.006 / 次 |
| 按关键词取它最近 30 天的微信指数，一天一个数 | [`wechat.index.keywords.history`](../apis/wechat/index/keywords/history.md) | $0.1 / 次 |
| 按一个关键词取它在小红书上最近约三个月逐日的搜索指数（蒲公英），并带每天和这个词有关的笔记数、曝光数、阅读数和互动数 | [`xiaohongshu.pgy.keywords.history`](../apis/xiaohongshu/pgy/keywords/history.md) | $0.04 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 / 次 |
| 按商品编号取小红书商城这件商品排在最前的一页买家评价：正文、评分、买的规格、晒图、点赞数 | [`xiaohongshu.shop.products.reviews.list`](../apis/xiaohongshu/shop/products/reviews/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 能取哪些信号？

按你要看的东西选接口。指数是平台算出的分，不是次数，不同平台的指数不能直接相比。

| 想看 | 接口 | 能拿到 |
| --- | --- | --- |
| 品牌热度 | `douyin.index.brands.history` | 品牌在抖音上逐日的搜索、内容、传播指数，起止日期自选 |
| 品类和关键词需求 | `douyin.index.keywords.history`、`wechat.index.keywords.history`、`xiaohongshu.pgy.keywords.history` | 抖音一次最多 5 个词逐日指数；微信指数近 30 天；小红书近约三个月 |
| 口碑和讨论 | `xiaohongshu.notes.search`、`weibo.posts.search` | 按品牌或产品搜笔记、微博，带互动数和发布时间 |
| 产品评价 | `xiaohongshu.shop.products.reviews.list` | 买家评价正文、评分、规格 |
| 热点 | `douyin.trends.list`、`weibo.trends.list` | 热搜榜和上升热点 |
| 营销投放 | `douyin.xingtu.creators.search`、`xiaohongshu.pgy.creators.search` | 星图、蒲公英达人的报价和合作 |

## 历史数据怎么办？

指数类接口直接给逐日历史（范围见上表）。帖子、笔记、评论是取数当下的样子：要做时间序列，就每天定时取一次、存下来。每次返回都带取数时间 `meta.fetched_at`，存下来就是一份带时间戳的面板数据。

本页讲的是怎么取数据，不构成任何投资建议。

## 接进研究流程

Python 用 SDK 定时跑，或者把 DataXAPI 接进 Claude、Cursor，说“取这 10 个品牌近 90 天的抖音品牌指数，画在一张图上”。返回字段所有平台一致，比平台原始 JSON 少 95% 的 token，AI 一次能读更多。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音巨量算数品牌指数趋势，$0.002 / 次
npx dataxapi call douyin.index.brands.history 'brand=泡泡玛特' 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z'

# 抖音巨量算数关键词热度趋势，$0.006 / 次
npx dataxapi call douyin.index.keywords.history 'since=2026-09-01T00:00:00Z' 'until=2026-09-30T00:00:00Z' 'keywords=咖啡,CityWalk'

# 微信指数，$0.1 / 次
npx dataxapi call wechat.index.keywords.history 'keyword=咖啡'
```

## 返回长什么样

`xiaohongshu.notes.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 谁再说小黄油美式是瑞幸仙品试… | 猫… | 48 | 21 | 5 | 2026-05-17 05:25 |
| 茉莉花香… | x… | 234 | 6 | 26 | 2026-07-12 02:06 |
| 生椰拿铁🥥… | 瘦… | 18 | 1 | 3 | 2026-06-25 06:50 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [小红书关键词搜索指数怎么查？能批量查吗](xiaohongshu-keyword-search-index.md)
- [中国社媒营销数据工具大全：巨量算数、蒲公英、星图、微信指数等官方工具和数据接口](chinese-social-media-marketing-data-tools.md)
- [中文社媒品牌监测怎么做？微博、抖音、小红书一起查](chinese-social-media-brand-monitoring.md)
- [小红书选品怎么查：哪些单品卖得好、买家怎么说](xiaohongshu-product-research.md)
- [社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？](api-response-too-many-tokens.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/chinese-social-media-alternative-data/
