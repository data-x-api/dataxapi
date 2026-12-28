# 有抖音视频链接，怎么查到作者的星图达人编号和报价？

2 步：先用 douyin.xingtu.videos.get 传视频链接，$0.004，返回里的 ext.author_xingtu_id 就是作者的星图达人编号；再把它传给 douyin.xingtu.creators.rates.get 取报价。星图收录的视频才有，多是星图达人的视频。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按视频编号或链接取星图对一条抖音视频的数据报告：播放量和各项互动数，加上完播率、互动率、时长等 | [`douyin.xingtu.videos.get`](../apis/douyin/xingtu/videos/get.md) | $0.004 / 次 |
| 按星图达人编号取这位达人各种合作形式的报价和结算方式 | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 / 次 |
| 按星图达人编号取这位抖音达人近 30 天或 90 天视频的传播数据：视频数、播放中位数、平均点赞评论分享、互动率、完播率等 | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 / 次 |
| 按星图达人编号取这位抖音达人的粉丝画像：性别、年龄、省份、城市、城市等级、兴趣、设备、人群等 | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 / 次 |
| 按星图达人编号取星图给这位抖音达人打的六项指数：星图指数（综合）和传播、种草、转化、合作、性价比五个分项，每项带得分等 | [`douyin.xingtu.creators.scores.get`](../apis/douyin/xingtu/creators/scores/get.md) | $0.008 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 链接怎么贴？

`url` 原样粘贴：网页链接、带 modal_id 的链接、手机分享页、v.douyin.com 短链接，或者整段分享口令都行；有视频编号就填 `id`。同一次返回还有这条视频的播放量、完播率 `ext.finish_rate`、互动率 `ext.interaction_rate` 和作者的抖音 uid `ext.author_uid`。

## 拿到编号后还能查什么？

星图达人编号可以直接传给传播数据 `douyin.xingtu.creators.metrics`、粉丝画像 `douyin.xingtu.creators.audience.get`、星图指数 `douyin.xingtu.creators.scores.get`。星图没有收录的视频返回查不到。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“这 15 条抖音视频（贴链接），找出作者的星图编号，列出每人的植入视频报价和近 30 天播放中位数”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音星图视频数据报告（播放量、完播率），$0.004 / 次
npx dataxapi call douyin.xingtu.videos.get 'id=7667629259711844858'

# 抖音星图达人商业报价，$0.04 / 次
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# 抖音星图达人传播数据，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.metrics 'id=6763236383382306828'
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

## 接着看

- [巨量星图有 API 接口吗？官方接口能查什么，查别的达人怎么办](douyin-xingtu-api.md)
- [星图怎么批量筛达人、看报价](douyin-xingtu-creators-bulk-filter.md)
- [抖音星图达人页上的每个数据，API 都能取到吗？逐项对照](douyin-xingtu-creator-page-fields.md)
- [星图怎么按 CPM 找达人？筛出 CPM 低的抖音达人](douyin-xingtu-find-creators-by-cpm.md)
- [抖音、小红书达人数据怎么批量取？KOL 资料、作品和报价](douyin-xiaohongshu-creator-data.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-video-to-xingtu-creator/
