# 海外社媒数据接口怎么选：TikTok、Instagram、YouTube、X、Reddit、LinkedIn、Facebook、Threads 一张表说清

先看你要的是自己账号的后台数据，还是别人公开的内容。后一种，DataXAPI 同一把 Key 能查这八个平台的公开内容，搜一次 TikTok 视频 $0.002，1,000 条 X 帖子约 $0.1，1,000 条 TikTok 视频约 $0.068，不用各平台的开发者账号。要分析评论原文，按下面的表选入口。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词搜索 TikTok 视频，每页 30 条，可按相关度、点赞数或发布时间排，可限定发布时间 | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 / 次 |
| 按账号名取一页 Instagram 用户发布的帖子，每页 12 条，可只要 Reels：文案、点赞评论播放数、发布时间等 | [`instagram.users.posts.list`](../apis/instagram/users/posts/list.md) | $0.002 / 次 |
| 按搜索词找 YouTube 视频，可按相关或播放数排、按发布时间筛：标题、频道、播放数、时长 | [`youtube.videos.search`](../apis/youtube/videos/search.md) | $0.001 / 次 |
| 按搜索词找 X 帖子，可按热门或最新排 | [`x.posts.search`](../apis/x/posts/search.md) | $0.002 / 次 |
| 按社区名取一页该 Reddit 社区的帖子，可按热门、最新或最高分排 | [`reddit.subreddits.posts.list`](../apis/reddit/subreddits/posts/list.md) | $0.002 / 次 |
| 按搜索词找公开的 LinkedIn 帖子：正文、作者、发布时间、点赞（全部心情）数、评论数 | [`linkedin.posts.search`](../apis/linkedin/posts/search.md) | $0.002 / 次 |
| 按主页的编号、账号名或链接取一页 Facebook 主页发的帖子：正文、发布时间、点赞（全部心情）数、评论数、图片 | [`facebook.pages.posts.list`](../apis/facebook/pages/posts/list.md) | $0.002 / 次 |
| 按搜索词找 Threads 帖子：正文、作者、发布时间、点赞、回复、转发 | [`threads.posts.search`](../apis/threads/posts/search.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 先回答三个问题

**数据是谁的？** 自己账号的曝光、完播和粉丝画像，在平台后台和官方接口里。竞品、达人、关键词下的公开内容，数据接口能取。

**要几个平台？** 只做一个平台，看单价和一次给几条。要同时看三四个，花时间的是每家各注册一次、各写一套字段、各充一份钱。

**谁来用？** 运营自己用，在 AI 助手里说一句话就能出表；接进系统、每天自动跑，看的是接口文档、翻页和报错写得清不清楚。DataXAPI 两种都能用：[接到 AI 助手](https://dataxapi.com/zh/mcp/?ref=gh-answers)或直接调接口。

## 八个平台各能拿什么，多少钱？

“一次几条”是 2026 年 12 月 23 日我们逐个调用时实际回来的数量，同一个接口换个词会略有出入。后面的价格是调一次的价。“评论原文”一列点进去就是对应的接口。

| 平台 | 能拿到的公开数据 | 评论原文 | 搜关键词 | 取一个账号或社区的内容 |
| --- | --- | --- | --- | --- |
| TikTok | 视频、账号、粉丝列表、逐字稿、热门榜、TikTok Shop 商品和评价、广告库 | [能取](../apis/tiktok/videos/comments/list.md) | 30 条，$0.002 | 10 条，$0.002 |
| Instagram | 帖子、Reels、快拍、点赞的人、粉丝列表、话题、地点 | [能取](../apis/instagram/posts/comments/list.md) | 话题 15 条，$0.002 | 12 条，$0.002 |
| YouTube | 视频、Shorts、频道、字幕文字 | [能取](../apis/youtube/videos/comments/list.md) | 19 条，$0.001 | 30 条，$0.002 |
| X（推特） | 帖子、引用、转发的人、粉丝和关注、列表、长文、热门话题 | [能取回复](../apis/x/posts/replies/list.md) | 20 条，$0.002 | 20 条，$0.002 |
| Reddit | 帖子、社区资料、用户发言 | [能取](../apis/reddit/posts/comments/list.md)，带回复关系 | 7 条，$0.002 | 社区 25 条，$0.002 |
| LinkedIn | 公开帖子、公司主页、个人公开资料、招聘、广告库 | [能取](../apis/linkedin/posts/comments/list.md) | 10 条，$0.002 | 公司 10 条，$0.002 |
| Facebook | 公共主页的帖子和 Reels、公开活动、Marketplace 商品 | [能取](../apis/facebook/posts/comments/list.md) | 19 条，$0.025 | 主页 3 条，$0.002 |
| Threads | 公开帖子、账号资料 | 给回复数 | 20 条，$0.002 | 按关键词取 |

## 真跑一次：同一个词，八个平台

假设你卖空气炸锅，想知道海外怎么聊它。2026 年 12 月 23 日，我们拿 `air fryer` 在八个平台各搜一次：Instagram 用的是 Reels 搜索，回来 10 条；其余七个平台用上表的搜索，回来 125 条。8 次调用共 135 条，扣 $0.038，其中 Facebook 搜索占 $0.025。TikTok 排第一的视频有 591 万播放、5.4 万收藏，作者只有 5.8 万粉丝。

在 AI 助手里做同一件事，就说：“用 `air fryer` 在 TikTok、Instagram、YouTube、X、Reddit、LinkedIn、Facebook、Threads 各搜一次，合成一张表：平台、作者、标题或正文、互动数、发布时间、链接。没有的数留空，不要写 0。最多花 $0.05。”注册送的 $0.1 试用，够这样搜两遍。

## 官方接口给不给商用？

下面都是 2026 年 12 月 23 日在官方文档上读到的。官方接口由平台直接提供，先看申请条件：

| 平台 | 官方接口的条件 |
| --- | --- |
| TikTok | Research API 给符合条件并获批的非营利研究者。官方问答写明，创作者、广告主和商业用户不能申请 |
| Instagram | 话题搜索要用专业账号，并通过应用审核；一个账号 7 天内最多查 30 个不同话题 |
| Facebook | 读不归你管的公共主页，要开通 Page Public Content Access，需应用审核和企业认证 |
| Threads | 关键词搜索要单独申请权限，批准前只能搜到自己的帖子；批准后 24 小时最多 2,200 次 |
| YouTube | 免费，按配额：默认每天搜索 100 次，上传另计，其余共 10,000 单位 |
| X | 按量付费，读一条帖子 $0.005，即 1,000 条 $5；按量付费每个计费月最多读 300 万条 |
| Reddit | 商业用途要另签协议 |
| LinkedIn | 多数权限要 LinkedIn 批准；机构帖子接口只能读你有管理角色的公司主页 |

## 几个会让预算算错的地方

**按次收费，要看一次给几条。** 同样 $0.002 一次，TikTok 搜索回 30 条，Facebook 主页回 3 条，折到每条差 10 倍。算预算前先各调一次。五个平台每 1,000 条的帖子价、评论价，在[每 1,000 条帖子多少钱](social-media-data-api-price-per-1000-posts.md)那页。

**有的搜索只有一页。** 那天 Threads、Facebook 的帖子搜索和 Instagram 的 Reels 搜索都没有下一页。要 1,000 条，得换几十个词或话题，再按编号去重，不是把页数调大。

**不同平台的互动数不能直接比。** Reddit 给的是得分，LinkedIn 只有点赞和评论，YouTube 的搜索结果只有播放数。合表时留空，别填 0，否则平均值就错了。

**搜索结果的新旧混在一起。** 我们那次 Instagram 话题页第一条是 2025 年 9 月的。要看近况，按发布时间再筛一遍。

## DataXAPI 适合哪些活？

**适合：** 一次要看几个海外平台的出海团队；想在 AI 助手里直接问的运营；用量时多时少，不想付月费的人；国内国外一起看的品牌，同一把 Key 还能读抖音、小红书和公众号。$10 起充，余额不过期，可以用支付宝。

定了平台以后，接着看具体做法：[Reddit 帖子和评论批量抓取](reddit-posts-comments-bulk.md)、[谷歌地图商家和评价批量采集](google-maps-places-reviews-bulk.md)、[推特接口每 1,000 条多少钱](x-twitter-api-alternatives-price-per-1000-tweets.md)、[推特旧接口停服后怎么换](https://dataxapi.com/zh/answers/twitterapi-io-alternative/?ref=gh-answers)、[TikTok 数据接口比价](tiktok-data-api-alternatives-price-per-1000-videos.md)、[Instagram 接口多少钱](instagram-api-pricing-per-1000-posts-comments-profiles.md)。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# TikTok 视频搜索，$0.002 / 次
npx dataxapi call tiktok.videos.search 'query=space station'

# Instagram 用户帖子，$0.002 / 次
npx dataxapi call instagram.users.posts.list 'username=nasa'

# YouTube 视频搜索，$0.001 / 次
npx dataxapi call youtube.videos.search 'query=meteor shower'

# TikTok 视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call tiktok.videos.search 'query=space station' --pages 5 --max-spend 0.01 --out 结果.json
```

## 返回长什么样

`tiktok.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 播放 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| What if the stars you're watchin… | C… | 353 | 11 | 19 | 7,561 | 2026-10-11 23:17 |
| Into the Eye of a Dying Star 🌌 J… | C… | 1,511 | 30 | 33 | 36,055 | 2026-09-29 16:12 |
| Zooming Into a Young Star’s Cosm… | C… | 3,202 | 54 | 95 | 70,498 | 2026-09-14 14:23 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-23。

- [TikTok：Research API 常见问题](https://developers.tiktok.com/doc/research-api-faq)
- [Meta：Instagram 话题搜索](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search)
- [Meta：Page Public Content Access](https://developers.facebook.com/docs/features-reference/page-public-content-access)
- [Meta：Threads 关键词搜索](https://developers.facebook.com/docs/threads/keyword-search/)
- [YouTube Data API：配额](https://developers.google.com/youtube/v3/determine_quota_cost)
- [X：API 按量付费价格](https://docs.x.com/x-api/getting-started/pricing)
- Reddit：Data API 条款
- [LinkedIn：API 权限说明](https://learn.microsoft.com/en-us/linkedin/shared/authentication/getting-access)
- [LinkedIn：帖子接口的权限](https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api)

## 接着看

- [做出海营销，海外社媒数据用什么 API 划算：X、TikTok、Instagram、YouTube、Reddit 每 1,000 条价格对比](social-media-data-api-price-per-1000-posts.md)
- [怎么查某个国家的 X 热搜？](how-to-get-x-trends-for-a-country.md)
- [怎么用 API 取一个 Reddit 社区历来或今年最高分的帖子？](reddit-top-posts-all-time.md)
- [ChatGPT 能读 TikTok 吗？](can-chatgpt-read-tiktok.md)
- [TikTok 评论怎么导出 CSV](export-tiktok-comments-csv.md)
- 教程：[导出一个 Instagram 账号的帖子，连评论一起](../guides/export-instagram-posts-and-comments.md)
- 教程：[批量下载 YouTube 字幕：按频道或链接导出 txt 和 srt，不怕 IP 被封](../guides/youtube-transcripts-bulk.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/overseas-social-media-data-api-how-to-choose/
