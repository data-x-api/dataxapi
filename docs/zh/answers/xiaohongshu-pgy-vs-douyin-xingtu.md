# 小红书蒲公英和星图的区别？两边的达人数据怎么对着看

2 个平台各管各的：蒲公英是小红书的博主合作平台，星图（巨量星图）是抖音的达人合作平台，报价、CPM、粉丝画像的口径不同。用 API 都能按博主编号取：蒲公英博主详情一次 $0.04，星图达人资料一次 $0.004，下面逐项对照两边的字段。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |
| 按星图达人编号取这位抖音达人在星图上的资料：昵称、所在地、内容类目、粉丝数、性别 | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |
| 按昵称里的词搜索星图上的抖音达人，可按粉丝数、预期 CPM（元）、性别筛选，按预期 CPM 从低到高排：星图达人编号等 | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 / 次 |
| 按蒲公英博主编号取这位小红书博主的合作成本：图文和视频的预估 CPM、预估互动单价、预估阅读单价、预估外溢进店单价等 | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 / 次 |
| 按星图达人编号取这位抖音达人近 30 天或 90 天视频的传播数据：视频数、播放中位数、平均点赞评论分享、互动率、完播率等 | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 / 次 |
| 按蒲公英博主编号取这位小红书博主的粉丝画像：性别、年龄、省份、城市、兴趣、设备各段的占比，和数据是哪一天的 | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 / 次 |
| 按星图达人编号取这位抖音达人的粉丝画像：性别、年龄、省份、城市、城市等级、兴趣、设备、人群等 | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 / 次 |
| 按星图达人编号取这位达人各种合作形式的报价和结算方式 | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 两边的数据怎么对应？

| 要看的 | 小红书蒲公英 | 抖音星图 |
| --- | --- | --- |
| 找达人 | `xiaohongshu.pgy.creators.search`：按笔记内容的词或只按筛选条件，筛选项多（类目、人设、所在地、行业等） | `douyin.xingtu.creators.search`：按昵称里的词，能按粉丝、预期 CPM、性别筛 |
| 报价 | 图文报价、视频报价（`ext.rate_image_note`、`ext.rate_video_note`） | 植入、定制视频报价（`ext.rate_integrated`、`ext.rate_custom`），各种合作形式见 `douyin.xingtu.creators.rates.get` |
| CPM、CPE | 按阅读算的预估 CPM、互动单价、阅读单价（`xiaohongshu.pgy.creators.costs.metrics`） | 按播放算的预期 CPM、CPE（`douyin.xingtu.creators.metrics`） |
| 粉丝画像 | 性别、年龄、省份、城市、兴趣、设备，给占比（`xiaohongshu.pgy.creators.audience.get`） | 另有城市等级、人群、消费品类和金额，给粉丝数和占比（`douyin.xingtu.creators.audience.get`） |
| 作品数据 | 日常和合作笔记的曝光、阅读、互动中位数，可分开看（`tab`） | 全部视频的播放中位数、互动率、完播率，不单给商单 |
| 合作过的品牌 | `xiaohongshu.pgy.creators.notes.list` 传 `tab=sponsored`，每篇带品牌 | 平台不标哪条是商单，取不到 |

## 两边的 CPM 能直接比吗？

不能直接比：蒲公英按笔记的阅读或曝光算，星图按视频播放算，一次“阅读”和一次“播放”不是一回事。同一个平台里比博主更有意义。CPE 的口径差别见“小红书蒲公英 CPE 和抖音星图 CPE 有什么不同”一页。

## 两边的逐项字段在哪看？

蒲公英达人页和星图达人页上的每个数据在哪个接口、哪个字段，各有一页逐项对照。所有数都是取数当天平台上的，失败不扣费。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“同一个护肤品牌想在小红书和抖音各找 20 个达人：小红书从蒲公英按护肤类目找，抖音从星图按昵称‘护肤’找，两边各列报价、CPM 和粉丝女性占比”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主详情，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# 抖音星图达人资料，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.get 'id=6763236383382306828'

# 小红书蒲公英博主搜索，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.search

# 小红书蒲公英博主搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [抖音、小红书达人数据怎么批量取？KOL 资料、作品和报价](douyin-xiaohongshu-creator-data.md)
- [星图怎么批量筛达人、看报价](douyin-xingtu-creators-bulk-filter.md)
- [巨量星图有 API 接口吗？官方接口能查什么，查别的达人怎么办](douyin-xingtu-api.md)
- [MCN 和品牌怎么批量给小红书博主选号、建达人库？](xiaohongshu-kol-selection-api.md)
- [星图怎么按 CPM 找达人？筛出 CPM 低的抖音达人](douyin-xingtu-find-creators-by-cpm.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-pgy-vs-douyin-xingtu/
