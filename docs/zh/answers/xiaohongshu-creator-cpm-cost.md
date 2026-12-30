# 怎么查小红书博主的 CPM、互动单价和阅读单价？

用 xiaohongshu.pgy.creators.costs.metrics，传蒲公英博主编号，一次 $0.04：返回蒲公英“合作成本”里图文和视频的预估 CPM、预估互动单价、预估阅读单价、预估外溢进店单价，每项都带优于多少同行。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按蒲公英博主编号取这位小红书博主的合作成本：图文和视频的预估 CPM、预估互动单价、预估阅读单价、预估外溢进店单价等 | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主最近 30 天或 90 天每天的核心数据：CPM、CPE（互动单价）、CPV（阅读单价）等 | [`xiaohongshu.pgy.creators.costs.history`](../apis/xiaohongshu/pgy/creators/costs/history.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 返回什么？

和蒲公英博主页“数据概览”里的合作成本是同一组数。单价是人民币元，蒲公英没估出来的为 null；“优于同行”是 0 到 1 的比例，0.84 就是比 84% 的同类博主便宜。

| 字段 | 是什么 |
| --- | --- |
| `image_cpm`、`video_cpm` | 预估 CPM：每千次曝光的花费 |
| `image_cpe`、`video_cpe` | 预估互动单价：每次点赞、收藏、评论等互动的花费 |
| `image_read_cost`、`video_read_cost` | 预估阅读单价 |
| `image_shop_visit_cost`、`video_shop_visit_cost` | 预估外溢进店单价：笔记带来的每一位进店访客的花费 |
| `…_percentile` | 每项单价优于多少同类博主 |
| `median_impressions`、`median_reads`、`median_engagements` | 单篇笔记曝光、阅读、互动的中位数 |

## 日常笔记和合作笔记的单价为什么不一样？

蒲公英按两种口径算：`tab` 传 `everyday` 用日常笔记的表现算，传 `sponsored` 用合作笔记（商单）的表现算。商单通常不如日常笔记跑得好，所以合作口径的单价往往更贵，更接近真实投放；评估“按报价投这个人值不值”时看 `sponsored`。

同一次返回里还有近 30 天粉丝增长率、邀约 48 小时回复率、近 7 天活跃天数、内容类型占比和合作过的行业。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“这 10 个小红书博主（贴编号），按合作口径列出视频 CPM、互动单价和外溢进店单价，按 CPM 从低到高排”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主合作成本和数据概览，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.costs.metrics 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主核心数据趋势，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.costs.history 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主详情，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [小红书美妆护肤博主怎么批量筛：按类目、粉丝、报价、CPM、近期合作行业](xiaohongshu-beauty-skincare-creators.md)
- [怎么看小红书博主好不好联系、活不活跃？](xiaohongshu-creator-easy-to-reach-active.md)
- [蒲公英找博主的筛选条件，能用 API 调吗？](xiaohongshu-pgy-find-creator-filters-api.md)
- [蒲公英找博主的类目、擅长内容、人设、所在地能填哪些值？全表](xiaohongshu-pgy-filter-values.md)
- [MCN 和品牌怎么批量给小红书博主选号、建达人库？](xiaohongshu-kol-selection-api.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-creator-cpm-cost/
