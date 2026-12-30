# 蒲公英找博主的筛选条件，能用 API 调吗？

能，1 个接口：xiaohongshu.pgy.creators.search 收找博主广场上的筛选条件，粉丝数、报价、预估 CPM、阅读和互动中位数、类目、擅长内容、人设、所在地、性别、粉丝性别和年龄、近期合作行业都能筛，有 18 种排序，每页 20 位、$0.04。搜索词可以不填，只按条件找。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |
| 给一个蒲公英博主编号，取蒲公英推荐的和他相似的小红书博主：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.related`](../apis/xiaohongshu/pgy/creators/related.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主的合作成本：图文和视频的预估 CPM、预估互动单价、预估阅读单价、预估外溢进店单价等 | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 能按哪些条件筛？

条件可以一起用，都不填就是只按搜索词 `query` 找。

| 找博主广场上的筛选 | 参数 |
| --- | --- |
| 粉丝数 | `followers_min`、`followers_max` |
| 报价 | `rate_min`、`rate_max`，人民币元：默认是图文笔记的，`type=video` 时是视频笔记的 |
| 预估 CPM | `cpm_min`、`cpm_max`，同上 |
| 主做图文还是视频 | `type`：`image`、`video` |
| 日常笔记阅读、互动中位数 | `median_reads_min`、`median_engagements_min` |
| 合作笔记阅读中位数 | `sponsored_median_reads_min` |
| 博主类目、擅长内容、人设、所在地 | `category`、`feature_tag`、`persona`、`location` |
| 博主性别 | `gender`：`female`、`male` |
| 粉丝性别、粉丝年龄段 | `audience_gender`、`audience_age`（`under_18`、`18_24`、`25_34`、`35_44`、`over_44`） |
| 近期合作行业 | `industry`：10 个固定值，如 `beauty` 美妆个护、`mother_baby` 母婴、`food_drink` 食品饮料 |
| 剔除低活跃、掉粉的博主 | `exclude`：`low_active`、`follower_drop`、`both` |

## 类目、人设、所在地怎么写？

照蒲公英广场上的原话写，一级或二级都行，如类目“护肤”、擅长内容“vlog”、人设“妈妈”、所在地“杭州”。只收蒲公英字典里有的值，写错会回 400，告诉你哪个参数不对。

## 能怎么排序？

`sort` 有 18 种：默认 `relevance`；`most_followers`；`lowest_rate`、`highest_rate`；日常笔记的 `most_reads`、`most_engagements`、`most_impressions`；合作笔记的 `most_sponsored_reads`、`most_sponsored_engagements`、`most_sponsored_impressions`；`most_shop_visits`（外溢进店）；`lowest_read_cost_image`、`lowest_read_cost_video`（阅读单价）；`highest_reply_rate`（邀约回复率）；`fastest_growth`（涨粉）；`most_active_followers`；`most_thousand_like_notes`；`highest_completion_rate`（视频完播率）。

## 哪些筛选用不了？

回复率不能设下限，只能按 `sort=highest_reply_rate` 排；广场上的优质、潜力这类标记，相似博主，粉丝所在地，个人或机构签约，这几项不能筛。找相似博主用 `xiaohongshu.pgy.creators.related`。

一次搜索最多翻到前 5000 位博主（250 页）。要更多，就把条件分细，比如按所在地或粉丝区间分几次搜。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“在蒲公英找杭州的母婴博主，粉丝 5 万到 30 万，粉丝以 25 到 34 岁女性为主，剔除掉粉的，按图文报价从低到高列 40 个”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search

# 小红书蒲公英博主详情，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英相似博主，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.related 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [小红书美妆护肤博主怎么批量筛：按类目、粉丝、报价、CPM、近期合作行业](xiaohongshu-beauty-skincare-creators.md)
- [怎么看小红书博主好不好联系、活不活跃？](xiaohongshu-creator-easy-to-reach-active.md)
- [怎么查小红书博主的 CPM、互动单价和阅读单价？](xiaohongshu-creator-cpm-cost.md)
- [蒲公英找博主的类目、擅长内容、人设、所在地能填哪些值？全表](xiaohongshu-pgy-filter-values.md)
- [MCN 和品牌怎么批量给小红书博主选号、建达人库？](xiaohongshu-kol-selection-api.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-pgy-find-creator-filters-api/
