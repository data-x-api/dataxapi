# 小红书蒲公英达人页上的每个数据，API 都能取到吗？逐项对照

9 个按蒲公英博主编号查的接口，能取到达人页上这些模块的数据，每个 $0.04 一次：基础信息和报价、数据概览（按规模、按成本）、服务表现、成长表现、核心数据趋势、数据表现、粉丝分析、笔记案例，逐项写明在哪个接口、哪个字段。找博主广场的筛选条件也写明了哪些能用，直播博主的数据目前拿不到。DataXAPI 有 40 多个小红书接口，一次 $0.015 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按蒲公英博主编号取这位小红书博主在蒲公英上的资料：昵称、小红书号、所在地、内容类目、粉丝数，完整档另有图文和视频报价等 | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主的合作成本：图文和视频的预估 CPM、预估互动单价、预估阅读单价、预估外溢进店单价等 | [`xiaohongshu.pgy.creators.costs.metrics`](../apis/xiaohongshu/pgy/creators/costs/metrics.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主最近 30 天或 90 天每天的核心数据：CPM、CPE（互动单价）、CPV（阅读单价）等 | [`xiaohongshu.pgy.creators.costs.history`](../apis/xiaohongshu/pgy/creators/costs/history.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主近 30 天或 90 天日常笔记或合作笔记的数据表现：笔记数和视频笔记数，曝光、阅读等 | [`xiaohongshu.pgy.creators.metrics`](../apis/xiaohongshu/pgy/creators/metrics.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主粉丝的质量：粉丝数和近 30 天净增，活跃粉丝、互动粉丝、阅读粉丝、购买粉丝各有多少等 | [`xiaohongshu.pgy.creators.followers.metrics`](../apis/xiaohongshu/pgy/creators/followers/metrics.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主最近 30 天或 60 天每天的粉丝数，以及这段时间净增多少、涨了百分之几 | [`xiaohongshu.pgy.creators.followers.history`](../apis/xiaohongshu/pgy/creators/followers/history.md) | $0.04 / 次 |
| 按蒲公英博主编号取这位小红书博主的粉丝画像：性别、年龄、省份、城市、兴趣、设备各段的占比，和数据是哪一天的 | [`xiaohongshu.pgy.creators.audience.get`](../apis/xiaohongshu/pgy/creators/audience/get.md) | $0.04 / 次 |
| 按蒲公英博主编号取一页这位小红书博主的笔记（蒲公英的“笔记案例”），带蒲公英给的数据：阅读数、点赞数、收藏数等 | [`xiaohongshu.pgy.creators.notes.list`](../apis/xiaohongshu/pgy/creators/notes/list.md) | $0.04 / 次 |
| 按笔记编号取蒲公英给品牌看的这篇小红书笔记的数据：曝光、阅读、点赞、收藏、评论、分享、带来的涨粉，报备的合作品牌等 | [`xiaohongshu.pgy.notes.get`](../apis/xiaohongshu/pgy/notes/get.md) | $0.04 / 次 |
| 给一个蒲公英博主编号，取蒲公英推荐的和他相似的小红书博主：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.related`](../apis/xiaohongshu/pgy/creators/related.md) | $0.04 / 次 |
| 按搜索词找蒲公英上的小红书博主（按博主写的内容匹配）：博主编号、昵称、小红书号、所在地、内容类目、粉丝数等 | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 / 次 |
| 按笔记编号或链接取一页小红书一级评论，按时间从新到旧，也可按最热：正文、评论者、点赞数、回复数、发布时间 | [`xiaohongshu.notes.comments.list`](../apis/xiaohongshu/notes/comments/list.md) | $0.02 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 基础信息和合作报价在哪？

都在博主详情 `xiaohongshu.pgy.creators.get`，传博主编号。带 `ext.` 的字段在完整档里，请求时加 `view=full`；报价是人民币元。

| 页面上的数据 | 接口和字段 |
| --- | --- |
| 昵称、小红书号、头像、所在地 | `name`、`username`、`avatar_url`、`location` |
| 内容类目 | `categories`、`subcategories` |
| 粉丝数、获赞与收藏 | `metrics.followers`、`ext.likes_and_favorites` |
| 性别、内容特征标签、人设标签 | `ext.gender`、`ext.feature_tags`、`ext.personal_tags` |
| 签约机构（MCN）、合作过的行业、可出行地区 | `ext.agency`、`ext.industries`、`ext.travel_areas` |
| 图文报价、视频报价、最低报价 | `ext.rate_image_note`、`ext.rate_video_note`、`ext.rate_lowest` |
| 接不接合作、接不接图文和视频 | `ext.accepts_sponsorship`、`ext.accepts_image_notes`、`ext.accepts_video_notes` |
| 商业笔记数、近 30 天合作笔记数 | `ext.sponsored_notes`、`ext.sponsored_notes_30d` |
| 博主的小红书账号（接着查主页和笔记） | `account_id` |

## 数据概览、服务表现、成长表现在哪？

都在合作成本和数据概览 `xiaohongshu.pgy.creators.costs.metrics`。`tab` 传 `everyday` 是日常笔记口径（默认），传 `sponsored` 是合作笔记口径，和页面上的两个切换一致。每项单价都带 `…_percentile`，就是页面上的“优于 x% 同行”。

| 页面上的数据 | 接口和字段 |
| --- | --- |
| 按规模：曝光、阅读、互动、外溢进店中位数 | `median_impressions`、`median_reads`、`median_engagements`、`median_shop_visits`，各带 `…_percentile` |
| 按成本：图文和视频的预估 CPM | `image_cpm`、`video_cpm` |
| 预估互动单价（CPE） | `image_cpe`、`video_cpe` |
| 预估阅读单价 | `image_read_cost`、`video_read_cost` |
| 预估外溢进店单价 | `image_shop_visit_cost`、`video_shop_visit_cost` |
| 服务表现：邀约 48 小时回复率、“好联系”标记 | `invite_reply_rate`、`easy_to_reach` |
| 近 7 天活跃天数、“活跃”标记 | `active_days_7d`、`is_active` |
| 近 30 天发布笔记数 | `notes_30d` |
| 成长表现：近 30 天粉丝增长率 | `follower_growth`、`follower_growth_percentile` |
| 博主亮点和理由 | `highlight`、`highlight_reason` |
| 内容类型占比、合作行业 | `content_mix`、`industries` |

## 核心数据趋势在哪？

在 `xiaohongshu.pgy.creators.costs.history`：`window` 传 `30d` 或 `90d`，`tab` 同上。`points` 一天一项、从早到晚，每天有 `cpm`、`cpe`、`cpv`、`shop_visit_cost` 和 `median_impressions`、`median_reads`、`median_engagements`、`median_shop_visits`；同名的顶层字段是整段的数。

## 数据表现（笔记数据、流量来源、长效笔记）在哪？

在 `xiaohongshu.pgy.creators.metrics`，`window` 传 `30d` 或 `90d`，`tab` 传 `everyday` 或 `sponsored`。最后两行在完整档里（`view=full`）。

| 页面上的数据 | 接口和字段 |
| --- | --- |
| 笔记数、视频笔记数 | `notes`、`video_notes` |
| 曝光、阅读、互动中位数和超过同行 | `median_impressions`、`median_reads`、`median_engagements`、`impressions_percentile`、`reads_percentile`、`engagements_percentile` |
| 点赞、收藏、评论、分享中位数，中位涨粉 | `median_likes`、`median_favorites`、`median_comments`、`median_shares`、`median_follows` |
| 互动率、视频完播率、图文 3 秒阅读率 | `engagement_rate`、`video_completion_rate`、`video_completion_percentile`、`image_3s_read_rate` |
| 千赞笔记、百赞笔记比例 | `thousand_like_share`、`hundred_like_share` |
| 曝光和阅读的流量来源 | `traffic_sources.impressions`、`traffic_sources.reads` |
| 近期笔记和长效笔记的阅读与来源 | `long_term` |
| 周期内笔记逐篇的数和高于中位数多少 | `note_list`（最多 15 篇） |

## 粉丝分析在哪？

粉丝画像给的是各段占比，不是人数；`measured_at` 写明是哪一天的数。

| 页面上的数据 | 接口和字段 |
| --- | --- |
| 粉丝数、近 30 天净增和增长率 | `xiaohongshu.pgy.creators.followers.metrics`：`followers`、`gained`、`growth` |
| 活跃、互动、阅读、购买粉丝及占比 | 同上：`active_followers`、`engaged_followers`、`reading_followers`、`buying_followers`，各带 `…_share` |
| 粉丝量逐日变化 | `xiaohongshu.pgy.creators.followers.history`：`points`，`window` 传 `30d` 或 `60d` |
| 粉丝画像：性别、年龄、省份、城市、兴趣、设备 | `xiaohongshu.pgy.creators.audience.get`：`gender`、`age`、`province`、`city`、`interest`、`device`，各段给占比 |

## 笔记案例在哪？

| 页面上的数据 | 接口和字段 |
| --- | --- |
| 全部、合作、跨域合作笔记 | `xiaohongshu.pgy.creators.notes.list`：`tab` 传 `all`、`sponsored`、`cross_domain` |
| 只看图文或视频 | `type` 传 `image` 或 `video`（`tab=all` 时） |
| 最新、阅读最多、互动最多 | `sort` 传 `latest`、`most_read`、`most_engaged` |
| 只看自然流量的阅读 | `traffic=organic` |
| 按内容特征、内容类目筛 | `feature_tag`、`category` |
| 每篇的阅读、点赞、收藏、外溢进店 | `metrics.views`、`metrics.likes`、`metrics.favorites`、`metrics.shop_visits` |
| 合作品牌、是否含推广流量 | `brand`、`is_sponsored`、`is_promoted` |
| 单篇笔记的曝光、阅读、互动、涨粉、报备品牌、组件点击率 | `xiaohongshu.pgy.notes.get`：`metrics`、`brand`、`component_clicks` |
| 相似博主推荐 | `xiaohongshu.pgy.creators.related` |

## 找博主的筛选能用哪些？哪些拿不到？

找博主广场的筛选：博主搜索 `xiaohongshu.pgy.creators.search` 能按粉丝数、报价、预估 CPM、日常和合作笔记的阅读与互动中位数、主做图文或视频、类目、擅长内容、人设、所在地、性别、粉丝性别和年龄段、近期合作行业筛，剔除低活跃或掉粉的，有 18 种排序，一次搜索最多翻到前 5000 位。用不了的筛选是回复率、优质和潜力这类标记、相似博主、粉丝所在地、个人或机构签约。直播博主广场和直播带货数据、品牌在笔记里挂的组件文案，目前也不提供；笔记评论可以用 `xiaohongshu.notes.comments.list` 取。

预估 CPM、单价这些是蒲公英自己估的数，和页面上一样只作参考；每次调用取的是蒲公英当天的数，失败不扣费。

## 在 AI 里怎么用？

接上 DataXAPI 后直接说：“这 50 个小红书博主（贴编号），按蒲公英达人页的模块各取一遍，做成一行一个博主的表：报价、合作口径 CPM、好不好联系、活跃粉丝占比”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 小红书蒲公英博主详情，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主合作成本和数据概览，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.costs.metrics 'id=5c0017ef6b58b740c92463fb'

# 小红书蒲公英博主核心数据趋势，$0.04 / 次
npx dataxapi call xiaohongshu.pgy.creators.costs.history 'id=5c0017ef6b58b740c92463fb'
```

## 返回长什么样

`xiaohongshu.notes.comments.list` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 评论节选 | 作者 | 赞 | 回复 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- |
| “胜利属于最坚韧的… | 茵… | 0 | 0 | 2026-10-11 13:28 |
| 今天我看了… | 王… | 0 | 0 | 2026-10-11 13:26 |
| 麻烦给郑钦文定制一双合脚的鞋，大家都要抵制你啦… | 大… | 0 | 0 | 2026-10-08 02:55 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [MCN 和品牌怎么批量给小红书博主选号、建达人库？](xiaohongshu-kol-selection-api.md)
- [怎么查小红书博主的 CPM、互动单价和阅读单价？](xiaohongshu-creator-cpm-cost.md)
- [怎么看一个小红书博主每天的涨粉、掉粉？](xiaohongshu-creator-follower-growth.md)
- [怎么看小红书博主的粉丝是不是真粉？活跃、阅读、购买粉丝怎么查](xiaohongshu-creator-follower-quality.md)
- [怎么只看一个小红书博主的合作笔记（商单）？](xiaohongshu-creator-sponsored-notes.md)
- 教程：[批量查达人报价和数据：星图、蒲公英一次查一批博主](../guides/creator-rates-xingtu-pgy.md)
- 各平台一张表：[评论接口：抖音、小红书、B 站、微博、视频号、TikTok 等平台的评论和楼中楼回复](../data-types/comments.md)

---

价格是 2026-12-30 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/xiaohongshu-pgy-creator-page-fields/
