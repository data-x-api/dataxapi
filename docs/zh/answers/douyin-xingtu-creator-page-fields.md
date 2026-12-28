# 抖音星图达人页上的每个数据，API 都能取到吗？逐项对照

11 个星图接口能取到达人页上这些模块的数据，每次 $0.002 起：基础信息、植入和定制视频报价、预期 CPM 和 CPE、传播表现、星图指数、粉丝画像、转化能力、作品表现，逐项写明在哪个接口、哪个字段。逐日的粉丝趋势和商单视频单独的数据拿不到。DataXAPI 有 50 多个抖音接口，一次 $0.0015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按昵称里的词搜索星图上的抖音达人，可按粉丝数、预期 CPM（元）、性别筛选，按预期 CPM 从低到高排：星图达人编号等 | [`douyin.xingtu.creators.search`](../apis/douyin/xingtu/creators/search.md) | $0.004 / 次 |
| 按星图达人编号取这位抖音达人在星图上的资料：昵称、所在地、内容类目、粉丝数、性别 | [`douyin.xingtu.creators.get`](../apis/douyin/xingtu/creators/get.md) | $0.004 / 次 |
| 按星图达人编号取这位达人各种合作形式的报价和结算方式 | [`douyin.xingtu.creators.rates.get`](../apis/douyin/xingtu/creators/rates/get.md) | $0.04 / 次 |
| 按星图达人编号取这位抖音达人近 30 天或 90 天视频的传播数据：视频数、播放中位数、平均点赞评论分享、互动率、完播率等 | [`douyin.xingtu.creators.metrics`](../apis/douyin/xingtu/creators/metrics.md) | $0.004 / 次 |
| 按星图达人编号取星图给这位抖音达人打的六项指数：星图指数（综合）和传播、种草、转化、合作、性价比五个分项，每项带得分等 | [`douyin.xingtu.creators.scores.get`](../apis/douyin/xingtu/creators/scores/get.md) | $0.008 / 次 |
| 按星图达人编号取这位抖音达人的粉丝画像：性别、年龄、省份、城市、城市等级、兴趣、设备、人群等 | [`douyin.xingtu.creators.audience.get`](../apis/douyin/xingtu/creators/audience/get.md) | $0.004 / 次 |
| 按星图达人编号取这位抖音达人带货视频的转化数据：相关视频数、播放中位数、推荐商品数，和销售额、千次播放成交额、商品价格等 | [`douyin.xingtu.creators.conversion.get`](../apis/douyin/xingtu/creators/conversion/get.md) | $0.004 / 次 |
| 按星图达人编号取一页这位抖音达人的视频，从新到旧，带星图给的表现数据：播放数、点赞数、完播率、互动率、时长 | [`douyin.xingtu.creators.videos.list`](../apis/douyin/xingtu/creators/videos/list.md) | $0.004 / 次 |
| 按星图达人编号取这位抖音达人近期视频的内容分类分布：每一类的视频数和占比 | [`douyin.xingtu.creators.content_mix.get`](../apis/douyin/xingtu/creators/content_mix/get.md) | $0.004 / 次 |
| 按星图达人编号取星图从这位抖音达人少量近期视频里提出的词，约 20 个，每个带出现次数（通常只有个位数） | [`douyin.xingtu.creators.keywords.get`](../apis/douyin/xingtu/creators/keywords/get.md) | $0.002 / 次 |
| 按视频编号或链接取星图对一条抖音视频的数据报告：播放量和各项互动数，加上完播率、互动率、时长等 | [`douyin.xingtu.videos.get`](../apis/douyin/xingtu/videos/get.md) | $0.004 / 次 |
| 按抖音账号的数字编号取最近 7 天或 30 天的变化（巨量算数）：净增粉丝、新增点赞、评论、分享和发布数等 | [`douyin.users.history`](../apis/douyin/users/history.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 基础信息在哪？

星图达人编号从达人搜索 `douyin.xingtu.creators.search` 来，它按昵称里的词搜。资料用 `douyin.xingtu.creators.get`：传一个 `id` 时带抖音账号和签约机构，传 `ids`（最多 50 个）时带报价和预期 CPM。带 `ext.` 的字段加 `view=full`。

| 页面上的数据 | 接口和字段 |
| --- | --- |
| 昵称、头像、所在地、内容类目、粉丝数 | `name`、`avatar_url`、`location`、`categories`、`subcategories`、`metrics.followers` |
| 抖音号、抖音账号（接着查主页） | `username`、`account_id`（`douyin.xingtu.creators.get` 传一个 `id`） |
| 性别、内容标签 | `ext.gender`、`ext.content_labels` |
| 签约机构（MCN） | `ext.agency`（传一个 `id`） |
| 电商带货等级 | `ext.ecommerce_level`（达人搜索的完整档） |
| 抖音账号的数字编号 | `ext.uid` |

## 报价和预期 CPM、CPE 在哪？

金额都是人民币元，`currency` 写明了。

| 页面上的数据 | 接口和字段 |
| --- | --- |
| 植入视频、定制视频报价 | `ext.rate_integrated`、`ext.rate_custom`（达人搜索完整档，或资料传 `ids`） |
| 每种合作形式的报价、结算方式、现在接不接 | `douyin.xingtu.creators.rates.get`：`rates[].name`、`rates[].amount`、`rates[].settlement`、`rates[].open` |
| 植入、定制视频的预期 CPM | `douyin.xingtu.creators.metrics`：`cpm_integrated`、`cpm_custom`；搜索结果里是 `ext.cpm_integrated`、`ext.cpm_custom` |
| 平台推广口径的 CPM | `ext.cpm_promoted`（达人搜索完整档） |
| 植入、定制视频的预期 CPE | `cpe_integrated`、`cpe_custom` |
| 预估播放数 | `ext.expected_views` |

## 传播表现和星图指数在哪？

传播数据算的是全部视频，平台不单给商单视频的数。

| 页面上的数据 | 接口和字段 |
| --- | --- |
| 视频数、播放中位数 | `douyin.xingtu.creators.metrics`：`videos`、`median_views`，`window` 传 `30d` 或 `90d` |
| 平均点赞、评论、分享 | `average_likes`、`average_comments`、`average_shares` |
| 互动率、完播率和超过同类 | `engagement_rate`、`engagement_rate_percentile`、`completion_rate`、`completion_rate_percentile` |
| 搜索结果里直接带的近 30 天数据 | `ext.interaction_rate_30d`、`ext.completion_rate_30d`、`ext.views_median_30d` |
| 星图指数和传播、种草、转化、合作、性价比分项 | `douyin.xingtu.creators.scores.get`：`overall`、`reach`、`seeding`、`conversion`、`cooperation`、`value_for_money` |

## 粉丝画像、转化能力、作品表现在哪？

转化数据是平台给的区间文字，不是精确值；多数达人各项区间是空的。

| 页面上的数据 | 接口和字段 |
| --- | --- |
| 粉丝性别、年龄、省份、城市、城市等级、兴趣、设备 | `douyin.xingtu.creators.audience.get`：`gender`、`age`、`province`、`city`、`city_tier`、`interest`、`device` |
| 消费人群、购买品类、消费金额 | 同上：`crowd`、`purchase_category`、`purchase_amount` |
| 带货视频数、销售额和 GPM 区间、带货品类 | `douyin.xingtu.creators.conversion.get`：`videos`、`sales_range`、`gpm_range`、`categories` |
| 近期视频逐条的播放、点赞、评论、完播率、互动率、时长 | `douyin.xingtu.creators.videos.list` |
| 内容分布 | `douyin.xingtu.creators.content_mix.get`：`categories` |
| 内容热词 | `douyin.xingtu.creators.keywords.get`：`keywords` |
| 一条视频的星图报告 | `douyin.xingtu.videos.get`：`metrics.views`、`ext.finish_rate`、`ext.interaction_rate`、`ext.author_xingtu_id` |

## 哪些拿不到？

星图上逐日的粉丝趋势曲线拿不到；要看近 7 天或 30 天净增多少粉丝，用抖音账号历史 `douyin.users.history`，传 `ext.uid`。商单视频单独的数据也拿不到：作品表现里商单和日常视频都在，平台不标哪条是商单。

达人搜索要一个昵称里的词，能再按粉丝数（`followers_min`、`followers_max`）、预期 CPM（`cpm_min`、`cpm_max`）、性别（`gender`）筛，按最低 CPM 排（`sort=lowest_cpm`）；按类目、地域等其他条件筛，目前要在返回结果里自己筛。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“搜星图上昵称带‘美食’、粉丝 10 万到 100 万的女性达人，每人取植入视频报价、预期 CPM、近 30 天完播率和星图指数，做成表”。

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

## 接着看

- [巨量星图有 API 接口吗？官方接口能查什么，查别的达人怎么办](douyin-xingtu-api.md)
- [有抖音视频链接，怎么查到作者的星图达人编号和报价？](douyin-video-to-xingtu-creator.md)
- [星图怎么批量筛达人、看报价](douyin-xingtu-creators-bulk-filter.md)
- [小红书蒲公英和星图的区别？两边的达人数据怎么对着看](xiaohongshu-pgy-vs-douyin-xingtu.md)
- [抖音、小红书达人数据怎么批量取？KOL 资料、作品和报价](douyin-xiaohongshu-creator-data.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[达人报价和数据接口：抖音星图、小红书蒲公英一次查一批](../data-types/creators.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/douyin-xingtu-creator-page-fields/
