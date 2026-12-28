# 做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比

五个平台各取 1,000 条帖子或视频，用 DataXAPI 从 $0.05（YouTube 搜索）到 $0.168（Instagram 账号帖子），一把 Key 全部覆盖，按次付费、不用订阅。Apify 的四个示例程序，免费套餐每千条 $1.15 到 $4.00；Bright Data 每千条 $1.5。官方接口：X 每千条 $5；YouTube 免费但按每天配额；TikTok、Instagram、Reddit 的官方接口要审核，或不对商业用途开放（2026-12-27 读取各家页面）。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词找 X 帖子，可按热门或最新排 | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 / 次 |
| 按关键词搜索 TikTok 视频，每页 30 条，可按相关度、点赞数或发布时间排，可限定发布时间 | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 / 次 |
| 按账号名取一页 Instagram 用户发布的帖子，每页 12 条，可只要 Reels：文案、点赞评论播放数、发布时间等 | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | $0.002 / 次 |
| 按搜索词找 YouTube 视频，可按相关或播放数排、按发布时间筛：标题、频道、播放数、时长 | [`youtube.videos.search`](../apis/youtube/videos/search.md) | $0.001 / 次 |
| 按社区名取一页该 Reddit 社区的帖子，可按热门、最新或最高分排 | [`reddit.subreddits.posts.list`](../apis/reddit/subreddits/posts/list.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每 1,000 条帖子或视频，各平台各家多少钱？

每个数字都来自那一家自己的价格页或文档，2026-12-27 读取，链接在页尾。Apify 取页尾所列程序的基础单价，写免费套餐和 Business 套餐（每月 $999）两档，另收费的筛选和下载不计；EnsembleData 是月度套餐，写最低（每月 $100）和最高（每月 $1,400）两档，都指按 30 天、每天额度全部用完时。不排名次。

| 平台 | 官方接口 | DataXAPI | Apify（免费 / Business） | Bright Data | EnsembleData |
| --- | --- | --- | --- | --- | --- |
| X | $5.00（每条 $0.005，按量付费） | 约 $0.1（搜帖子，20 条一次） | $0.4 起，免费试用每月限 5 次、每次最多 10 条 | $1.5 | 没法折算：页面没写每次几条 |
| TikTok | Research API 只给非商业研究机构 | 约 $0.068（搜视频，30 条一次） | $3.7 / $1.7 | $1.5 | $0.11 / $0.05（关键词搜索） |
| Instagram | 只能查专业账号，话题 7 天内最多 30 个，要过审核；没写价格 | 账号帖子约 $0.168（12 条一次）；话题帖子约 $0.134（约 15 条一次） | $2.7 / $1.5 | $1.5 | $2.22 / $0.93（账号帖子） |
| YouTube | 免费，按配额：每天 100 次搜索，其他接口合计 10,000 单位 | 约 $0.05（搜视频，约 20 条一次） | $4.00 / $2.4 | $1.5 | $0.11 / $0.05（搜索） |
| Reddit | 商业用途要和 Reddit 另签协议，价格没公开 | 约 $0.08（社区帖子，25 条一次） | $1.15 / $0.6，另加 $0.003/次启动 | $1.5 | $0.15 / $0.06（社区帖子，条数取自它的价格页） |

## 同样搜三个词，去重后每千条多少钱？

2026-12-26，DataXAPI 在五个平台各搜 `espresso machine`、`running shoes`、`portable projector`，每词最多两页。**27 页实扣 $0.048，返回 607 条，按平台和搜索词分组去重后合计 596 条。** [下载 15 组明细 CSV](https://dataxapi.com/samples/social-search-2026-12-26.csv)

每个平台的实扣总额 ÷ 三个词各自按 ID 去重后的条数之和 × 1,000。比如 TikTok 搜 `portable projector`，两页 $0.004，60 条只有 54 个不同 ID。按原条数算每千条 $0.0667，按不同 ID 算 $0.0741，高 11.1%。

Instagram Reels 每词只给一页 10 条，都没有下一页。每千条是小样折算，不能保证能搜到一千条。这里只算关键词搜索，不含按账号取帖、详情、评论、下载或分析。结果和[单价](https://dataxapi.com/prices.json)会变。

使用默认排序，不限时间和地区。遇到限频后补齐原请求，每个完成的页面只计一次。不同词、不同平台之间不去重，未人工筛选相关性。

| 搜索 | 每页 | 页数 | 返回 → 去重 | 实扣 | 折每千条 |
| --- | --- | --- | --- | --- | --- |
| X 帖子 | $0.002 | 6 | 119 → 119 | $0.012 | $0.1008 |
| YouTube 视频 | $0.001 | 6 | 118 → 118 | $0.006 | $0.0508 |
| Instagram Reels | $0.002 | 3 | 30 → 30 | $0.006 | $0.2 |
| Reddit 帖子 | $0.002 | 6 | 161 → 161 | $0.012 | $0.0745 |
| TikTok 视频 | $0.002 | 6 | 179 → 168 | $0.012 | $0.0714 |

用 Node.js 先查 TikTok 每页报价：

```bash
npx --yes dataxapi show tiktok.videos.search
```

上面只查价。设置 `DATAXAPI_API_KEY` 后，取两页最多 $0.004，可运行 `npx --yes dataxapi call tiktok.videos.search 'query=portable projector' --pages 2 --max-price 0.002 --max-spend 0.004 --json`。

## 每 1,000 条评论呢？

按条收费时，评论和帖子可能有不同单价。按次收费时，还要看一次给几条。EnsembleData 的 Instagram 和 YouTube 评论在接口文档和价格页上写的单位数不一致，暂不折算。

| 平台 | DataXAPI | Apify（免费 / Business） | Bright Data | EnsembleData |
| --- | --- | --- | --- | --- |
| TikTok | $0.04（50 条一次） | $1.25 / $0.5 | $1.5 | $0.07 / $0.03 |
| Instagram | 约 $0.134（约 15 条一次） | $2.6 / $1.9 | $1.5 | 不列 |
| YouTube | $0.1（约 20 条一次） | $2.00 / $0.9 | $1.5 | 不列 |

## 怎么选才划算？

**量小、不固定**：按次付费、没有月费的划算。月度套餐写的每千条价，是额度用满时的价；EnsembleData 的额度按天给、当天不用就清零，用不满每条就更贵，月费照付。

**Apify 看套餐档位**：免费套餐每月含 $5 用量。按 Business 套餐（每月 $999）的单价估预算时，还要算上月费。

**平台多**：做出海营销往往同时要看几个平台。一把 Key 覆盖全部，就不用每个平台各开一家、各充一份钱；DataXAPI 同一把 Key 也能取抖音、小红书和公众号。

**官方接口**：YouTube 的免费配额够量小的场景用，读 1,000 条评论约用 10 个单位；X 官方对商业用途开放，每千条 $5；TikTok、Instagram、Reddit 的官方接口要审核，或不对商业用途开放。

DataXAPI 是美元余额，可以用支付宝按人民币付，也可以用银行卡，$10 起充，余额不过期；失败不收费，每次返回都写明这次扣了多少。

推特逐家对比见[推特（X）API 替代方案：每 1,000 条推文多少钱](x-twitter-api-alternatives-price-per-1000-tweets.md)；TikTok 见[TikTok 数据 API 替代方案：每 1,000 条视频、评论多少钱](tiktok-data-api-alternatives-price-per-1000-videos.md)；Instagram 见[Instagram API 多少钱：每 1,000 条帖子、评论、账号资料逐家对比](instagram-api-pricing-per-1000-posts-comments-profiles.md)。

## DataXAPI 各平台常用接口每次、每千条多少钱？

读的都是公开数据，不用你的平台账号。每千条按每次给多少条折算，条数来自各接口记录的真实返回。

| 想取什么 | 接口 | 每次 | 每 1,000 条 |
| --- | --- | --- | --- |
| X：按关键词搜帖子，约 20 条一次 | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 | 50 次 $0.1 |
| TikTok：按关键词搜视频，30 条一次 | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 | 34 次 $0.068 |
| TikTok：一条视频的评论，50 条一次 | [`tiktok.videos.comments.list`](../apis/tiktok/videos/comments/list.md) | $0.002 | 20 次 $0.04 |
| Instagram：一个账号的帖子，12 条一次 | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | $0.002 | 84 次 $0.168 |
| Instagram：一条帖子的评论，约 15 条一次 | [`instagram.posts.comments.list`](../apis/instagram/posts/comments/list.md) | $0.002 | 67 次 $0.134 |
| YouTube：按关键词搜视频，约 20 条一次 | [`youtube.videos.search`](../apis/youtube/videos/search.md) | $0.001 | 50 次 $0.05 |
| YouTube：一条视频的评论，约 20 条一次 | [`youtube.videos.comments.list`](../apis/youtube/videos/comments/list.md) | $0.002 | 50 次 $0.1 |
| Reddit：一个社区的帖子，25 条一次 | [`reddit.subreddits.posts.list`](../apis/reddit/subreddits/posts/list.md) | $0.002 | 40 次 $0.08 |

## 不写代码怎么取？

接上 DataXAPI 后直接说：“在 TikTok、Instagram 话题和 YouTube 上各搜 `camping gear`，各取 100 条，合成一张表：平台、账号、标题或正文、播放或点赞、发布时间、链接，再按平台数一下各有多少条播放过万”。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# X 帖子搜索，$0.002 / 次
npx dataxapi call x.posts.search 'query=weather forecast'

# TikTok 视频搜索，$0.002 / 次
npx dataxapi call tiktok.videos.search 'query=space station'

# Instagram 用户帖子，$0.002 / 次
npx dataxapi call instagram.users.posts.list 'username=nasa'

# X 帖子搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call x.posts.search 'query=weather forecast' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`x.posts.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 浏览 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| Our Earth Atmosphere 🌐🌏 50 websi… | T… | 238 | 37 | 8,357 | 2026-10-12 00:44 |
| There is a… | 🆅… | 74 | 7 | 1,041 | 2026-10-05 14:02 |
| Today’s weather forecast … Extre… | 🏛… | 24,819 | 819 | 1,645,722 | 2026-03-18 19:03 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-27。

- [X：X API pay-per-usage pricing and credits](https://docs.x.com/x-api/getting-started/pricing)
- [TikTok：Research API FAQ](https://developers.tiktok.com/doc/research-api-faq)
- [Meta 开发者文档：Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery)
- [Meta 开发者文档：话题搜索](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search)
- YouTube Data API：配额
- YouTube Data API：配额审计与扩容
- Reddit：Data API Terms
- Apify：Tweet Scraper V2
- Apify：TikTok Scraper
- Apify：TikTok Comments Scraper
- Apify：Instagram Scraper
- Apify：Instagram Comments Scraper
- Apify：YouTube Scraper
- Apify：YouTube Comments Scraper
- Apify：Reddit Scraper（automation-lab）
- Apify 价格页
- Bright Data：Scraper API 价格
- EnsembleData 价格页
- EnsembleData 接口文档

## 接着看

- [海外社媒数据接口怎么选：TikTok、Instagram、YouTube、X、Reddit、LinkedIn、Facebook、Threads 一张表说清](overseas-social-media-data-api-how-to-choose.md)
- [怎么查某个国家的 X 热搜？](how-to-get-x-trends-for-a-country.md)
- [怎么用 API 取一个 Reddit 社区历来或今年最高分的帖子？](reddit-top-posts-all-time.md)
- [ChatGPT 能读 TikTok 吗？](can-chatgpt-read-tiktok.md)
- [TikTok 评论怎么导出 CSV](export-tiktok-comments-csv.md)
- 教程：[导出一个 Instagram 账号的帖子，连评论一起](../guides/export-instagram-posts-and-comments.md)
- 教程：[批量下载 YouTube 字幕：按频道或链接导出 txt 和 srt，不怕 IP 被封](../guides/youtube-transcripts-bulk.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/social-media-data-api-price-per-1000-posts/
