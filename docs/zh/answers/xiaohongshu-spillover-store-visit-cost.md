# 小红书“外溢进店单价”是什么，怎么查？

外溢进店单价是蒲公英估的、投一篇笔记平均每带来 1 位进店访客的花费：用 xiaohongshu.pgy.creators.costs.metrics 传博主编号和 tab=sponsored，一次 $0.04，返回图文和视频各自的外溢进店单价和优于多少同行。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按蒲公英博主编号取这位小红书博主的合作成本：图文和视频的预估 CPM、预估互动单价、预估阅读单价、预估外溢进店单价等 | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主最近 30 天或 90 天每天的核心数据：CPM、CPE（互动单价）、CPV（阅读单价）等 | [`xiaohongshu.pgy.creators.costs.history`](../apis/xiaohongshu/pgy/creators/costs/history.md) | $0.04 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## “外溢进店”指什么？

读者看了笔记，没有直接点笔记里的链接，而是自己去搜、进了店铺：这类被笔记带去的进店就是“外溢进店”。它衡量的是种草笔记带货的那一段，品牌做电商转化时最关心。

返回里 `video_shop_visit_cost` 和 `image_shop_visit_cost` 是单价，`median_shop_visits` 是单篇笔记带来的进店人数中位数。博主近期没有带来进店的，单价为 null。

## 为什么要用合作口径？

外溢进店主要发生在商单笔记上，日常口径常常是空的。`tab=sponsored` 按合作笔记的表现算，更接近你真投之后的效果。想看它每天怎么变，用核心数据趋势 `xiaohongshu.pgy.creators.costs.history`。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“找 20 个做美妆的小红书博主，取合作口径的外溢进店单价，挑出最便宜的 5 个”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主合作成本和数据概览，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.costs.metrics 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主核心数据趋势，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.costs.history 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search

# 小红书蒲公英博主搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么查小红书博主的 CPM、互动单价和阅读单价？](xiaohongshu-creator-cpm-cost.md)
- [小红书美妆护肤博主怎么批量筛：按类目、粉丝、报价、CPM、近期合作行业](xiaohongshu-beauty-skincare-creators.md)
- [小红书博主的 CPM 每天怎么变？蒲公英核心数据趋势怎么拿](xiaohongshu-creator-cpm-trend.md)
- [怎么看小红书博主好不好联系、活不活跃？](xiaohongshu-creator-easy-to-reach-active.md)
- [蒲公英找博主的筛选条件，能用 API 调吗？](xiaohongshu-pgy-find-creator-filters-api.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-spillover-store-visit-cost/
