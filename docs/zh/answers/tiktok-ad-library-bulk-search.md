# TikTok 广告资料库怎么批量查

50 个词各翻 5 页约 3,000 条广告，$0.5：tiktok.ads.search 一页 12 条、$0.002，tiktok.ads.get 补落地页，tiktok.creative_center.ads.search 看某个国家的热门广告。广告库收的是在欧洲投放的广告；热门广告是另一份数据。DataXAPI 有 30 多个TikTok接口，一次 $0.001 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词或广告主名字搜 TikTok 公开广告库（欧洲地区投放的广告）：广告主、标题、视频和图片素材等 | [`tiktok.ads.search`](../apis/tiktok/ads/search.md) | $0.002 / 次 |
| 按编号或链接取 TikTok 公开广告库里的一条广告：广告主、标题、视频和图片素材、落地页、首次和最近一次展示的时间等 | [`tiktok.ads.get`](../apis/tiktok/ads/get.md) | $0.002 / 次 |
| 按关键词搜 TikTok 创意中心的热门广告（Top Ads）：广告视频、文案、品牌名、点赞数、时长、投放目标 | [`tiktok.creative_center.ads.search`](../apis/tiktok/creative_center/ads/search.md) | $0.002 / 次 |
| 按编号取 TikTok 创意中心的一条热门广告（Top Ads）：广告视频、文案、品牌名、落地页、点赞数、评论数、分享数等 | [`tiktok.creative_center.ads.get`](../apis/tiktok/creative_center/ads/get.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 两份不同的数据

广告库是投放过什么的透明度记录，热门广告是表现好的素材展示。按你想知道什么来选。

| 对比 | 广告库 | 热门广告 |
| --- | --- | --- |
| 接口 | `tiktok.ads.search` | `tiktok.creative_center.ads.search` |
| 哪里的 | 在欧洲投放的广告 | 一次看一个国家，用 `region`；不写是美国 |
| 怎么筛 | `query`，新的在前，一页 12 条 | `query`、`window`（`7d`、`30d`、`180d`）、`sort`（`relevance`，或 `popular` 按点赞），一页 20 条 |
| 日期 | `first_shown_at`、`last_shown_at` | 没有 |
| 结果里有 | 广告主、标题、图片、链接。加 `view=full` 多 `videos`、`ext.audience_range`、`ext.category` | 文案、品牌名、链接。加 `view=full` 多 `videos`、`ext.likes`、`ext.duration`、`ext.objective` |

## TikTok 自己有什么

广告库的 FAQ 写着：不用 TikTok 账号就能搜；收录 2022 年 10 月 1 日及之后发布、至少有一次展示的广告；广告在最后一次展示后保留一年。页面上一次搜一个。

要批量，TikTok 有 Commercial Content API：填表申请，页面写 2 个工作日内回复；它写着现阶段只含欧盟国家的数据。创意中心的页面不登录时只显示几条广告，要看全部得登录，页面还注明展示的只限广告主授权的广告。以上都是 2026-11-04 读取。

## 批量查，三步

1. 搜。`dataxapi call tiktok.ads.search query=sneakers --pages 5 --max-spend 0.01 --out ads.json`，每个词跑一次。要表格：`dataxapi run ads platforms=tiktok query=sneakers pages=3 --out ads.csv`，3 次调用，$0.006。

2. 看要紧的。`tiktok.ads.get` 传广告的 `id` 或广告库链接，多一个 `landing_url`；加 `view=full` 多 `videos`、`ext.regions`、`ext.objective`。

3. 看什么表现好。`tiktok.creative_center.ads.search` 带 `region`、`window=30d`、`sort=popular`、`view=full`，每个国家每个词一次。`tiktok.creative_center.ads.get` 多落地页；加 `view=full` 多 `ext.comments`、`ext.shares`、`ext.regions`。

| 要做的 | 调用 | 合计 |
| --- | --- | --- |
| 广告库 50 个词各 5 页 | 250 × $0.002 | $0.5 |
| 其中 100 条的详情 | 100 × $0.002 | $0.2 |
| 热门广告 10 个词、5 个国家，各一页，约 1,000 条 | 50 × $0.002 | $0.1 |

## 要知道的

加 `view=full` 才有的几项：`ext.audience_range` 是触达人数的档位，按广告库的原文，它没给就是 null；`videos` 的地址会过期，读到后尽快用；`ext.objective` 是平台自己的代号。用大白话问 AI：“在 TikTok 广告库搜这 5 个品牌，按最近投放排，把标题按承诺的卖点分组。”

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok 广告库搜索，$0.002 / 次
npx dataxapi call tiktok.ads.search 'query=running shoes'

# TikTok 广告库广告详情，$0.002 / 次
npx dataxapi call tiktok.ads.get 'id=1871655924410641'

# TikTok 创意中心热门广告搜索，$0.002 / 次
npx dataxapi call tiktok.creative_center.ads.search 'query=sneakers'

# TikTok 广告库搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call tiktok.ads.search 'query=running shoes' --pages 5 --max-spend 0.01 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [TikTok Commercial Content Library：FAQ](https://library.tiktok.com/faq)
- [TikTok for Developers：Commercial Content API](https://developers.tiktok.com/products/commercial-content-api)
- [TikTok 创意中心：Top Ads](https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en)

## 接着看

- 各平台一张表：[竞品广告查询接口：Meta（Facebook、Instagram）、Google、TikTok、LinkedIn 广告库](../data-types/ads.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/tiktok-ad-library-bulk-search/
