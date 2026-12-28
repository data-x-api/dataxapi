# 巨量星图有 API 接口吗？官方接口能查什么，查别的达人怎么办

2 种接口：巨量引擎开放平台的星图接口要账户授权，只查星图客户自己的任务、订单和投后报表；要按条件查任意达人的报价、粉丝画像和数据，用 DataXAPI 的 11 个读达人和视频的星图接口，达人搜索一页 $0.004，不用授权。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按昵称里的词搜索星图上的抖音达人，可按粉丝数、预期 CPM（元）、性别筛选，按预期 CPM 从低到高排：星图达人编号等 | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 / 次 |
| 按星图达人编号取这位抖音达人在星图上的资料：昵称、所在地、内容类目、粉丝数、性别 | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 / 次 |
| 按星图达人编号取这位达人各种合作形式的报价和结算方式 | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 / 次 |
| 按星图达人编号取这位抖音达人近 30 天或 90 天视频的传播数据：视频数、播放中位数、平均点赞评论分享、互动率、完播率等 | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 / 次 |
| 按星图达人编号取这位抖音达人的粉丝画像：性别、年龄、省份、城市、城市等级、兴趣、设备、人群等 | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 / 次 |
| 按星图达人编号取星图给这位抖音达人打的六项指数：星图指数（综合）和传播、种草、转化、合作、性价比五个分项，每项带得分等 | [`douyin.xingtu.creators.scores.get`](../apis/douyin/xingtu/creators/scores/get.md) | $0.008 / 次 |
| 按视频编号或链接取星图对一条抖音视频的数据报告：播放量和各项互动数，加上完播率、互动率、时长等 | [`douyin.xingtu.videos.get`](../apis/douyin/xingtu/videos/get.md) | $0.004 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 官方的星图接口能做什么？

巨量引擎开放平台的开发文档里有“巨量星图”一类，接入要 OAuth 授权，读的是授权账户自己的数据：星图账户信息和资金，客户的任务列表、任务下的订单，订单的投后分析和受众报表等。我们在文档里没有看到按条件查任意达人报价和数据的接口。

## 查别的达人用哪些接口？

每个接口每次调用都是取数当天星图上的数，失败不扣费。达人页上每个数在哪个字段，见“抖音星图达人页上的每个数据，API 都能取到吗”一页。

| 要什么 | 接口 |
| --- | --- |
| 找达人、拿星图达人编号 | `douyin.xingtu.creators.search` |
| 资料，一次最多 50 位的报价和预期 CPM | `douyin.xingtu.creators.get` |
| 各合作形式的报价 | `douyin.xingtu.creators.rates.get` |
| 传播数据、预期 CPM 和 CPE | `douyin.xingtu.creators.metrics` |
| 粉丝画像 | `douyin.xingtu.creators.audience.get` |
| 星图指数 | `douyin.xingtu.creators.scores.get` |
| 一条视频的星图报告 | `douyin.xingtu.videos.get` |

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“在星图上找昵称带‘健身’、粉丝 10 万到 50 万的女性达人，每人取植入视频报价、预期 CPM 和粉丝年龄分布，做成表”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音星图达人搜索，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# 抖音星图达人资料，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.get 'id=6763236383382306828'

# 抖音星图达人商业报价，$0.04 / 次
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# 抖音星图达人搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out 结果.json
```

## 返回长什么样

`douyin.xingtu.videos.get` 在 2026-11-06 录下的返回，数字和日期是真的，名称和文字是示意：

| 字段 | 结果 |
| --- | --- |
| 标题或正文 | 植物园萌宠开心农场… |
| 作者 | 植… |
| 赞 | 186 |
| 评论 | 2 |
| 分享 | 366 |
| 播放 | 45,902 |
| 发布时间 (UTC) | 2026-07-28 17:17 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-11-11。

- [巨量引擎商业开放平台：开发文档](https://open.oceanengine.com/labels)
- [巨量引擎商业开放平台：首页（巨量星图能力）](https://open.oceanengine.com/)

## 接着看

- [有抖音视频链接，怎么查到作者的星图达人编号和报价？](douyin-video-to-xingtu-creator.md)
- [星图怎么批量筛达人、看报价](douyin-xingtu-creators-bulk-filter.md)
- [抖音星图达人页上的每个数据，API 都能取到吗？逐项对照](douyin-xingtu-creator-page-fields.md)
- [小红书蒲公英和星图的区别？两边的达人数据怎么对着看](xiaohongshu-pgy-vs-douyin-xingtu.md)
- [星图怎么按 CPM 找达人？筛出 CPM 低的抖音达人](douyin-xingtu-find-creators-by-cpm.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-xingtu-api/
