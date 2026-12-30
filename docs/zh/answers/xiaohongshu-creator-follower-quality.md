# 怎么看小红书博主的粉丝是不是真粉？活跃、阅读、购买粉丝怎么查

用 xiaohongshu.pgy.creators.followers.metrics，传蒲公英博主编号，一次 $0.04：返回粉丝数、近 30 天净增，以及活跃粉丝、互动粉丝、阅读粉丝、购买粉丝各有多少、占全部粉丝的比例和超过了多少同类博主。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按蒲公英博主编号取这位小红书博主粉丝的质量：粉丝数和近 30 天净增，活跃粉丝、互动粉丝、阅读粉丝、购买粉丝各有多少等 | [`xiaohongshu.pgy.creators.followers.metrics`](../apis/xiaohongshu/pgy/creators/followers/metrics.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主的粉丝画像：性别、年龄、省份、城市、兴趣、设备各段的占比，和数据是哪一天的 | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主最近 30 天或 60 天每天的粉丝数，以及这段时间净增多少、涨了百分之几 | [`xiaohongshu.pgy.creators.followers.history`](../apis/xiaohongshu/pgy/creators/followers/history.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 这几种粉丝怎么理解？

每种都有 `…_share`（占全部粉丝的比例，0 到 1），前三种还有 `…_percentile`（超过了多少同类博主）。

| 字段 | 是什么 |
| --- | --- |
| `active_followers` | 近 28 天在小红书上活跃过的粉丝 |
| `engaged_followers` | 近 30 天和他的笔记有过互动的粉丝 |
| `reading_followers` | 近 30 天读过他笔记的粉丝 |
| `buying_followers` | 近 30 天在小红书上买过东西的粉丝 |

## 怎么用来选号？

活跃粉丝占比低、阅读粉丝占比也低的号，粉丝多半是早年积累或买来的，投了也触达不到；带货看购买粉丝占比。粉丝是谁（性别、年龄、地域）用粉丝画像 `xiaohongshu.pgy.creators.audience.get`，每天的涨粉用 `xiaohongshu.pgy.creators.followers.history`。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“这 30 个小红书博主（贴编号），列出活跃粉丝占比和阅读粉丝占比，标出两项都低于 30% 的”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主粉丝概览，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.followers.metrics 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主粉丝画像，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.audience.get 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主粉丝趋势，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.followers.history 'id=5c0017ef6b58b740c92463fb'
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [怎么看一个小红书博主每天的涨粉、掉粉？](xiaohongshu-creator-follower-growth.md)
- [MCN 和品牌怎么批量给小红书博主选号、建达人库？](xiaohongshu-kol-selection-api.md)
- [小红书蒲公英达人页上的每个数据，API 都能取到吗？逐项对照](xiaohongshu-pgy-creator-page-fields.md)
- [抖音、小红书达人数据怎么批量取？KOL 资料、作品和报价](douyin-xiaohongshu-creator-data.md)
- [蒲公英找博主的类目、擅长内容、人设、所在地能填哪些值？全表](xiaohongshu-pgy-filter-values.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-creator-follower-quality/
