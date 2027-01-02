# 社媒数据接口给 AI 用要多少 token？每个接口逐个实测

226 个接口各取一份录制的真实返回逐个数过：平台原始 JSON 合计 919.4 万 token，AI 通过 DataXAPI 的 MCP 读到 45.2 万 token，少 95%；直接调接口拿到的 JSON 96.1 万 token，少 90%。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按搜索词取一页抖音视频，可按最新或最多点赞排序、按发布时间筛选：文案、作者及粉丝数、互动数 | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 / 次 |
| 按关键词搜索 TikTok 视频，每页 30 条，可按相关度、点赞数或发布时间排，可限定发布时间 | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 / 次 |
| 按搜索词取一页小红书笔记：标题、正文、作者、互动数、图片，链接带访问令牌可直接打开 | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 / 次 |
| 按搜索词取一页微博，新发的在前：正文（长微博在这里是截短的）、作者和粉丝数、点赞、评论、转发数、视频播放数、图片、话题 | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 / 次 |
| 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者等 | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 / 次 |
| 按搜索词取一页 B 站视频，可按相关度、最新或播放最多排：标题、UP 主、播放、点赞、收藏、评论数、时长 | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 怎么测的

每个接口取一份录制的真实返回，就是接口页上展示的那份。三组数：平台原始 JSON 是平台接口返回的原样；DataXAPI JSON 是直接调接口拿到的默认返回，`meta`、计费信息都算在内；AI 读到的是 MCP 交给模型的文本（精简档，带第一行的说明）。三组都由线上同一套代码从同一份录制算出，用 GPT-4o 的 o200k 分词器数，2026-11-06 统计。

一次返回多少条由平台定，所以比的是同一份数据的三种形态，不是条数。少数只回几个数字的接口（阅读数、转写这类），加上统一的说明后反而多几十到几百 token，表里照实列出。

## 一次任务的总成本

一次任务的成本 = 调用费 + 模型读返回的 token 费 + 等待时间。按每百万输入 token 3 美元算，AI 读一页原始的抖音视频搜索结果要 $0.56，比这一页的调用费 $0.02 还贵；通过 DataXAPI 读同一页是 $0.005。

## 每个接口的实测

单位是 token。接口名链接在页末的接口列表里，每个接口页上有这份录制的返回。

| 接口 | 平台原始 JSON | DataXAPI JSON | AI 经 MCP 读到 | AI 读到的少 |
| --- | --- | --- | --- | --- |
| `douyin.comments.replies.list` | 1.8 万 | 4,272 | 2,957 | 83% |
| `douyin.hashtags.videos.list` | 36.5 万 | 2,876 | 1,986 | 99% |
| `bilibili.comments.replies.list` | 2.6 万 | 3,150 | 2,418 | 91% |
| `bilibili.trends.list` | 2,783 | 1,186 | 1,165 | 58% |
| `bilibili.users.get` | 4.4 万 | 231 | 139 | 100% |
| `bilibili.users.videos.list` | 1.3 万 | 6,060 | 5,984 | 54% |
| `bilibili.videos.comments.list` | 9.2 万 | 3,004 | 2,176 | 98% |
| `bilibili.videos.get` | 7.3 万 | 398 | 279 | 100% |
| `bilibili.videos.search` | 1 万 | 4,576 | 3,325 | 67% |
| `bilibili.videos.trending` | 1.3 万 | 4,764 | 3,882 | 70% |
| `douyin.index.brands.history` | 7,479 | 1,138 | 1,086 | 85% |
| `douyin.index.brands.metrics` | 573 | 274 | 222 | 61% |
| `douyin.index.creators.videos.list` | 3.4 万 | 3,866 | 3,748 | 89% |
| `douyin.index.creators.audience.get` | 1.3 万 | 6,010 | 5,928 | 53% |
| `douyin.index.creators.metrics` | 544 | 294 | 242 | 56% |
| `douyin.index.keywords.audience.get` | 2.3 万 | 2,572 | 2,520 | 89% |
| `douyin.index.keywords.history` | 1.2 万 | 1,967 | 1,892 | 84% |
| `douyin.index.keywords.related` | 3.7 万 | 8,123 | 8,222 | 78% |
| `douyin.index.trends.list` | 3,077 | 833 | 792 | 74% |
| `douyin.index.videos.search` | 1.1 万 | 4,047 | 2,290 | 80% |
| `douyin.trends.list` | 2.9 万 | 1,613 | 1,592 | 95% |
| `douyin.users.get` | 3,534 | 357 | 236 | 93% |
| `douyin.users.history` | 684 | 329 | 193 | 72% |
| `douyin.users.search` | 7,272 | 5,417 | 3,620 | 50% |
| `douyin.users.videos.list` | 58.4 万 | 6,740 | 4,597 | 99% |
| `douyin.videos.comments.list` | 2.3 万 | 4,403 | 2,978 | 87% |
| `douyin.videos.get` | 3.1 万 | 417 | 269 | 99% |
| `douyin.videos.metrics` | 331 | 221 | 124 | 63% |
| `douyin.videos.related` | 38.4 万 | 3,350 | 2,405 | 99% |
| `douyin.videos.search` | 18.7 万 | 2,329 | 1,622 | 99% |
| `douyin.videos.trending` | 5,411 | 1,791 | 1,142 | 79% |
| `douyin.xingtu.creators.rates.get` | 1,085 | 258 | 206 | 81% |
| `kuaishou.comments.replies.list` | 4,969 | 1,754 | 934 | 81% |
| `kuaishou.trends.list` | 3,451 | 1,645 | 1,622 | 53% |
| `kuaishou.users.get` | 3,856 | 216 | 100 | 97% |
| `kuaishou.users.search` | 1.4 万 | 2,520 | 1,127 | 92% |
| `kuaishou.users.videos.list` | 12.5 万 | 4,462 | 3,136 | 97% |
| `kuaishou.videos.comments.list` | 1.5 万 | 6,097 | 3,658 | 76% |
| `kuaishou.videos.get` | 4,534 | 383 | 236 | 95% |
| `kuaishou.videos.search` | 10 万 | 2,248 | 1,521 | 98% |
| `telegram.channels.get` | 348 | 408 | 106 | 70% |
| `telegram.channels.messages.list` | 1.7 万 | 3,623 | 2,744 | 84% |
| `telegram.messages.get` | 683 | 345 | 246 | 64% |
| `x.communities.posts.list` | 1.5 万 | 4,325 | 3,274 | 78% |
| `x.lists.posts.list` | 4.4 万 | 1.7 万 | 1.3 万 | 71% |
| `x.posts.article.get` | 3,598 | 2,405 | 323 | 91% |
| `x.posts.get` | 1,464 | 388 | 265 | 82% |
| `facebook.pages.get` | 1,552 | 463 | 140 | 91% |
| `facebook.pages.posts.list` | 2,996 | 1,724 | 742 | 75% |
| `facebook.posts.comments.list` | 9,236 | 4,056 | 1,646 | 82% |
| `facebook.posts.get` | 2,366 | 518 | 188 | 92% |
| `google.ads.get` | 1,563 | 344 | 210 | 87% |
| `google.advertisers.ads.list` | 5,319 | 5,836 | 5,083 | 4% |
| `google.advertisers.search` | 438 | 374 | 313 | 29% |
| `linkedin.ads.get` | 712 | 636 | 255 | 64% |
| `linkedin.ads.search` | 1.3 万 | 9,534 | 3,348 | 74% |
| `linkedin.companies.get` | 3,521 | 436 | 213 | 94% |
| `linkedin.companies.posts.list` | 2,037 | 2,198 | 1,793 | 12% |
| `linkedin.posts.get` | 879 | 532 | 246 | 72% |
| `linkedin.posts.search` | 1.6 万 | 7,972 | 2,221 | 86% |
| `meta.ads.get` | 4,168 | 1,754 | 162 | 96% |
| `meta.ads.search` | 9.5 万 | 3.6 万 | 5,345 | 94% |
| `meta.ads.transcript.get` | 222 | 275 | 188 | 15% |
| `meta.advertisers.ads.list` | 13.2 万 | 5.2 万 | 3,736 | 97% |
| `meta.advertisers.search` | 4,631 | 3,825 | 276 | 94% |
| `threads.posts.get` | 8.4 万 | 561 | 205 | 100% |
| `threads.posts.search` | 5.5 万 | 1 万 | 2,621 | 95% |
| `threads.users.get` | 1,462 | 451 | 108 | 93% |
| `threads.users.posts.list` | 21 万 | 1.8 万 | 2,252 | 99% |
| `instagram.comments.replies.list` | 6,236 | 5,634 | 1,302 | 79% |
| `instagram.hashtags.posts.list` | 10.3 万 | 1.7 万 | 5,982 | 94% |
| `instagram.posts.comments.list` | 5,620 | 5,476 | 1,287 | 77% |
| `instagram.posts.get` | 1.4 万 | 941 | 236 | 98% |
| `instagram.posts.transcript.get` | 168 | 230 | 177 | — |
| `instagram.users.get` | 5.9 万 | 414 | 106 | 100% |
| `instagram.users.posts.list` | 33.6 万 | 1.2 万 | 2,359 | 99% |
| `instagram.users.search` | 2 万 | 1.7 万 | 2,023 | 90% |
| `tiktok.ads.search` | 1,955 | 1,689 | 1,615 | 17% |
| `tiktok.ads.get` | 956 | 406 | 166 | 83% |
| `tiktok.comments.replies.list` | 3.3 万 | 5,480 | 2,652 | 92% |
| `tiktok.creative_center.ads.get` | 1,884 | 287 | 163 | 91% |
| `tiktok.creative_center.ads.search` | 1.7 万 | 2,148 | 2,104 | 88% |
| `tiktok.hashtags.videos.list` | 62.1 万 | 6,419 | 2,937 | 100% |
| `tiktok.users.get` | 731 | 299 | 105 | 86% |
| `tiktok.users.search` | 9.3 万 | 6,289 | 1,816 | 98% |
| `tiktok.users.videos.list` | 27 万 | 3,293 | 1,595 | 99% |
| `tiktok.videos.comments.list` | 8.9 万 | 1.2 万 | 5,335 | 94% |
| `tiktok.videos.get` | 2.7 万 | 456 | 221 | 99% |
| `tiktok.videos.search` | 91.9 万 | 1.1 万 | 5,767 | 99% |
| `tiktok.videos.transcript.get` | 1,115 | 1,386 | 217 | 81% |
| `weibo.comments.replies.list` | 7 万 | 2,946 | 1,809 | 97% |
| `weibo.posts.comments.list` | 4.9 万 | 3,644 | 2,123 | 96% |
| `weibo.posts.get` | 7,330 | 529 | 327 | 96% |
| `weibo.posts.likers.list` | 4.6 万 | 7,657 | 2,784 | 94% |
| `weibo.posts.search` | 14.5 万 | 2,715 | 1,530 | 99% |
| `weibo.trends.list` | 5,707 | 1,258 | 1,237 | 78% |
| `weibo.users.followers.list` | 2 万 | 3,023 | 1,166 | 94% |
| `weibo.users.get` | 908 | 243 | 108 | 88% |
| `weibo.users.posts.list` | 19.7 万 | 7,516 | 3,677 | 98% |
| `weibo.users.search` | 2,419 | 2,206 | 691 | 71% |
| `x.posts.quotes.list` | 3.6 万 | 3,820 | 2,792 | 92% |
| `x.posts.replies.list` | 3,467 | 1,577 | 1,061 | 69% |
| `x.posts.retweeters.list` | 2,850 | 2,699 | 2,655 | 7% |
| `x.posts.search` | 3.6 万 | 1.1 万 | 4,385 | 88% |
| `x.threads.posts.list` | 5,395 | 1,950 | 1,315 | 76% |
| `x.trends.list` | 793 | 467 | 423 | 47% |
| `x.users.followers.list` | 3,112 | 2,203 | 1,316 | 58% |
| `x.users.following.list` | 4 万 | 2.5 万 | 1.6 万 | 61% |
| `x.users.get` | 258 | 193 | 92 | 64% |
| `x.users.mentions.list` | 2.6 万 | 7,724 | 3,780 | 86% |
| `x.users.posts.list` | 1.1 万 | 5,149 | 3,545 | 68% |
| `x.users.search` | 4,542 | 2,878 | 1,834 | 60% |
| `xiaohongshu.images.search` | 2.8 万 | 1.1 万 | 7,413 | 73% |
| `xiaohongshu.notes.get` | 9,619 | 1,442 | 417 | 96% |
| `xiaohongshu.comments.replies.list` | 2,211 | 1,156 | 850 | 62% |
| `xiaohongshu.notes.comments.list` | 4,683 | 2,042 | 1,461 | 69% |
| `xiaohongshu.notes.search` | 5.1 万 | 1 万 | 3,600 | 93% |
| `xiaohongshu.pgy.keywords.history` | 1.2 万 | 4,443 | 2,094 | 82% |
| `xiaohongshu.pgy.keywords.related` | 4,085 | 2,734 | 2,757 | 33% |
| `xiaohongshu.topics.notes.list` | 5.8 万 | 1.4 万 | 4,320 | 93% |
| `xiaohongshu.topics.get` | 1,038 | 174 | 125 | 88% |
| `xiaohongshu.trends.list` | 1 万 | 668 | 650 | 94% |
| `xiaohongshu.users.get` | 3,263 | 342 | 234 | 93% |
| `xiaohongshu.users.notes.list` | 4.9 万 | 7,269 | 4,132 | 92% |
| `xiaohongshu.users.search` | 3,827 | 2,369 | 1,224 | 68% |
| `youtube.channels.get` | 1,140 | 360 | 214 | 81% |
| `youtube.channels.search` | 3,758 | 3,693 | 2,128 | 43% |
| `youtube.channels.videos.list` | 1.6 万 | 1.3 万 | 6,784 | 58% |
| `youtube.comments.replies.list` | 3,164 | 2,167 | 1,493 | 53% |
| `youtube.videos.comments.list` | 7,454 | 3,844 | 2,430 | 67% |
| `youtube.videos.get` | 6,574 | 609 | 362 | 94% |
| `youtube.videos.search` | 6,664 | 5,377 | 2,093 | 69% |
| `youtube.videos.transcript.get` | 3,239 | 1,991 | 189 | 94% |
| `wechat_channels.users.get` | 555 | 272 | 138 | 75% |
| `wechat_channels.videos.get` | 2,137 | 378 | 289 | 86% |
| `wechat_channels.videos.comments.list` | 7,000 | 7,114 | 4,818 | 31% |
| `wechat_channels.videos.share_link.get` | 341 | 130 | 78 | 77% |
| `wechat_channels.users.collections.list` | 855 | 410 | 149 | 83% |
| `wechat_channels.collections.videos.list` | 3.6 万 | 3,622 | 3,546 | 90% |
| `wechat_channels.users.videos.list` | 3.5 万 | 6,625 | 6,549 | 81% |
| `wechat_channels.videos.search` | 8,252 | 2,668 | 1,476 | 82% |
| `wechat.posts.search` | 1.4 万 | 5,573 | 4,344 | 69% |
| `wechat_mp.accounts.articles.list` | 7,634 | 2,184 | 2,122 | 72% |
| `wechat_mp.accounts.get` | 439 | 149 | 82 | 81% |
| `wechat_mp.articles.comments.list` | 2,930 | 1,317 | 650 | 78% |
| `wechat_mp.articles.get` | 7,198 | 949 | 686 | 90% |
| `wechat_mp.articles.metrics` | 55 | 239 | 150 | — |
| `wechat_mp.comments.replies.list` | 2,223 | 1,036 | 577 | 74% |
| `wechat_channels.backup.users.get` | 725 | 265 | 127 | 82% |
| `wechat_channels.backup.users.videos.list` | 2.5 万 | 6,539 | 6,465 | 74% |
| `wechat.backup.posts.search` | 2.5 万 | 5,477 | 4,290 | 83% |
| `wechat.accounts.search` | 1.2 万 | 1,687 | 684 | 94% |
| `wechat_channels.backup.videos.search` | 2.2 万 | 3,571 | 2,239 | 90% |
| `wechat_mp.accounts.search` | 509 | 390 | 142 | 72% |
| `wechat_mp.accounts.owner.get` | 262 | 186 | 85 | 68% |
| `wechat.index.keywords.history` | 1,121 | 942 | 864 | 23% |
| `wechat.keywords.related` | 84 | 349 | 281 | — |
| `wechat.miniprograms.search` | 1.5 万 | 5,100 | 2,427 | 84% |
| `wechat_channels.users.search` | 593 | 387 | 191 | 68% |
| `wechat_channels.videos.metrics` | 158 | 318 | 227 | — |
| `wechat_channels.comments.replies.list` | 7,111 | 3,118 | 2,157 | 70% |
| `wechat_channels.users.live_replays.list` | 8.5 万 | 6,255 | 6,146 | 93% |
| `reddit.posts.comments.list` | 1 万 | 2,510 | 1,738 | 83% |
| `reddit.posts.get` | 5,990 | 914 | 337 | 94% |
| `reddit.posts.search` | 3.8 万 | 4,717 | 1,479 | 96% |
| `reddit.posts.trending` | 3.2 万 | 3,019 | 1,393 | 96% |
| `reddit.subreddits.posts.list` | 7,134 | 3,365 | 3,194 | 55% |
| `reddit.trends.list` | 471 | 206 | 139 | 70% |
| `reddit.users.get` | 1,169 | 272 | 120 | 90% |
| `reddit.users.posts.list` | 6.1 万 | 8,362 | 3,953 | 94% |
| `zhihu.answers.comments.list` | 1.1 万 | 1,833 | 1,369 | 88% |
| `zhihu.answers.get` | 9,855 | 2,313 | 645 | 93% |
| `zhihu.articles.get` | 7,002 | 2,416 | 505 | 93% |
| `zhihu.columns.articles.list` | 11.5 万 | 4.8 万 | 8,340 | 93% |
| `zhihu.comments.replies.list` | 1.6 万 | 3,750 | 2,929 | 82% |
| `zhihu.pins.get` | 4,087 | 491 | 358 | 91% |
| `zhihu.posts.search` | 19.4 万 | 5.7 万 | 9,901 | 95% |
| `zhihu.questions.answers.list` | 12.8 万 | 2.6 万 | 1.1 万 | 92% |
| `zhihu.questions.get` | 419 | 249 | 172 | 59% |
| `zhihu.trends.list` | 1.6 万 | 1,992 | 1,919 | 88% |
| `zhihu.users.answers.list` | 6.1 万 | 1.9 万 | 9,077 | 85% |
| `zhihu.users.articles.list` | 3.4 万 | 1.4 万 | 9,794 | 71% |
| `zhihu.users.followers.list` | 7,982 | 2,528 | 1,649 | 79% |
| `zhihu.users.get` | 989 | 252 | 144 | 85% |
| `zhihu.users.pins.list` | 9.2 万 | 6,143 | 4,170 | 95% |
| `zhihu.users.search` | 1.4 万 | 2,470 | 1,543 | 89% |
| `reddit.subreddits.get` | 4,663 | 247 | 105 | 98% |
| `reddit.users.subreddits.list` | 6,775 | 3,971 | 1,374 | 80% |
| `x.communities.get` | 2,110 | 195 | 122 | 94% |
| `tiktok.shop.products.get` | 8,095 | 653 | 177 | 98% |
| `tiktok.shop.products.reviews.list` | 5,096 | 4,041 | 1,429 | 72% |
| `tiktok.shop.products.search` | 2.3 万 | 5,285 | 2,426 | 89% |
| `tiktok.shop.sellers.products.list` | 1.2 万 | 4,815 | 2,286 | 81% |
| `xiaohongshu.shop.products.get` | 2.2 万 | 626 | 168 | 99% |
| `xiaohongshu.shop.products.reviews.list` | 1.6 万 | 4,436 | 1,093 | 93% |
| `xiaohongshu.shop.products.search` | 17 万 | 3,378 | 1,940 | 99% |
| `x.communities.members.list` | 3,408 | 2,270 | 1,379 | 60% |
| `x.lists.followers.list` | 3,663 | 2,553 | 1,511 | 59% |
| `x.lists.members.list` | 3,801 | 2,721 | 1,684 | 56% |
| `linkedin.posts.transcript.get` | 515 | 573 | 214 | 58% |
| `reddit.posts.transcript.get` | 1,386 | 225 | 103 | 93% |
| `x.posts.transcript.get` | 86 | 170 | 117 | — |
| `tiktok.users.followers.list` | 16.2 万 | 1.2 万 | 3,595 | 98% |
| `youtube.channels.posts.list` | 4,221 | 2,227 | 2,033 | 52% |
| `youtube.posts.get` | 301 | 425 | 268 | 11% |
| `pinterest.pins.get` | 4,291 | 543 | 325 | 92% |
| `pinterest.pins.search` | 3.9 万 | 3,746 | 2,232 | 94% |
| `douyin.xingtu.creators.search` | 2.9 万 | 2,302 | 771 | 97% |
| `douyin.xingtu.creators.get` | 1,376 | 289 | 151 | 89% |
| `douyin.xingtu.creators.audience.get` | 1,897 | 2,112 | 2,061 | — |
| `douyin.xingtu.creators.metrics` | 524 | 231 | 159 | 70% |
| `douyin.xingtu.creators.videos.list` | 7,895 | 2,685 | 2,531 | 68% |
| `douyin.xingtu.creators.keywords.get` | 467 | 315 | 263 | 44% |
| `douyin.xingtu.creators.scores.get` | 550 | 274 | 222 | 60% |
| `douyin.xingtu.creators.content_mix.get` | 556 | 292 | 240 | 57% |
| `douyin.xingtu.creators.conversion.get` | 442 | 208 | 155 | 65% |
| `douyin.xingtu.campaigns.list` | 1.2 万 | 1.3 万 | 9,150 | 25% |
| `xiaohongshu.pgy.creators.search` | 2.7 万 | 2,830 | 1,416 | 95% |
| `xiaohongshu.pgy.creators.get` | 1,114 | 224 | 115 | 90% |
| `xiaohongshu.pgy.creators.audience.get` | 1,414 | 1,528 | 1,454 | — |
| `xiaohongshu.pgy.creators.metrics` | 3,378 | 238 | 101 | 97% |
| `xiaohongshu.pgy.creators.notes.list` | 1,458 | 1,235 | 766 | 47% |
| `bilibili.backup.users.videos.list` | 20.2 万 | 2,083 | 2,003 | 99% |
| `douyin.backup.users.videos.list` | 28.4 万 | 4,337 | 2,900 | 99% |
| `douyin.backup.videos.search` | 25.6 万 | 3,457 | 2,377 | 99% |
| `weibo.backup.trends.list` | 7,162 | 1,259 | 1,238 | 83% |

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# 抖音视频搜索，$0.02 / 次
npx dataxapi call douyin.videos.search 'query=露营'

# TikTok 视频搜索，$0.002 / 次
npx dataxapi call tiktok.videos.search 'query=space station'

# 小红书笔记搜索，$0.02 / 次
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# 抖音视频搜索连取 5 页，花到上限就停，存成文件
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out 结果.json
```

## 返回长什么样

`douyin.videos.search` 在 2026-10-12 录下的返回，数字和日期是真的，名称和文字是示意：

| 标题或正文 | 作者 | 赞 | 评论 | 分享 | 发布时间 (UTC) |
| --- | --- | --- | --- | --- | --- |
| 露营猝不及防遇上大暴雨，全员挤在一顶帐篷里避雨。外面狂风大雨，帐… | 大… | 96,505 | 2,219 | 60,467 | 2026-09-11 01:32 |
| 沉浸式床车电车雪地露营⛺️零下60度精致女生户外蒸… | 玛… | 148,755 | 6,201 | 51,879 | 2026-01-17 12:01 |
| 沉浸式露营车解压生活，改装车雨中露营，户外暴雨宿营… | 林… | 435 | 15 | 49 | 2026-09-12 12:55 |

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 接着看

- [社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？](api-response-too-many-tokens.md)
- [一个 Key 调小红书、抖音、公众号：社媒数据 API 聚合怎么选](one-key-china-social-data-api.md)
- [DataXAPI 和阿里的 DataX 是一回事吗](dataxapi-is-not-datax.md)
- [DeepSeek 能查抖音、小红书、公众号的数据吗？让它真的调接口的两种接法](deepseek-social-media-data.md)
- [豆包能查抖音、小红书、公众号的数据吗？在豆包电脑客户端里加一个自定义插件](doubao-social-media-data.md)
- 教程：[给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](../guides/data-for-ai-assistants.md)
- 教程：[Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](../guides/social-data-in-dify-coze-n8n.md)
- 各平台一张表：[按关键词搜内容的接口：小红书、抖音、公众号、微博、知乎、B 站、X、TikTok 等平台](../data-types/search.md)

---

价格是 2027-01-02 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/social-media-api-token-benchmark/
