# How many tokens does a social media API response take in an AI? Every endpoint measured

Every one of 226 endpoints counted on one recorded real response: the platforms' raw JSON comes to 9.2M tokens, what an AI reads through DataXAPI's MCP server to 452k, 95% fewer; the JSON of a direct API call to 961k, 90% fewer. The $0.10 trial credit is spent at each endpoint’s price. Failed calls are free.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Search Douyin videos by terms, a page at a time, sorted by relevance, newest or most liked and filtered by time posted: caption | [`douyin.videos.search`](../apis/douyin/videos/search.md) | $0.02 a call |
| Search TikTok videos by keyword, 30 a page | [`tiktok.videos.search`](../apis/tiktok/videos/search.md) | $0.002 a call |
| Search Xiaohongshu notes by terms: title, text, author, engagement counts, images, and a link that opens | [`xiaohongshu.notes.search`](../apis/xiaohongshu/notes/search.md) | $0.02 a call |
| Get a page of Weibo posts for search terms, newest first: text (a long post is cut short here), author and follower count, likes, comments | [`weibo.posts.search`](../apis/weibo/posts/search.md) | $0.002 a call |
| Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs | [`wechat_mp.articles.get`](../apis/wechat_mp/articles/get.md) | $0.02 a call |
| Get a page of Bilibili videos for search terms, by relevance, newest or most played: title, uploader, views, likes, saves, comments, length | [`bilibili.videos.search`](../apis/bilibili/videos/search.md) | $0.002 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## How it was measured

One recorded real response an endpoint, the one its page shows. Three figures: the platform's raw JSON as it came; DataXAPI's JSON, the default answer of a direct API call, `meta` and billing included; and what an AI reads, the text the MCP server gives the model (the compact view, its first line included). All three are worked out by the code the service runs from the same recording, counted with GPT-4o's o200k tokenizer on 2026-11-06.

How many items an answer holds is the platform's, so what is compared is three forms of the same data, not counts. A few endpoints that answer with a handful of numbers (read counts, transcripts) come out tens to hundreds of tokens larger with the common envelope; the table shows them as they are.

## What a task really costs

A task costs the calls, the tokens the model reads, and the time. At $3 a million input tokens, an AI reading one raw page of Douyin video search spends $0.56, more than the call itself at $0.02; reading the same page through DataXAPI, $0.005.

## Every endpoint, measured

In tokens. Each endpoint's page has the recorded response measured.

| Endpoint | Platform's raw JSON | DataXAPI JSON | What an AI reads (MCP) | AI reads fewer |
| --- | --- | --- | --- | --- |
| `douyin.comments.replies.list` | 18k | 4,272 | 2,957 | 83% |
| `douyin.hashtags.videos.list` | 365k | 2,876 | 1,986 | 99% |
| `bilibili.comments.replies.list` | 26k | 3,150 | 2,418 | 91% |
| `bilibili.trends.list` | 2,783 | 1,186 | 1,165 | 58% |
| `bilibili.users.get` | 44k | 231 | 139 | 100% |
| `bilibili.users.videos.list` | 13k | 6,060 | 5,984 | 54% |
| `bilibili.videos.comments.list` | 92k | 3,004 | 2,176 | 98% |
| `bilibili.videos.get` | 73k | 398 | 279 | 100% |
| `bilibili.videos.search` | 10k | 4,576 | 3,325 | 67% |
| `bilibili.videos.trending` | 13k | 4,764 | 3,882 | 70% |
| `douyin.index.brands.history` | 7,479 | 1,138 | 1,086 | 85% |
| `douyin.index.brands.metrics` | 573 | 274 | 222 | 61% |
| `douyin.index.creators.videos.list` | 34k | 3,866 | 3,748 | 89% |
| `douyin.index.creators.audience.get` | 13k | 6,010 | 5,928 | 53% |
| `douyin.index.creators.metrics` | 544 | 294 | 242 | 56% |
| `douyin.index.keywords.audience.get` | 23k | 2,572 | 2,520 | 89% |
| `douyin.index.keywords.history` | 12k | 1,967 | 1,892 | 84% |
| `douyin.index.keywords.related` | 37k | 8,123 | 8,222 | 78% |
| `douyin.index.trends.list` | 3,077 | 833 | 792 | 74% |
| `douyin.index.videos.search` | 11k | 4,047 | 2,290 | 80% |
| `douyin.trends.list` | 29k | 1,613 | 1,592 | 95% |
| `douyin.users.get` | 3,534 | 357 | 236 | 93% |
| `douyin.users.history` | 684 | 329 | 193 | 72% |
| `douyin.users.search` | 7,272 | 5,417 | 3,620 | 50% |
| `douyin.users.videos.list` | 584k | 6,740 | 4,597 | 99% |
| `douyin.videos.comments.list` | 23k | 4,403 | 2,978 | 87% |
| `douyin.videos.get` | 31k | 417 | 269 | 99% |
| `douyin.videos.metrics` | 331 | 221 | 124 | 63% |
| `douyin.videos.related` | 384k | 3,350 | 2,405 | 99% |
| `douyin.videos.search` | 187k | 2,329 | 1,622 | 99% |
| `douyin.videos.trending` | 5,411 | 1,791 | 1,142 | 79% |
| `douyin.xingtu.creators.rates.get` | 1,085 | 258 | 206 | 81% |
| `kuaishou.comments.replies.list` | 4,969 | 1,754 | 934 | 81% |
| `kuaishou.trends.list` | 3,451 | 1,645 | 1,622 | 53% |
| `kuaishou.users.get` | 3,856 | 216 | 100 | 97% |
| `kuaishou.users.search` | 14k | 2,520 | 1,127 | 92% |
| `kuaishou.users.videos.list` | 125k | 4,462 | 3,136 | 97% |
| `kuaishou.videos.comments.list` | 15k | 6,097 | 3,658 | 76% |
| `kuaishou.videos.get` | 4,534 | 383 | 236 | 95% |
| `kuaishou.videos.search` | 100k | 2,248 | 1,521 | 98% |
| `telegram.channels.get` | 348 | 408 | 106 | 70% |
| `telegram.channels.messages.list` | 17k | 3,623 | 2,744 | 84% |
| `telegram.messages.get` | 683 | 345 | 246 | 64% |
| `x.communities.posts.list` | 15k | 4,325 | 3,274 | 78% |
| `x.lists.posts.list` | 44k | 17k | 13k | 71% |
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
| `linkedin.ads.search` | 13k | 9,534 | 3,348 | 74% |
| `linkedin.companies.get` | 3,521 | 436 | 213 | 94% |
| `linkedin.companies.posts.list` | 2,037 | 2,198 | 1,793 | 12% |
| `linkedin.posts.get` | 879 | 532 | 246 | 72% |
| `linkedin.posts.search` | 16k | 7,972 | 2,221 | 86% |
| `meta.ads.get` | 4,168 | 1,754 | 162 | 96% |
| `meta.ads.search` | 95k | 36k | 5,345 | 94% |
| `meta.ads.transcript.get` | 222 | 275 | 188 | 15% |
| `meta.advertisers.ads.list` | 132k | 52k | 3,736 | 97% |
| `meta.advertisers.search` | 4,631 | 3,825 | 276 | 94% |
| `threads.posts.get` | 84k | 561 | 205 | 100% |
| `threads.posts.search` | 55k | 10k | 2,621 | 95% |
| `threads.users.get` | 1,462 | 451 | 108 | 93% |
| `threads.users.posts.list` | 210k | 18k | 2,252 | 99% |
| `instagram.comments.replies.list` | 6,236 | 5,634 | 1,302 | 79% |
| `instagram.hashtags.posts.list` | 103k | 17k | 5,982 | 94% |
| `instagram.posts.comments.list` | 5,620 | 5,476 | 1,287 | 77% |
| `instagram.posts.get` | 14k | 941 | 236 | 98% |
| `instagram.posts.transcript.get` | 168 | 230 | 177 | — |
| `instagram.users.get` | 59k | 414 | 106 | 100% |
| `instagram.users.posts.list` | 336k | 12k | 2,359 | 99% |
| `instagram.users.search` | 20k | 17k | 2,023 | 90% |
| `tiktok.ads.search` | 1,955 | 1,689 | 1,615 | 17% |
| `tiktok.ads.get` | 956 | 406 | 166 | 83% |
| `tiktok.comments.replies.list` | 33k | 5,480 | 2,652 | 92% |
| `tiktok.creative_center.ads.get` | 1,884 | 287 | 163 | 91% |
| `tiktok.creative_center.ads.search` | 17k | 2,148 | 2,104 | 88% |
| `tiktok.hashtags.videos.list` | 621k | 6,419 | 2,937 | 100% |
| `tiktok.users.get` | 731 | 299 | 105 | 86% |
| `tiktok.users.search` | 93k | 6,289 | 1,816 | 98% |
| `tiktok.users.videos.list` | 270k | 3,293 | 1,595 | 99% |
| `tiktok.videos.comments.list` | 89k | 12k | 5,335 | 94% |
| `tiktok.videos.get` | 27k | 456 | 221 | 99% |
| `tiktok.videos.search` | 919k | 11k | 5,767 | 99% |
| `tiktok.videos.transcript.get` | 1,115 | 1,386 | 217 | 81% |
| `weibo.comments.replies.list` | 70k | 2,946 | 1,809 | 97% |
| `weibo.posts.comments.list` | 49k | 3,644 | 2,123 | 96% |
| `weibo.posts.get` | 7,330 | 529 | 327 | 96% |
| `weibo.posts.likers.list` | 46k | 7,657 | 2,784 | 94% |
| `weibo.posts.search` | 145k | 2,715 | 1,530 | 99% |
| `weibo.trends.list` | 5,707 | 1,258 | 1,237 | 78% |
| `weibo.users.followers.list` | 20k | 3,023 | 1,166 | 94% |
| `weibo.users.get` | 908 | 243 | 108 | 88% |
| `weibo.users.posts.list` | 197k | 7,516 | 3,677 | 98% |
| `weibo.users.search` | 2,419 | 2,206 | 691 | 71% |
| `x.posts.quotes.list` | 36k | 3,820 | 2,792 | 92% |
| `x.posts.replies.list` | 3,467 | 1,577 | 1,061 | 69% |
| `x.posts.retweeters.list` | 2,850 | 2,699 | 2,655 | 7% |
| `x.posts.search` | 36k | 11k | 4,385 | 88% |
| `x.threads.posts.list` | 5,395 | 1,950 | 1,315 | 76% |
| `x.trends.list` | 793 | 467 | 423 | 47% |
| `x.users.followers.list` | 3,112 | 2,203 | 1,316 | 58% |
| `x.users.following.list` | 40k | 25k | 16k | 61% |
| `x.users.get` | 258 | 193 | 92 | 64% |
| `x.users.mentions.list` | 26k | 7,724 | 3,780 | 86% |
| `x.users.posts.list` | 11k | 5,149 | 3,545 | 68% |
| `x.users.search` | 4,542 | 2,878 | 1,834 | 60% |
| `xiaohongshu.images.search` | 28k | 11k | 7,413 | 73% |
| `xiaohongshu.notes.get` | 9,619 | 1,442 | 417 | 96% |
| `xiaohongshu.comments.replies.list` | 2,211 | 1,156 | 850 | 62% |
| `xiaohongshu.notes.comments.list` | 4,683 | 2,042 | 1,461 | 69% |
| `xiaohongshu.notes.search` | 51k | 10k | 3,600 | 93% |
| `xiaohongshu.pgy.keywords.history` | 12k | 4,443 | 2,094 | 82% |
| `xiaohongshu.pgy.keywords.related` | 4,085 | 2,734 | 2,757 | 33% |
| `xiaohongshu.topics.notes.list` | 58k | 14k | 4,320 | 93% |
| `xiaohongshu.topics.get` | 1,038 | 174 | 125 | 88% |
| `xiaohongshu.trends.list` | 10k | 668 | 650 | 94% |
| `xiaohongshu.users.get` | 3,263 | 342 | 234 | 93% |
| `xiaohongshu.users.notes.list` | 49k | 7,269 | 4,132 | 92% |
| `xiaohongshu.users.search` | 3,827 | 2,369 | 1,224 | 68% |
| `youtube.channels.get` | 1,140 | 360 | 214 | 81% |
| `youtube.channels.search` | 3,758 | 3,693 | 2,128 | 43% |
| `youtube.channels.videos.list` | 16k | 13k | 6,784 | 58% |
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
| `wechat_channels.collections.videos.list` | 36k | 3,622 | 3,546 | 90% |
| `wechat_channels.users.videos.list` | 35k | 6,625 | 6,549 | 81% |
| `wechat_channels.videos.search` | 8,252 | 2,668 | 1,476 | 82% |
| `wechat.posts.search` | 14k | 5,573 | 4,344 | 69% |
| `wechat_mp.accounts.articles.list` | 7,634 | 2,184 | 2,122 | 72% |
| `wechat_mp.accounts.get` | 439 | 149 | 82 | 81% |
| `wechat_mp.articles.comments.list` | 2,930 | 1,317 | 650 | 78% |
| `wechat_mp.articles.get` | 7,198 | 949 | 686 | 90% |
| `wechat_mp.articles.metrics` | 55 | 239 | 150 | — |
| `wechat_mp.comments.replies.list` | 2,223 | 1,036 | 577 | 74% |
| `wechat_channels.backup.users.get` | 725 | 265 | 127 | 82% |
| `wechat_channels.backup.users.videos.list` | 25k | 6,539 | 6,465 | 74% |
| `wechat.backup.posts.search` | 25k | 5,477 | 4,290 | 83% |
| `wechat.accounts.search` | 12k | 1,687 | 684 | 94% |
| `wechat_channels.backup.videos.search` | 22k | 3,571 | 2,239 | 90% |
| `wechat_mp.accounts.search` | 509 | 390 | 142 | 72% |
| `wechat_mp.accounts.owner.get` | 262 | 186 | 85 | 68% |
| `wechat.index.keywords.history` | 1,121 | 942 | 864 | 23% |
| `wechat.keywords.related` | 84 | 349 | 281 | — |
| `wechat.miniprograms.search` | 15k | 5,100 | 2,427 | 84% |
| `wechat_channels.users.search` | 593 | 387 | 191 | 68% |
| `wechat_channels.videos.metrics` | 158 | 318 | 227 | — |
| `wechat_channels.comments.replies.list` | 7,111 | 3,118 | 2,157 | 70% |
| `wechat_channels.users.live_replays.list` | 85k | 6,255 | 6,146 | 93% |
| `reddit.posts.comments.list` | 10k | 2,510 | 1,738 | 83% |
| `reddit.posts.get` | 5,990 | 914 | 337 | 94% |
| `reddit.posts.search` | 38k | 4,717 | 1,479 | 96% |
| `reddit.posts.trending` | 32k | 3,019 | 1,393 | 96% |
| `reddit.subreddits.posts.list` | 7,134 | 3,365 | 3,194 | 55% |
| `reddit.trends.list` | 471 | 206 | 139 | 70% |
| `reddit.users.get` | 1,169 | 272 | 120 | 90% |
| `reddit.users.posts.list` | 61k | 8,362 | 3,953 | 94% |
| `zhihu.answers.comments.list` | 11k | 1,833 | 1,369 | 88% |
| `zhihu.answers.get` | 9,855 | 2,313 | 645 | 93% |
| `zhihu.articles.get` | 7,002 | 2,416 | 505 | 93% |
| `zhihu.columns.articles.list` | 115k | 48k | 8,340 | 93% |
| `zhihu.comments.replies.list` | 16k | 3,750 | 2,929 | 82% |
| `zhihu.pins.get` | 4,087 | 491 | 358 | 91% |
| `zhihu.posts.search` | 194k | 57k | 9,901 | 95% |
| `zhihu.questions.answers.list` | 128k | 26k | 11k | 92% |
| `zhihu.questions.get` | 419 | 249 | 172 | 59% |
| `zhihu.trends.list` | 16k | 1,992 | 1,919 | 88% |
| `zhihu.users.answers.list` | 61k | 19k | 9,077 | 85% |
| `zhihu.users.articles.list` | 34k | 14k | 9,794 | 71% |
| `zhihu.users.followers.list` | 7,982 | 2,528 | 1,649 | 79% |
| `zhihu.users.get` | 989 | 252 | 144 | 85% |
| `zhihu.users.pins.list` | 92k | 6,143 | 4,170 | 95% |
| `zhihu.users.search` | 14k | 2,470 | 1,543 | 89% |
| `reddit.subreddits.get` | 4,663 | 247 | 105 | 98% |
| `reddit.users.subreddits.list` | 6,775 | 3,971 | 1,374 | 80% |
| `x.communities.get` | 2,110 | 195 | 122 | 94% |
| `tiktok.shop.products.get` | 8,095 | 653 | 177 | 98% |
| `tiktok.shop.products.reviews.list` | 5,096 | 4,041 | 1,429 | 72% |
| `tiktok.shop.products.search` | 23k | 5,285 | 2,426 | 89% |
| `tiktok.shop.sellers.products.list` | 12k | 4,815 | 2,286 | 81% |
| `xiaohongshu.shop.products.get` | 22k | 626 | 168 | 99% |
| `xiaohongshu.shop.products.reviews.list` | 16k | 4,436 | 1,093 | 93% |
| `xiaohongshu.shop.products.search` | 170k | 3,378 | 1,940 | 99% |
| `x.communities.members.list` | 3,408 | 2,270 | 1,379 | 60% |
| `x.lists.followers.list` | 3,663 | 2,553 | 1,511 | 59% |
| `x.lists.members.list` | 3,801 | 2,721 | 1,684 | 56% |
| `linkedin.posts.transcript.get` | 515 | 573 | 214 | 58% |
| `reddit.posts.transcript.get` | 1,386 | 225 | 103 | 93% |
| `x.posts.transcript.get` | 86 | 170 | 117 | — |
| `tiktok.users.followers.list` | 162k | 12k | 3,595 | 98% |
| `youtube.channels.posts.list` | 4,221 | 2,227 | 2,033 | 52% |
| `youtube.posts.get` | 301 | 425 | 268 | 11% |
| `pinterest.pins.get` | 4,291 | 543 | 325 | 92% |
| `pinterest.pins.search` | 39k | 3,746 | 2,232 | 94% |
| `douyin.xingtu.creators.search` | 29k | 2,302 | 771 | 97% |
| `douyin.xingtu.creators.get` | 1,376 | 289 | 151 | 89% |
| `douyin.xingtu.creators.audience.get` | 1,897 | 2,112 | 2,061 | — |
| `douyin.xingtu.creators.metrics` | 524 | 231 | 159 | 70% |
| `douyin.xingtu.creators.videos.list` | 7,895 | 2,685 | 2,531 | 68% |
| `douyin.xingtu.creators.keywords.get` | 467 | 315 | 263 | 44% |
| `douyin.xingtu.creators.scores.get` | 550 | 274 | 222 | 60% |
| `douyin.xingtu.creators.content_mix.get` | 556 | 292 | 240 | 57% |
| `douyin.xingtu.creators.conversion.get` | 442 | 208 | 155 | 65% |
| `douyin.xingtu.campaigns.list` | 12k | 13k | 9,150 | 25% |
| `xiaohongshu.pgy.creators.search` | 27k | 2,830 | 1,416 | 95% |
| `xiaohongshu.pgy.creators.get` | 1,114 | 224 | 115 | 90% |
| `xiaohongshu.pgy.creators.audience.get` | 1,414 | 1,528 | 1,454 | — |
| `xiaohongshu.pgy.creators.metrics` | 3,378 | 238 | 101 | 97% |
| `xiaohongshu.pgy.creators.notes.list` | 1,458 | 1,235 | 766 | 47% |
| `bilibili.backup.users.videos.list` | 202k | 2,083 | 2,003 | 99% |
| `douyin.backup.users.videos.list` | 284k | 4,337 | 2,900 | 99% |
| `douyin.backup.videos.search` | 256k | 3,457 | 2,377 | 99% |
| `weibo.backup.trends.list` | 7,162 | 1,259 | 1,238 | 83% |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Douyin video search, $0.02 a call
npx dataxapi call douyin.videos.search 'query=露营'

# TikTok video search, $0.002 a call
npx dataxapi call tiktok.videos.search 'query=space station'

# Xiaohongshu note search, $0.02 a call
npx dataxapi call xiaohongshu.notes.search 'query=咖啡'

# Douyin video search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call douyin.videos.search 'query=露营' --pages 5 --max-spend 0.1 --out result.json
```

## What comes back

What `douyin.videos.search` returned, recorded on 2026-10-12. The figures and dates are real; names and text are masked:

| Title or text | Author | Likes | Comments | Shares | Posted (UTC) |
| --- | --- | --- | --- | --- | --- |
| 露营猝不及防遇上大暴雨，全员挤在一顶帐篷里避雨。外面狂风大雨，帐… | 大… | 96,505 | 2,219 | 60,467 | 2026-09-11 01:32 |
| 沉浸式床车电车雪地露营⛺️零下60度精致女生户外蒸… | 玛… | 148,755 | 6,201 | 51,879 | 2026-01-17 12:01 |
| 沉浸式露营车解压生活，改装车雨中露营，户外暴雨宿营… | 林… | 435 | 15 | 49 | 2026-09-12 12:55 |

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

## Read next

- [Social media API responses fill the AI's context and burn tokens: what to do](api-response-too-many-tokens.md)
- [Social listening API for China: one keyword across Weibo, Douyin, Xiaohongshu and more](social-listening-api-china.md)
- [China social media data API: one key for Xiaohongshu, Douyin, WeChat](one-key-china-social-data-api.md)
- [How does WorkBuddy get WeChat, Douyin and Xiaohongshu data? Connect one MCP server](workbuddy-social-media-data.md)
- [Is DataXAPI the same as Alibaba's DataX?](dataxapi-is-not-datax.md)
- Guide: [How to monitor competitors on TikTok, Instagram, YouTube and X every day](../guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- Every platform in one table: [Social media search APIs: find posts by keyword on X, TikTok, YouTube, Reddit, Xiaohongshu, Douyin, WeChat and more](../data-types/search.md)

---

Prices as of 2026-12-28. The same page on the site: https://dataxapi.com/answers/social-media-api-token-benchmark/
