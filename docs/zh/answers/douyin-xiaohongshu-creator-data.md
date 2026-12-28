# 抖音、小红书达人数据怎么批量取？KOL 资料、作品和报价

抖音的达人报价、粉丝画像和传播数据在星图，小红书的在蒲公英，两边的后台都要商家账号，一个个点。DataXAPI 一把 Key 批量取：星图达人报价一位 $0.04，蒲公英博主详情一位 $0.04，不用你的星图和蒲公英账号。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按昵称里的词搜索星图上的抖音达人，可按粉丝数、预期 CPM（元）、性别筛选，按预期 CPM 从低到高排：星图达人编号等 | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 / 次 |
| 按星图达人编号取这位达人各种合作形式的报价和结算方式 | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 / 次 |
| 按星图达人编号取这位抖音达人的粉丝画像：性别、年龄、省份、城市、城市等级、兴趣、设备、人群等 | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 / 次 |
| 按星图达人编号取这位抖音达人近 30 天或 90 天视频的传播数据：视频数、播放中位数、平均点赞评论分享、互动率、完播率等 | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主的粉丝画像：性别、年龄、省份、城市、兴趣、设备各段的占比，和数据是哪一天的 | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主近 30 天或 90 天日常笔记或合作笔记的数据表现：笔记数和视频笔记数，曝光、阅读等 | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 能取到哪些达人数据？

两边都先按关键词搜出达人编号，再按编号取其余数据；抖音星图一次最多取 50 位的资料。

已经选好达人，想知道哪些作品还在涨？用抖音账号编号做[抖音投放周表](../apis/douyin/videos/batch/get.md)。3 个账号首周实扣 $0.01635。

| 数据 | 抖音星图 | 小红书蒲公英 |
| --- | --- | --- |
| 搜达人 | `douyin.xingtu.creators.search` | `xiaohongshu.pgy.creators.search` |
| 报价 | `douyin.xingtu.creators.rates.get`：各合作形式的报价和结算方式 | `xiaohongshu.pgy.creators.get` 完整档：图文和视频报价 |
| 粉丝画像 | `douyin.xingtu.creators.audience.get` | `xiaohongshu.pgy.creators.audience.get` |
| 数据表现 | `douyin.xingtu.creators.metrics`：播放中位数、互动率、完播率 | `xiaohongshu.pgy.creators.metrics`：曝光、阅读、互动中位数 |
| 近期作品 | `douyin.xingtu.creators.videos.list` | `xiaohongshu.pgy.creators.notes.list` |

## 同样是 4,000 元预算，能请到谁？

用 DataXAPI 分别查 `douyin.xingtu.creators.search` 和 `xiaohongshu.pgy.creators.search`。都传 `query=护肤`、`view=full`，各取一页共 $0.044。每行保留平台、达人编号、查询日，再按合作形式分列。

2026 年 12 月 6 日两页各 20 人。星图第 2 行植入报价 2,000 元，定制价空着。蒲公英第 12 行图文 4,000 元，视频 7,000 元。同一预算能选这条图文，不能据此定视频。只筛大于零且不超预算的对应列，缺价先待核。只有一位候选人时，拿该平台的编号查这一个人的报价即可。

## 真跑一次：20 位厨房类达人，报价差 50 倍

2026 年 12 月 23 日，我们在抖音星图搜名字带“厨房”、粉丝 10 万到 100 万的达人，一次回来 20 位，扣 $0.004。其中 16 位有植入报价，从 ¥1,000 到 ¥50,000。

A 和 B 粉丝差不多，预期播放差 40 多倍。C 的粉丝只有 B 的六分之一，预期播放反而更高。只按粉丝数排，会先挑中 A；按千次播放成本排，这四位里先看的是 D 和 C。

筛的时候先看报价和预期播放，两个数一次搜索就都有，搜索时加 `view=full`；再对剩下的十来位查粉丝画像，每位 $0.004。名字匹配会混进“厨房置物架”这类卖货号；没有报价的先留空，不要当成 0。

下面是其中 4 位，名字换成了代号：

| 达人 | 报价和预期播放 | 千次播放成本 |
| --- | --- | --- |
| A，81.4 万粉 | ¥1,000，预期播放 3,152 | ¥317 |
| B，81.2 万粉 | ¥50,000，预期播放 134,785 | ¥371 |
| C，13.1 万粉 | ¥8,000，预期播放 201,549 | ¥40 |
| D，12.2 万粉 | ¥1,000，预期播放 124,563 | ¥8 |

## 筛 50 位达人要多少钱？

抖音：搜 3 页 $0.004，50 位报价 $0.04、传播数据 $0.004，共 $2.21。小红书：搜 3 页、50 位详情和数据表现，每次 $0.04，共 $4.12。失败不收费。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音星图达人搜索，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# 抖音星图达人商业报价，$0.04 / 次
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# 抖音星图达人粉丝画像，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.audience.get 'id=6763236383382306828'

# 抖音星图达人搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-06。

- [巨量星图](https://www.xingtu.cn/)
- [小红书蒲公英](https://pgy.xiaohongshu.com/)

## 接着看

- [小红书蒲公英和星图的区别？两边的达人数据怎么对着看](xiaohongshu-pgy-vs-douyin-xingtu.md)
- [小红书蒲公英 CPE 和抖音星图 CPE 有什么不同？](xiaohongshu-pgy-cpe-vs-xingtu-cpe.md)
- [星图怎么批量筛达人、看报价](douyin-xingtu-creators-bulk-filter.md)
- [MCN 和品牌怎么批量给小红书博主选号、建达人库？](xiaohongshu-kol-selection-api.md)
- [星图怎么按 CPM 找达人？筛出 CPM 低的抖音达人](douyin-xingtu-find-creators-by-cpm.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-xiaohongshu-creator-data/
