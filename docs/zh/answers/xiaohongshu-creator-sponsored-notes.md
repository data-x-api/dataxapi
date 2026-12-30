# 怎么只看一个小红书博主的合作笔记（商单）？

1 次调用：xiaohongshu.pgy.creators.notes.list 传蒲公英博主编号和 tab=sponsored，返回他的合作笔记，每篇带合作品牌、阅读、点赞、收藏，一页 $0.04；tab=cross_domain 只看带外溢进店的跨域合作笔记。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按蒲公英博主编号取一页这位小红书博主的笔记（蒲公英的“笔记案例”），带蒲公英给的数据：阅读数、点赞数、收藏数等 | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 / 次 |
| 按笔记编号取蒲公英给品牌看的这篇小红书笔记的数据：曝光、阅读、点赞、收藏、评论、分享、带来的涨粉，报备的合作品牌等 | [`xiaohongshu.pgy.notes.get`](../apis/xiaohongshu/pgy/notes/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主近 30 天或 90 天日常笔记或合作笔记的数据表现：笔记数和视频笔记数，曝光、阅读等 | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 还能怎么筛？

`sort` 传 `latest`（最新，默认）、`most_read`（阅读最多）或 `most_engaged`（互动最多）；`feature_tag` 和 `category` 按内容特征或类目筛，照博主详情里的原话写。只看图文或视频用 `type`，但它只能和 `tab=all` 一起用。

每篇的 `brand` 是合作品牌，`is_sponsored` 为真；跨域合作笔记的 `metrics.shop_visits` 是带到品牌店铺的人数。把一位博主所有合作笔记的 `brand` 去重，就是他合作过的品牌清单。

## 要单篇合作笔记的曝光和涨粉呢？

把笔记 `id` 传给蒲公英笔记数据 `xiaohongshu.pgy.notes.get`，$0.04 一篇：曝光、阅读、点赞、收藏、评论、分享、带来的关注和报备品牌。合作口径的整体数据用 `xiaohongshu.pgy.creators.metrics` 传 `tab=sponsored`。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“列出这 10 个小红书博主（贴编号）最近的合作笔记，按品牌分组，看谁接过护肤品牌的单”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主笔记，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英笔记数据，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.notes.get 'id=6a20edfa0000000021020951'

# 小红书蒲公英博主数据表现，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.metrics 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主笔记连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.notes.list 'id=5c0017ef6b58b740c92463fb' --pages 5 --max-spend 0.2 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [竞品在小红书找了哪些博主投放？用报备合作笔记反查](xiaohongshu-competitor-sponsored-creators.md)
- [投后怎么批量回收小红书笔记互动数据](collect-xiaohongshu-note-metrics-after-campaign.md)
- [小红书博主笔记的流量来自哪里？发现页、搜索、关注占比怎么查](xiaohongshu-note-traffic-sources.md)
- [蒲公英笔记的自然流量和推广流量有什么区别？怎么只看自然阅读](xiaohongshu-pgy-organic-vs-promoted-reads.md)
- [小红书合作笔记的结案数据（曝光、阅读、涨粉）怎么用 API 取？](xiaohongshu-sponsored-note-campaign-report.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-creator-sponsored-notes/
