# 小红书美妆护肤博主怎么批量筛：按类目、粉丝、报价、CPM、近期合作行业

1 次搜索一页 20 位：xiaohongshu.pgy.creators.search 传 category=护肤（或“美妆”“面部保养”等）、industry=beauty、粉丝和报价范围，$0.04 一页，完整档带图文和视频报价、阅读和互动中位数；再用 xiaohongshu.pgy.creators.costs.metrics 取每位的预估 CPM。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主的合作成本：图文和视频的预估 CPM、预估互动单价、预估阅读单价、预估外溢进店单价等 | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 美妆护肤能用哪些类目和标签？

类目 `category`：美妆、整体妆容、唇妆、眼妆、美甲、底妆、美妆合集、香水、美妆其他、护肤、面部保养、面部清洁、护肤合集、护肤其他、个人护理、头发产品、身体护理、口腔护理、护理其他。要照这些原话填，“护肤品”“彩妆”会回 400。

擅长内容 `feature_tag` 里和护肤有关的有：成分解析、彩妆试色、仿妆、油皮、干皮、混合肌、敏感肌、痘痘肌、保湿补水、美白、淡斑、抗老、修复、祛痘祛闭口、隔离防晒、控油、眼部护理等。近期合作行业用 `industry=beauty`（美妆个护）。

## 一份 100 人的名单怎么出？

例如 `category=护肤`、`feature_tag=敏感肌`、`followers_min=10000`、`followers_max=100000`、`rate_max=5000`、`exclude=both`、`sort=lowest_read_cost_image`，翻 5 页就是 5 次搜索；再对 100 位各取一次 `xiaohongshu.pgy.creators.costs.metrics`，每次 $0.04，看图文和视频的预估 CPM 和互动单价各优于多少同行。失败不扣费。

## 所有可填的值在哪？

四个字典参数的全部取值见“蒲公英找博主的类目、擅长内容、人设、所在地能填哪些值”一页。预估 CPM 是蒲公英自己估的数，只作参考。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“在蒲公英找敏感肌护肤博主：粉丝 1 万到 10 万、图文报价 5000 以内、剔除低活跃和掉粉的，按图文阅读单价从低到高取 100 位，做成表”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search

# 小红书蒲公英博主合作成本和数据概览，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.costs.metrics 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主详情，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么看小红书博主好不好联系、活不活跃？](xiaohongshu-creator-easy-to-reach-active.md)
- [怎么查小红书博主的 CPM、互动单价和阅读单价？](xiaohongshu-creator-cpm-cost.md)
- [蒲公英找博主的筛选条件，能用 API 调吗？](xiaohongshu-pgy-find-creator-filters-api.md)
- [蒲公英找博主的类目、擅长内容、人设、所在地能填哪些值？全表](xiaohongshu-pgy-filter-values.md)
- [MCN 和品牌怎么批量给小红书博主选号、建达人库？](xiaohongshu-kol-selection-api.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-beauty-skincare-creators/
