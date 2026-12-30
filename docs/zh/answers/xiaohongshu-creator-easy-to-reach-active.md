# 怎么看小红书博主好不好联系、活不活跃？

1 次调用：xiaohongshu.pgy.creators.costs.metrics 一次 $0.04，返回邀约 48 小时回复率和蒲公英的“好联系”标记、近 7 天活跃天数和“活跃”标记，以及近 30 天发布了多少篇笔记。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按蒲公英博主编号取这位小红书博主的合作成本：图文和视频的预估 CPM、预估互动单价、预估阅读单价、预估外溢进店单价等 | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 看哪几个字段？

“好联系”“活跃”就是蒲公英博主页上邀约回复率、活跃天数旁边的那两个标记。

| 字段 | 是什么 |
| --- | --- |
| `invite_reply_rate` | 合作邀约 48 小时内回复的比例，0 到 1 |
| `easy_to_reach` | 蒲公英有没有标“好联系” |
| `active_days_7d` | 近 7 天活跃了几天 |
| `is_active` | 蒲公英有没有标“活跃” |
| `notes_30d` | 近 30 天发布的笔记数，日常和合作都算 |

## 怎么用来筛人？

批量选号时先排除 `invite_reply_rate` 低、近 7 天几乎不活跃的，省下来回邀约的时间；再看接不接合作，用博主详情 `xiaohongshu.pgy.creators.get` 的 `ext.accepts_sponsorship`（加 `view=full`）。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“这 40 个小红书博主（贴编号），列出邀约回复率、近 7 天活跃天数、近 30 天发笔记数，只留好联系又活跃的”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主合作成本和数据概览，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.costs.metrics 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主详情，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search

# 小红书蒲公英博主搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [小红书美妆护肤博主怎么批量筛：按类目、粉丝、报价、CPM、近期合作行业](xiaohongshu-beauty-skincare-creators.md)
- [怎么查小红书博主的 CPM、互动单价和阅读单价？](xiaohongshu-creator-cpm-cost.md)
- [蒲公英找博主的筛选条件，能用 API 调吗？](xiaohongshu-pgy-find-creator-filters-api.md)
- [蒲公英找博主的类目、擅长内容、人设、所在地能填哪些值？全表](xiaohongshu-pgy-filter-values.md)
- [MCN 和品牌怎么批量给小红书博主选号、建达人库？](xiaohongshu-kol-selection-api.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-creator-easy-to-reach-active/
