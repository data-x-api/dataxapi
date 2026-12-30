# 怎么看一个小红书博主每天的涨粉、掉粉？

用 xiaohongshu.pgy.creators.followers.history，传蒲公英博主编号，一次 $0.04：返回最近 30 天或 60 天每天的粉丝总数，以及这段时间净增多少、涨了百分之几。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按蒲公英博主编号取这位小红书博主最近 30 天或 60 天每天的粉丝数，以及这段时间净增多少、涨了百分之几 | [`xiaohongshu.pgy.creators.followers.history`](../apis/xiaohongshu/pgy/creators/followers/history.md) | $0.04 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主的粉丝画像：性别、年龄、省份、城市、兴趣、设备各段的占比，和数据是哪一天的 | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 返回什么？

数据来自小红书蒲公英博主主页的“粉丝趋势”，和你在蒲公英后台看到的是同一条曲线。

| 字段 | 是什么 |
| --- | --- |
| `points` | 逐日的粉丝总数，一天一项，从早到晚 |
| `gained` | 这段时间净增粉丝数，掉粉时为负 |
| `growth` | 净增占开始时粉丝数的比例，0.01 是涨了 1% |
| `days` | 统计了多少天：`window` 传 `30d` 或 `60d`，默认 30 天 |

## 能用来看什么？

选博主前看他是不是还在涨；某一天突然涨很多或掉很多，往往是一条爆文、一次活动，或者刷粉、清粉；投放后对比投放前后的涨粉。

博主编号从蒲公英博主搜索 `xiaohongshu.pgy.creators.search` 的结果里取。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“找 5 个做咖啡的小红书博主，把他们近 30 天的涨粉做成一张表，标出突然涨粉的日子”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主粉丝趋势，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.followers.history 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search

# 小红书蒲公英博主详情，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么看小红书博主的粉丝是不是真粉？活跃、阅读、购买粉丝怎么查](xiaohongshu-creator-follower-quality.md)
- [蒲公英找博主的类目、擅长内容、人设、所在地能填哪些值？全表](xiaohongshu-pgy-filter-values.md)
- [MCN 和品牌怎么批量给小红书博主选号、建达人库？](xiaohongshu-kol-selection-api.md)
- [小红书美妆护肤博主怎么批量筛：按类目、粉丝、报价、CPM、近期合作行业](xiaohongshu-beauty-skincare-creators.md)
- [怎么看小红书博主好不好联系、活不活跃？](xiaohongshu-creator-easy-to-reach-active.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-creator-follower-growth/
