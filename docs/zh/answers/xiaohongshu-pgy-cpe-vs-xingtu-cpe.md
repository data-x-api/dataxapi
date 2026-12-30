# 小红书蒲公英 CPE 和抖音星图 CPE 有什么不同？

两个都是单次互动成本，但分子不同。蒲公英结案 CPE 是笔记用作广告素材后的全部投广消耗除以互动量；星图结案 CPE 是任务金额除以点赞、评论、分享之和。两个数不能直接比。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按蒲公英博主编号取这位小红书博主近 30 天或 90 天日常笔记或合作笔记的数据表现：笔记数和视频笔记数，曝光、阅读等 | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |
| 按星图达人编号取这位抖音达人近 30 天或 90 天视频的传播数据：视频数、播放中位数、平均点赞评论分享、互动率、完播率等 | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 / 次 |
| 按星图达人编号取这位达人各种合作形式的报价和结算方式 | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 两家的算法

星图帮助中心对结案指标的定义：CPE = 任务金额 ÷（点赞 + 评论 + 分享），CPM = 任务金额 ÷ 播放量 × 1000。投放前另有预期 CPE，据它站内的指标说明，是用报价、预期播放量和近期互动率算出的单次互动预估费用。

蒲公英站内的指标说明：结案 CPE = 笔记用作广告素材后的全部投广消耗 ÷ 互动量。算中位数时，互动 = 点赞 + 收藏 + 评论 + 分享 + 关注。

|  | 星图 | 蒲公英 |
| --- | --- | --- |
| 分子 | 任务金额 | 笔记的全部投广消耗 |
| 分母 | 点赞 + 评论 + 分享 | 互动量 |
| 出处 | 帮助中心 | 站内指标说明 |

## DataXAPI 给的是什么

`douyin.xingtu.creators.metrics` 返回星图给这位达人的预期值：`cpe_integrated`、`cpe_custom`、`cpm_integrated`、`cpm_custom`，货币看 `currency`。它们按星图的两种报价分：2026-08-18 起，星图把原“21-60s”报价改叫【植入视频】报价，原“60s以上”报价改叫【定制视频】报价。

蒲公英接口不给 CPE。`xiaohongshu.pgy.creators.metrics` 给博主日常笔记的互动率 `engagement_rate` 和互动中位数；`xiaohongshu.pgy.creators.search` 加 `view=full` 给报价（`ext.rate_image_note`、`ext.rate_video_note`）和 `ext.median_engagements`。你自己订单的结案 CPE，两家都不在这里读。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主数据表现，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.metrics 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search

# 抖音星图达人传播数据，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.metrics 'id=6763236383382306828'

# 小红书蒲公英博主搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- [星图帮助中心：结案数据指标](https://www.xingtu.cn/help-center/demander/115182)
- [星图帮助中心：短视频报价改版](https://www.xingtu.cn/help-center/author/208549)
- 星图站内指标说明（预期 CPE）
- [蒲公英站内指标说明（结案 CPE）](https://fe-static.xhscdn.com/formula-static/pgy-pc/public/resource/js/async/3273.8b65719f.js)
- [蒲公英站内指标说明（中位数和互动）](https://fe-static.xhscdn.com/formula-static/pgy-pc/public/resource/js/index~10.210fc0a2.js)

## 接着看

- [抖音、小红书达人数据怎么批量取？KOL 资料、作品和报价](douyin-xiaohongshu-creator-data.md)
- [星图怎么按 CPM 找达人？筛出 CPM 低的抖音达人](douyin-xingtu-find-creators-by-cpm.md)
- [小红书博主笔记的流量来自哪里？发现页、搜索、关注占比怎么查](xiaohongshu-note-traffic-sources.md)
- [蒲公英笔记的自然流量和推广流量有什么区别？怎么只看自然阅读](xiaohongshu-pgy-organic-vs-promoted-reads.md)
- [小红书蒲公英和星图的区别？两边的达人数据怎么对着看](xiaohongshu-pgy-vs-douyin-xingtu.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-pgy-cpe-vs-xingtu-cpe/
