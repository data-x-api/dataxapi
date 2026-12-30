# 怎么找和某个小红书博主相似的博主？

用 xiaohongshu.pgy.creators.related，传一个蒲公英博主编号，返回蒲公英推荐的相似博主，一次 4 位、$0.04，可以翻页，通常共几位到几十位；每位带编号、昵称、小红书号、类目、粉丝数和报价。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 给一个蒲公英博主编号，取蒲公英推荐的和他相似的小红书博主：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.related`](../apis/xiaohongshu/pgy/creators/related.md) | $0.04 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主最近 30 天或 60 天每天的粉丝数，以及这段时间净增多少、涨了百分之几 | [`xiaohongshu.pgy.creators.followers.history`](../apis/xiaohongshu/pgy/creators/followers/history.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 怎么用最省事？

先用蒲公英博主搜索 `xiaohongshu.pgy.creators.search` 按关键词找到一位你满意的博主，再用这个接口按“相似”往外扩。这和蒲公英博主主页下方的“相似博主推荐”是同一份推荐。

蒲公英一页只给 4 位，所以一次 4 位；返回里有下一页的游标，翻到没有为止。

## 拿到之后还能查什么？

每位博主的编号可以直接传给：博主资料和报价 `xiaohongshu.pgy.creators.get`、粉丝画像 `xiaohongshu.pgy.creators.audience.get`、涨粉趋势 `xiaohongshu.pgy.creators.followers.history`、数据表现 `xiaohongshu.pgy.creators.metrics`。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“以这个小红书博主为标杆（贴编号），找 12 位相似博主，按粉丝数和图文报价排个表”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英相似博主，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.related 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search

# 小红书蒲公英博主详情，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英相似博主连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.related 'id=5c0017ef6b58b740c92463fb' --pages 5 --max-spend 0.2 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么看一个小红书博主每天的涨粉、掉粉？](xiaohongshu-creator-follower-growth.md)
- [蒲公英找博主的筛选条件，能用 API 调吗？](xiaohongshu-pgy-find-creator-filters-api.md)
- [蒲公英找博主的类目、擅长内容、人设、所在地能填哪些值？全表](xiaohongshu-pgy-filter-values.md)
- [小红书美妆护肤博主怎么批量筛：按类目、粉丝、报价、CPM、近期合作行业](xiaohongshu-beauty-skincare-creators.md)
- [怎么看小红书博主好不好联系、活不活跃？](xiaohongshu-creator-easy-to-reach-active.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/find-similar-xiaohongshu-creators/
