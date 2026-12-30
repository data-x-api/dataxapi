# 小红书选品怎么查：哪些单品卖得好、买家怎么说

1 个品类词约 $0.14：xiaohongshu.shop.products.search 查商品的价格和已售件数，xiaohongshu.shop.products.reviews.list 取前 5 件的买家评价，xiaohongshu.notes.search 看这个词下的笔记。每次都是 $0.02。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页小红书商城的商品：标题、现价和原价（人民币）、已售件数、图片、店铺 | [`xiaohongshu.shop.products.search`](../apis/xiaohongshu/shop/products/search.md) | $0.02 / 次 |
| 按商品编号取小红书商城这件商品排在最前的一页买家评价：正文、评分、买的规格、晒图、点赞数 | [`xiaohongshu.shop.products.reviews.list`](../apis/xiaohongshu/shop/products/reviews/list.md) | $0.02 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 一个词取什么

拿帽子、围巾这样的词试试。一次跑完：`dataxapi run products platform=xiaohongshu query=帽子 products=5 --out hats.csv`，写出前 5 件商品的买家评价，带商品名和价格，$0.12。

| 接口 | 给什么 | 每页 |
| --- | --- | --- |
| `xiaohongshu.shop.products.search` | 标题、现价和原价（人民币）、已售件数（`metrics.sold`）、图片、店铺 | 约 20 件 |
| `xiaohongshu.shop.products.reviews.list` | 正文、评分、买的规格、晒图；传商品的 `id` | 约 12 条，只有第一页 |
| `xiaohongshu.notes.search` | 这个词下的笔记：标题、正文、点赞、收藏、评论、分享 | 约 20 篇 |

## 一种看表的办法

这是我们的建议，不是定论。可以让 AI 按这几条排：“这些词分别列出已售件数、价格区间、笔记收藏情况，以及评价里反复出现的抱怨。”

| 看到 | 可能说明 |
| --- | --- |
| 已售高，笔记收藏也多 | 需求验证过了，竞争也实在：去评价里找空位 |
| 笔记收藏多，商品卖得少 | 有人感兴趣，还没找到合适的可买 |
| 几件商品都被同一件事抱怨 | 你的版本可以改的地方 |

## 多少钱，要知道的

一个词：1 次商品搜索、5 次评价、1 次笔记搜索，7 次调用，$0.14。10 个词 $1.4。商品多翻一页，每个词加 $0.02。

已售件数是读取时搜索卡片上显示的数，不是某段时间的销量：隔一周再取一次相减，大致是这一周卖了多少。结果里没有商品链接，也没有总评分和评价数。这里只含小红书商城的商品，不含跳到别处成交的。DataXAPI 只读公开数据。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书商品搜索，$0.02 / 次
npx dataxapi call xiaohongshu.shop.products.search 'query=防晒霜'

# 小红书商品评价，$0.02 / 次
npx dataxapi call xiaohongshu.shop.products.reviews.list 'id=67bc0378a2e72600153d3ed1'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 小红书商品搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.shop.products.search 'query=防晒霜' --pages 5 --max-spend 0.1 --out 结果.json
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

- [用户口碑怎么批量取？小红书、抖音评论和电商评价](product-reviews-chinese-social-media.md)
- [用中国社媒数据做投研（另类数据）：能取哪些信号，怎么取](chinese-social-media-alternative-data.md)
- [小红书笔记搜索排名怎么批量查](xiaohongshu-search-rank-tracking.md)
- [DataXAPI 和阿里的 DataX 是一回事吗](dataxapi-is-not-datax.md)
- [DeepSeek 能查抖音、小红书、公众号的数据吗？让它真的调接口的两种接法](deepseek-social-media-data.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-product-research/
