# 小红书博主的 CPM 每天怎么变？蒲公英核心数据趋势怎么拿

用 xiaohongshu.pgy.creators.costs.history，传蒲公英博主编号，一次 $0.04：返回近 30 天或 90 天每天的 CPM、CPE、CPV、外溢进店单价和单篇笔记曝光、阅读、互动中位数，以及整段的汇总，可看日常或合作口径。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按蒲公英博主编号取这位小红书博主最近 30 天或 90 天每天的核心数据：CPM、CPE（互动单价）、CPV（阅读单价）等 | [`xiaohongshu.pgy.creators.costs.history`](../apis/xiaohongshu/pgy/creators/costs/history.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主的合作成本：图文和视频的预估 CPM、预估互动单价、预估阅读单价、预估外溢进店单价等 | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主近 30 天或 90 天日常笔记或合作笔记的数据表现：笔记数和视频笔记数，曝光、阅读等 | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 怎么选范围？

参数都可以只填编号：`window` 传 `30d` 或 `90d`，默认 30 天；`tab` 传 `everyday`（日常笔记，默认）或 `sponsored`（合作笔记）。和蒲公英博主页“核心指标”趋势图是同一组数，`points` 一天一项、从早到晚。博主在所选口径下没有笔记数据时返回查不到。

## 能看出什么？

CPM 一路走高，说明最近笔记的曝光在掉，同样的报价买到的更少；某几天中位数突然跳高，往往是一篇爆文进出了统计周期。谈价、定投放时间前看一眼最近 30 天的走势。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“画出这个小红书博主（贴编号）近 90 天合作口径的 CPM 曲线，告诉我现在是贵还是便宜”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主核心数据趋势，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.costs.history 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主合作成本和数据概览，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.costs.metrics 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主数据表现，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.metrics 'id=5c0017ef6b58b740c92463fb'
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么查小红书博主的 CPM、互动单价和阅读单价？](xiaohongshu-creator-cpm-cost.md)
- [MCN 和品牌怎么批量给小红书博主选号、建达人库？](xiaohongshu-kol-selection-api.md)
- [小红书蒲公英达人页上的每个数据，API 都能取到吗？逐项对照](xiaohongshu-pgy-creator-page-fields.md)
- [小红书美妆护肤博主怎么批量筛：按类目、粉丝、报价、CPM、近期合作行业](xiaohongshu-beauty-skincare-creators.md)
- [怎么看小红书博主好不好联系、活不活跃？](xiaohongshu-creator-easy-to-reach-active.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-creator-cpm-trend/
