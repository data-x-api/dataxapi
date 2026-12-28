# 星图怎么批量筛达人、看报价

搜 30 页约 600 位达人，$0.12：douyin.xingtu.creators.search 加 view=full，每页 $0.004，带粉丝、类目和两档报价；入围的再用 douyin.xingtu.creators.metrics（$0.004）和 douyin.xingtu.creators.rates.get（$0.04）细看。搜索按昵称里的词匹配，类目要你自己筛。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按昵称里的词搜索星图上的抖音达人，可按粉丝数、预期 CPM（元）、性别筛选，按预期 CPM 从低到高排：星图达人编号等 | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 / 次 |
| 按星图达人编号取这位抖音达人近 30 天或 90 天视频的传播数据：视频数、播放中位数、平均点赞评论分享、互动率、完播率等 | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 / 次 |
| 按星图达人编号取这位达人各种合作形式的报价和结算方式 | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 / 次 |
| 按星图达人编号取这位抖音达人在星图上的资料：昵称、所在地、内容类目、粉丝数、性别 | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 / 次 |
| 按星图达人编号取这位抖音达人的粉丝画像：性别、年龄、省份、城市、城市等级、兴趣、设备、人群等 | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 星图自己怎么写

手动的话，账号认证后在达人广场找达人。它的《新客户入驻必读手册》（2026-11-04 读取）写着：未完成资质认证的客户只能看 5 位达人；10 万粉以下的达人只支持按星图 ID 搜索；榜单数据可以在“找达人 → 榜单”点“导出数据”下载，有次数限制，超出后 24 小时再试。下面的做法是用程序留一张表，一把 Key，不用登录你的星图。

## 从一大批筛到入围

1. 收集。搜索匹配的是昵称，不是内容，所以用达人会放进昵称的词，比如美食、穿搭：`dataxapi call douyin.xingtu.creators.search query=美食 view=full --pages 3 --max-spend 0.012 --out creators.json`，每页 20 位。再自己按 `categories`、`subcategories`、`location`、`metrics.followers` 筛，加 `view=full` 后还能按 `ext.rate_integrated`、`ext.rate_custom`、`ext.expected_views` 筛。

先粗筛：`ext.rate_integrated` ÷ `ext.expected_views` × 1,000 就是预期千次播放的价钱。手里已有一批星图编号，`douyin.xingtu.creators.get` 的 `ids` 一次不超过 50 个，每次 $0.004，加 `view=full` 给同样的两档报价和预估播放数。

2. 看表现。`douyin.xingtu.creators.metrics` 可选 `window=30d` 或 `90d`，给 `median_views`、`average_likes`、`average_comments`、`average_shares`、`engagement_rate`、`completion_rate`，以及在同类达人里的位置，还有预期的 `cpm_integrated`、`cpm_custom`、`cpe_integrated`、`cpe_custom`。

3. 看完整报价。`douyin.xingtu.creators.rates.get` 给 `rates`，每条有 `name`、`amount`、`settlement`，`open` 说明现在接不接这种合作，货币看 `currency`。没有固定价的合作形式，`amount` 是 null。

## 报价字段对应什么

星图公告写着：2026 年 8 月 18 日起，短视频一口价整合成植入视频和定制视频两种报价；没有更新的达人沿用历史报价，原 21-60 秒沿用为植入，原 60 秒以上沿用为定制。所以 `ext.rate_integrated`（加 `view=full` 才有）、`cpm_integrated`、`cpe_integrated` 对应植入视频，`ext.rate_custom`（加 `view=full` 才有）、`cpm_custom`、`cpe_custom` 对应定制视频。

## 多少钱，要知道的

三行合计 $1.12。用大白话跟 AI 说：“在星图搜美食、探店，各翻 3 页。留下 10 万到 100 万粉的美食达人。按预期千次播放的价钱排，取前 50 位近 30 天的数据，再取其中表现好的 20 位的完整报价。”

星图达人编号不是抖音账号编号，搜索结果里也没有 `account_id` 和 `username`：用 `douyin.xingtu.creators.get` 传单个 `id` 才有。这里的 CPM、CPE 是预期值，不是投放后的结果。粉丝画像用 `douyin.xingtu.creators.audience.get`，$0.004。这里不能下单。

| 要做的 | 调用 | 合计 |
| --- | --- | --- |
| 10 个词各 3 页，约 600 位 | 30 × $0.004 | $0.12 |
| 其中 50 位的传播数据 | 50 × $0.004 | $0.2 |
| 20 位的完整报价 | 20 × $0.04 | $0.8 |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音星图达人搜索，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# 抖音星图达人传播数据，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.metrics 'id=6763236383382306828'

# 抖音星图达人商业报价，$0.04 / 次
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# 抖音星图达人搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-04。

- [星图帮助中心：新客户入驻必读手册](https://www.xingtu.cn/help-center/demander/109046)
- [星图帮助中心：指派一口价报价升级](https://www.xingtu.cn/help-center/author/208549)

## 接着看

- [巨量星图有 API 接口吗？官方接口能查什么，查别的达人怎么办](douyin-xingtu-api.md)
- [星图怎么按 CPM 找达人？筛出 CPM 低的抖音达人](douyin-xingtu-find-creators-by-cpm.md)
- [100 万粉丝的星图报价怎么查？按粉丝段批量查抖音达人报价](douyin-xingtu-rates-by-followers.md)
- [小红书蒲公英和星图的区别？两边的达人数据怎么对着看](xiaohongshu-pgy-vs-douyin-xingtu.md)
- [抖音、小红书达人数据怎么批量取？KOL 资料、作品和报价](douyin-xiaohongshu-creator-data.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-xingtu-creators-bulk-filter/
