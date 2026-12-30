# MCN 和品牌怎么批量给小红书博主选号、建达人库？

按蒲公英博主编号依次调 6 个接口，每个 $0.04 一次：资料和报价、合作成本、粉丝概览、粉丝画像、数据表现、核心数据趋势，拼成一行一个博主的表。编号从蒲公英博主搜索里取，失败不扣费。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主的合作成本：图文和视频的预估 CPM、预估互动单价、预估阅读单价、预估外溢进店单价等 | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主粉丝的质量：粉丝数和近 30 天净增，活跃粉丝、互动粉丝、阅读粉丝、购买粉丝各有多少等 | [`xiaohongshu.pgy.creators.followers.metrics`](../apis/xiaohongshu/pgy/creators/followers/metrics.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主的粉丝画像：性别、年龄、省份、城市、兴趣、设备各段的占比，和数据是哪一天的 | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主近 30 天或 90 天日常笔记或合作笔记的数据表现：笔记数和视频笔记数，曝光、阅读等 | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 选号常看的字段在哪？

先用蒲公英博主搜索 `xiaohongshu.pgy.creators.search` 按类目（`category`）、粉丝数（`followers_min`、`followers_max`）、报价（`rate_min`、`rate_max`）筛出一批编号，再按下表逐个取数。合作成本和核心数据趋势可以传 `tab=sponsored`，按合作笔记的表现算。

| 要看的 | 接口 |
| --- | --- |
| 粉丝数、类目、图文和视频报价、接不接单、签约机构、合作过的行业 | `xiaohongshu.pgy.creators.get`（完整档 `view=full`） |
| 预估 CPM、互动单价、阅读单价、外溢进店单价，优于同行 | `xiaohongshu.pgy.creators.costs.metrics` |
| 活跃、互动、阅读、购买粉丝占比 | `xiaohongshu.pgy.creators.followers.metrics` |
| 粉丝性别、年龄、地域、兴趣 | `xiaohongshu.pgy.creators.audience.get` |
| 曝光、阅读、互动中位数，互动率，爆文率 | `xiaohongshu.pgy.creators.metrics` |
| 逐日 CPM 和中位数走势 | `xiaohongshu.pgy.creators.costs.history` |

## 2 万个博主要花多少？

每个接口按次计费，单价写在每个接口页上，失败不扣费。2 万个博主每人调一次合作成本，就是 2 万次；只调需要的几个接口，按“博主数 × 接口数”算。数据都是蒲公英当天的数，建议按月重取。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“搜 50 个粉丝 5 万到 30 万的小红书母婴博主，每人取报价、合作口径的 CPM 和外溢进店单价、活跃粉丝占比，做成表”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search

# 小红书蒲公英博主详情，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主合作成本和数据概览，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.costs.metrics 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [小红书美妆护肤博主怎么批量筛：按类目、粉丝、报价、CPM、近期合作行业](xiaohongshu-beauty-skincare-creators.md)
- [怎么看小红书博主好不好联系、活不活跃？](xiaohongshu-creator-easy-to-reach-active.md)
- [小红书蒲公英达人页上的每个数据，API 都能取到吗？逐项对照](xiaohongshu-pgy-creator-page-fields.md)
- [怎么查小红书博主的 CPM、互动单价和阅读单价？](xiaohongshu-creator-cpm-cost.md)
- [怎么看一个小红书博主每天的涨粉、掉粉？](xiaohongshu-creator-follower-growth.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-kol-selection-api/
