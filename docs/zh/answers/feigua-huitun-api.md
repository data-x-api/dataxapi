# 飞瓜数据、灰豚数据有 API 吗？价格多少，同类数据怎么用程序拿

灰豚数据的帮助中心写着“目前不提供任何api接口服务”，这一条更新于 2022 年 6 月 13 日；飞瓜数据的官网、价格页和帮助中心里没有查到公开的 API，卖的是网页会员，抖音版 ¥399 到 ¥4,399 一个月，集团版标价 ¥5,599/月、半年起购。要用程序取抖音的达人、粉丝画像、热门视频和商品，可以用 DataXAPI，按次付费，搜一次带报价的达人 $0.004，搜一次商品 $0.025。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按昵称里的词搜索星图上的抖音达人，可按粉丝数、预期 CPM（元）、性别筛选，按预期 CPM 从低到高排：星图达人编号等 | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 / 次 |
| 按星图达人编号取这位抖音达人的粉丝画像：性别、年龄、省份、城市、城市等级、兴趣、设备、人群等 | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 / 次 |
| 按星图达人编号取这位抖音达人近 30 天或 90 天视频的传播数据：视频数、播放中位数、平均点赞评论分享、互动率、完播率等 | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 / 次 |
| 按关键词取巨量算数给出的约 20 条高指数视频：文案、链接、作者昵称、点赞数、视频指数和分类 | [`douyin.index.videos.search`](../apis/douyin/index/videos/search.md) | $0.002 / 次 |
| 按关键词搜抖音商城的商品，可按综合、销量、价格从低到高或从高到低排：商品编号、标题、卡片价（人民币）、主图、店铺编号等 | [`douyin.shop.products.search`](../apis/douyin/shop/products/search.md) | $0.025 / 次 |
| 取快手小店当前热销的 50 个商品：标题、价格、图片和店铺编号 | [`kuaishou.shop.products.trending`](../apis/kuaishou/shop/products/trending.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 两家官网上是怎么写的？

2026 年 12 月 23 日，我们打开两家的首页、价格页、帮助中心和用户协议，逐项核对：

飞瓜没有写“不提供接口”，只是公开页面上查不到；灰豚那一条是 2022 年更新的，之后有没有变，页面上看不出来。要确认，问两家的客服：有没有接口、按什么计费、能取哪些字段。

|  | 飞瓜数据（抖音版） | 灰豚数据 |
| --- | --- | --- |
| 开放接口 | 首页、价格页、帮助中心都没有接口入口或文档 | 帮助中心“是否支持api接口？”一条（2022 年 6 月 13 日更新）写着：目前不提供任何api接口服务 |
| 卖什么 | 网页会员：达人、商品、SPU、直播、品牌、小店、视频的榜单和分析 | 网页会员：直播、带货视频、达人、商品分析，另有小程序和 App |
| 公开价格 | 运营版 ¥399/月，商家版 ¥1,299/月，品牌版 ¥4,399/月；集团版标价 ¥5,599/月，按半年起卖，一年 ¥53,750 | 登录后在“购买续费”里看，公开页面没有价格；抖音、小红书、快手的会员要分别买 |
| 导出 | 价格页把“所有功能及数据导出”写在集团版；带“结果导出”的有达人库、商品库、直播库等 | 页面右上角有导出按钮的，可以导成 Excel |
| 能不能自己写程序抓它的页面 | 用户协议写明：未经书面许可，不得用机器人、爬虫、脚本等抓取平台内容 | 帮助中心的常见问题里没有写这一项 |

## 你要的是榜单，还是能进系统的数据？

**要人看的分析**，比如今天哪个直播间卖得好、某个品牌这个月的趋势，是两家会员页面上的内容。

**要程序用的数据**，比如每天早上自动把 50 个达人的画像和近况写进飞书表格，或让 AI 助手随时查，会员页面接不上，需要的是数据接口。DataXAPI 给的是平台上公开的原始数据，榜单和判断由你自己或你的 AI 来做。

## 同类数据，用接口怎么拿？

左边是这两家会员里常用的栏目，右边是 DataXAPI 里能拿到的对应数据：

| 你在会员页面里看的 | 对应接口 | 给什么 | 单价 |
| --- | --- | --- | --- |
| 达人库、找达人 | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | 一次 20 位：粉丝数、植入和定制报价、预期播放、CPM、完播率、互动率，可按粉丝数和 CPM 筛 | $0.004 |
| 达人粉丝画像 | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | 性别、年龄、省市、城市等级、兴趣、人群、手机品牌、购买品类和金额 | $0.004 |
| 达人近况 | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | 近 30 或 90 天的播放中位数、平均点赞、互动率、完播率 | $0.004 |
| 涨粉趋势 | [`douyin.users.history`](../apis/douyin/users/history.md) | 近 7 或 30 天的互动和粉丝变化 | $0.002 |
| 热门视频、低粉爆款 | [`douyin.videos.trending`](../apis/douyin/videos/trending.md) | 低粉爆款、高点赞、高完播、高涨粉四个榜，带播放数和作者粉丝数 | $0.002 |
| 某个词下的热门视频 | [`douyin.index.videos.search`](../apis/douyin/index/videos/search.md) | 一次 20 条，带热度分和点赞 | $0.002 |
| 商品库 | [`douyin.shop.products.search`](../apis/douyin/shop/products/search.md) | 一次 10 件：标题、价格、店铺编号，可按销量排序 | $0.025 |
| 商品评价 | [`douyin.shop.products.reviews.list`](../apis/douyin/shop/products/reviews/list.md) | 买家评价原文 | $0.025 |
| 快手热卖榜 | [`kuaishou.shop.products.trending`](../apis/kuaishou/shop/products/trending.md) | 一次 50 件：标题、价格、店铺编号 | $0.002 |

## 真跑一次：给空气炸锅找达人和参考

2026 年 12 月 23 日，我们按一个真实的投放准备跑了 8 次调用，共 $0.047。注册送的 $0.1 试用，够照着跑两遍：

**找达人。** 名字里带“厨房”、粉丝 10 万到 100 万，一次回来 20 位，16 位有植入报价，从 ¥1,000 到 ¥50,000。81 万粉的有两位，一位报 ¥50,000，一位报 ¥1,000；后者的预期播放只有 3,152。只看粉丝数会选错人。

**看画像。** 其中一位 25.9 万粉的达人，粉丝 53% 是女性，31 到 40 岁占 47%，但 63% 在江苏。做全国铺货，这个地域比例就要打个问号；做华东本地门店，反而正合适。

**看货和内容。** 按销量排的前 10 款空气炸锅，价格从 ¥95.9 到 ¥376.05；“空气炸锅”下热度最高的视频是用它烤串，55 万赞。达人该拍什么，从这里就有了参考。

## 一个月要花多少？

按一个小团队的固定任务算：

不会写代码也能用。给 WorkBuddy、豆包这类助手[接上 DataXAPI](https://dataxapi.com/zh/mcp/?ref=gh-answers)，说：“每周一查这 50 位抖音达人的粉丝画像和近 30 天数据，和上周的表比，标出互动率跌了三成以上的。每次最多花 $0.5。”

| 固定任务 | 一个月调用 | 合计 |
| --- | --- | --- |
| 50 位达人，每周查画像和近况 | 50 × 2 × 4 = 400 次 | $1.6 |
| 10 个关键词，每天看热门视频 | 300 次 | $0.6 |
| 每天存一份低粉爆款榜 | 30 次 | $0.06 |
| 5 个品类词，每天看按销量排的商品 | 150 次 | $3.75 |
| **合计** | 880 次 | $6.01 |

## 接的时候容易踩的坑

**达人搜索按名字匹配，不按类目。** 搜“厨房”，会混进“厨房置物架”“厨房用品供应链”这种卖货号。多换几个词，再按报价和近 30 天播放筛掉不接单的。

**星图编号不是抖音号。** 画像、近况、报价都要用搜索结果里那串星图达人编号，直接填抖音号查不到。先搜一次，把编号存进表格，以后就不用再搜。

**不是每位达人都有全部数据。** 我们查的那位没有转化数据，还有 4 位没有植入报价。表里要留空，不要填 0，否则一算平均就偏了。

**找好卖的款，按销量排。** 搜商品时把 `sort` 写成 `most_sold`，卖得多的排在前面。

## DataXAPI 适合哪些活？

**适合：** 要把抖音、快手、小红书数据放进自己表格、系统或 AI 助手的团队；用量不固定、不想先付年费的团队。$10 起充，余额不过期，可以用支付宝。

蝉妈妈、千瓜、新榜的接口情况不一样，看[蝉妈妈、千瓜、新榜有 API 吗](https://dataxapi.com/zh/answers/chanmama-qiangua-newrank-api/?ref=gh-answers)；要拆对标账号的内容，看[批量提取抖音博主的口播文案](douyin-creator-videos-transcripts-bulk.md)；要快手的视频和热卖榜，看[快手数据接口有哪些](kuaishou-data-apis.md)；做小红书的，看[小红书低粉爆文怎么找](xiaohongshu-low-fan-viral-notes.md)。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音星图达人搜索，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# 抖音星图达人粉丝画像，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.audience.get 'id=6763236383382306828'

# 抖音星图达人传播数据，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.metrics 'id=6763236383382306828'

# 抖音星图达人搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out 结果.json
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

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-23。

- 灰豚数据：帮助中心，“是否支持api接口？”
- 飞瓜数据：抖音版价格页
- 飞瓜数据：帮助中心
- 飞瓜数据：用户协议

## 接着看

- [星图怎么批量筛达人、看报价](douyin-xingtu-creators-bulk-filter.md)
- [巨量星图有 API 接口吗？官方接口能查什么，查别的达人怎么办](douyin-xingtu-api.md)
- [星图怎么按 CPM 找达人？筛出 CPM 低的抖音达人](douyin-xingtu-find-creators-by-cpm.md)
- [抖音、小红书达人数据怎么批量取？KOL 资料、作品和报价](douyin-xiaohongshu-creator-data.md)
- [小红书蒲公英和星图的区别？两边的达人数据怎么对着看](xiaohongshu-pgy-vs-douyin-xingtu.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 教程：[查抖音商城商品的销量和价格，导出差评](../guides/douyin-product-sales-and-reviews.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/feigua-huitun-api/
