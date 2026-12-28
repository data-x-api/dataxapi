# 抖音星图是什么？通过 API 能拿到哪些达人数据？

星图是抖音营销生态的服务平台，品牌和代理商在这里找达人、看报价、下商单。DataXAPI 按星图达人编号取达人资料、报价、粉丝画像、传播数据和星图评分，不用登录你的星图账号。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按昵称里的词搜索星图上的抖音达人，可按粉丝数、预期 CPM（元）、性别筛选，按预期 CPM 从低到高排：星图达人编号等 | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 / 次 |
| 按星图达人编号取这位达人各种合作形式的报价和结算方式 | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 / 次 |
| 按星图达人编号取这位抖音达人近 30 天或 90 天视频的传播数据：视频数、播放中位数、平均点赞评论分享、互动率、完播率等 | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 / 次 |
| 按星图达人编号取这位抖音达人的粉丝画像：性别、年龄、省份、城市、城市等级、兴趣、设备、人群等 | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 / 次 |
| 按星图达人编号取这位抖音达人在星图上的资料：昵称、所在地、内容类目、粉丝数、性别 | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 / 次 |
| 按星图达人编号取星图给这位抖音达人打的六项指数：星图指数（综合）和传播、种草、转化、合作、性价比五个分项，每项带得分等 | [`douyin.xingtu.creators.scores.get`](../apis/douyin/xingtu/creators/scores/get.md) | $0.008 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 它是什么，谁在用

首页自述是“抖音营销生态的服务平台”，用户分四类：客户（品牌主和代理商）、达人/创作者、MCN、服务商。运营主体是武汉巨量星图科技有限公司。结算规则里的“主端”包括抖音、西瓜视频、抖音火山版、今日头条等。

## 报价和服务费

报价由达人设置，绑定了 MCN 的由机构代设。立即生效的改价每月一次，选“次月 1 号生效”不限次数；低于平台建议价 50% 的报价可能无法生效。

2026-08-18 起，短视频一口价从三个按时长区分的报价，整合成两个按营销定制深度区分的报价：原“21-60s”报价沿用为【植入视频】报价，原“60s以上”报价沿用为【定制视频】报价。公告没有说原来“1-20s”那一档去了哪里。

平台服务费：客户侧的指派、共创、招募等任务收 5%，投稿任务收 10%；达人侧自然人达人收 5%，MCN 收 3%。

## 指标口径

结案后：CPM = 任务金额 ÷ 播放量 × 1000，CPE = 任务金额 ÷（点赞 + 评论 + 分享），完播率 = 完整播放量 ÷ 播放量；数据更新到视频发布后第 45 天为止。

投放前：预估 CPM 根据达人当前的报价和视频近期的预估播放量计算。据站内的指标说明，预期播放量不含投放带来的流量；互动率是近 30 天全部视频的互动量 ÷ 播放量，商单和非商单视频都算。

## 通过 DataXAPI 能拿到什么

`douyin.xingtu.creators.search` 按昵称里的词搜达人，给出其他接口要的星图达人编号。`douyin.xingtu.creators.rates.get` 取每种合作形式的报价和结算方式；`douyin.xingtu.creators.metrics` 取近 30 天或 90 天的播放中位数、互动率、完播率和预期 CPM、CPE；`douyin.xingtu.creators.audience.get` 取粉丝画像；`douyin.xingtu.creators.scores.get` 取星图的六项评分。

报价字段按星图的两种报价命名：`ext.rate_integrated`、`cpe_integrated` 对应植入视频，`ext.rate_custom`、`cpe_custom` 对应定制视频。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音星图达人搜索，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.search 'query=美食'

# 抖音星图达人商业报价，$0.04 / 次
npx dataxapi call douyin.xingtu.creators.rates.get 'id=6629656444889202692'

# 抖音星图达人传播数据，$0.004 / 次
npx dataxapi call douyin.xingtu.creators.metrics 'id=6763236383382306828'

# 抖音星图达人搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.xingtu.creators.search 'query=美食' --pages 5 --max-spend 0.02 --out 结果.json
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-10-29。

- [星图：首页](https://www.xingtu.cn/)
- [星图帮助中心：结算规则和服务费](https://www.xingtu.cn/help-center/demander/133056)
- [星图帮助中心：短视频报价改版](https://www.xingtu.cn/help-center/author/208549)
- [星图帮助中心：报价规则](https://www.xingtu.cn/help-center/author/113055)
- [星图帮助中心：结案数据指标](https://www.xingtu.cn/help-center/demander/115182)
- [星图帮助中心：预估 CPM](https://www.xingtu.cn/help-center/demander/114908)
- 星图站内指标说明（预期指标）

## 接着看

- [巨量星图有 API 接口吗？官方接口能查什么，查别的达人怎么办](douyin-xingtu-api.md)
- [星图怎么批量筛达人、看报价](douyin-xingtu-creators-bulk-filter.md)
- [有抖音视频链接，怎么查到作者的星图达人编号和报价？](douyin-video-to-xingtu-creator.md)
- [抖音星图达人页上的每个数据，API 都能取到吗？逐项对照](douyin-xingtu-creator-page-fields.md)
- [星图怎么按 CPM 找达人？筛出 CPM 低的抖音达人](douyin-xingtu-find-creators-by-cpm.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/what-is-douyin-xingtu/
