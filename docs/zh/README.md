# DataXAPI 中文接口文档目录

每个接口一页：参数、返回字段、价格和一段录下来的真实返回。点下面的接口名打开这个仓库里的那一页；同样的内容也在 [dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-dataxapi)。

这里还有：[`apis.md`](apis.md)（全部接口一页看完）、[`llms.txt`](llms.txt)（给模型读的索引）、[`agents.md`](agents.md)（AI 怎么自己接上）、[`mcp.md`](mcp.md)（MCP 服务器）、[`docs/objects/`](docs/objects/)（各平台相同的返回结构）。English: [`../`](../README.md).

## 平台

| 平台 | 接口数 | 平台页 |
|---|---:|---|
| [微信公众号 API](#微信公众号-api) | 10 | [`apis/wechat_mp.md`](apis/wechat_mp.md) |
| [微信视频号 API](#微信视频号-api) | 17 | [`apis/wechat_channels.md`](apis/wechat_channels.md) |
| [微信搜一搜 API](#微信搜一搜-api) | 6 | [`apis/wechat.md`](apis/wechat.md) |
| [小红书 API](#小红书-api) | 33 | [`apis/xiaohongshu.md`](apis/xiaohongshu.md) |
| [抖音 API](#抖音-api) | 59 | [`apis/douyin.md`](apis/douyin.md) |
| [TikTok API](#tiktok-api) | 29 | [`apis/tiktok.md`](apis/tiktok.md) |
| [X（推特）API](#x推特api) | 23 | [`apis/x.md`](apis/x.md) |
| [Instagram API](#instagram-api) | 19 | [`apis/instagram.md`](apis/instagram.md) |
| [知乎 API](#知乎-api) | 18 | [`apis/zhihu.md`](apis/zhihu.md) |
| [微博 API](#微博-api) | 16 | [`apis/weibo.md`](apis/weibo.md) |
| [B站 API](#b站-api) | 13 | [`apis/bilibili.md`](apis/bilibili.md) |
| [Reddit API](#reddit-api) | 13 | [`apis/reddit.md`](apis/reddit.md) |
| [LinkedIn API](#linkedin-api) | 12 | [`apis/linkedin.md`](apis/linkedin.md) |
| [YouTube API](#youtube-api) | 11 | [`apis/youtube.md`](apis/youtube.md) |
| [Facebook API](#facebook-api) | 10 | [`apis/facebook.md`](apis/facebook.md) |
| [快手 API](#快手-api) | 10 | [`apis/kuaishou.md`](apis/kuaishou.md) |
| [Meta 广告库 API](#meta-广告库-api) | 7 | [`apis/meta.md`](apis/meta.md) |
| [Google 广告 API](#google-广告-api) | 5 | [`apis/google.md`](apis/google.md) |
| [Threads API](#threads-api) | 5 | [`apis/threads.md`](apis/threads.md) |
| [Telegram API](#telegram-api) | 3 | [`apis/telegram.md`](apis/telegram.md) |
| [Pinterest API](#pinterest-api) | 2 | [`apis/pinterest.md`](apis/pinterest.md) |

## 微信公众号 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [微信公众号文章列表 API](apis/wechat_mp/accounts/articles/list.md) | `wechat_mp.accounts.articles.list` | $0.0200 / 次 |
| [微信公众号资料 API](apis/wechat_mp/accounts/get.md) | `wechat_mp.accounts.get` | $0.0200 / 次 |
| [微信公众号主体信息 API](apis/wechat_mp/accounts/owner/get.md) | `wechat_mp.accounts.owner.get` | $0.1 / 次 |
| [微信公众号账号搜索 API](apis/wechat_mp/accounts/search.md) | `wechat_mp.accounts.search` | $0.05635 / 条 |
| [微信公众号文章评论 API](apis/wechat_mp/articles/comments/list.md) | `wechat_mp.articles.comments.list` | $0.0200 / 次 |
| [微信公众号文章详情和互动数据 API](apis/wechat_mp/articles/full/get.md) | `wechat_mp.articles.full.get` | $0.0400 / 次 |
| [微信公众号文章详情 API](apis/wechat_mp/articles/get.md) | `wechat_mp.articles.get` | $0.0200 / 次 |
| [微信公众号文章互动数据 API](apis/wechat_mp/articles/metrics.md) | `wechat_mp.articles.metrics` | $0.0200 / 次 |
| [微信公众号低粉爆文榜 API](apis/wechat_mp/articles/trending.md) | `wechat_mp.articles.trending` | $0.0600 / 次 |
| [微信公众号评论回复 API](apis/wechat_mp/comments/replies/list.md) | `wechat_mp.comments.replies.list` | $0.0200 / 次 |

## 微信视频号 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [微信视频号账号资料（备用版）API](apis/wechat_channels/backup/users/get.md) | `wechat_channels.backup.users.get` | $0.0300 / 次 |
| [微信视频号用户作品（备用版）API](apis/wechat_channels/backup/users/videos/list.md) | `wechat_channels.backup.users.videos.list` | $0.0600 / 次 |
| [微信搜一搜视频号视频搜索（备用版）API](apis/wechat_channels/backup/videos/search.md) | `wechat_channels.backup.videos.search` | $0.1 / 次 |
| [微信视频号合集里的视频 API](apis/wechat_channels/collections/videos/list.md) | `wechat_channels.collections.videos.list` | $0.0200 / 次 |
| [微信视频号评论回复 API](apis/wechat_channels/comments/replies/list.md) | `wechat_channels.comments.replies.list` | $0.0150 / 次 |
| [微信视频号账号的合集 API](apis/wechat_channels/users/collections/list.md) | `wechat_channels.users.collections.list` | $0.0200 / 次 |
| [微信视频号账号资料 API](apis/wechat_channels/users/get.md) | `wechat_channels.users.get` | $0.0200 / 次 |
| [微信视频号直播回放 API](apis/wechat_channels/users/live_replays/list.md) | `wechat_channels.users.live_replays.list` | $0.0200 / 次 |
| [微信视频号账号搜索 API](apis/wechat_channels/users/search.md) | `wechat_channels.users.search` | $0.0600 / 次 |
| [微信视频号用户作品 API](apis/wechat_channels/users/videos/list.md) | `wechat_channels.users.videos.list` | $0.0200 / 次 |
| [微信视频号作品评论 API](apis/wechat_channels/videos/comments/list.md) | `wechat_channels.videos.comments.list` | $0.0200 / 次 |
| [微信视频号作品详情 API](apis/wechat_channels/videos/get.md) | `wechat_channels.videos.get` | $0.0200 / 次 |
| [视频号视频下载（文件地址和解密）API](apis/wechat_channels/videos/media/get.md) | `wechat_channels.videos.media.get` | $0.0200 / 次 |
| [微信视频号作品互动数据 API](apis/wechat_channels/videos/metrics.md) | `wechat_channels.videos.metrics` | $0.0150 / 次 |
| [微信搜一搜视频号视频搜索 API](apis/wechat_channels/videos/search.md) | `wechat_channels.videos.search` | $0.0200 / 次 |
| [微信视频号作品分享链接 API](apis/wechat_channels/videos/share_link/get.md) | `wechat_channels.videos.share_link.get` | $0.0200 / 次 |
| [视频号视频转文字（逐字稿）API](apis/wechat_channels/videos/transcript/get.md) | `wechat_channels.videos.transcript.get` | $0.0200 / 次，识别另按分钟 |

## 微信搜一搜 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [微信公众号实时查找 API](apis/wechat/accounts/search.md) | `wechat.accounts.search` | $0.0200 / 次 |
| [微信搜一搜综合搜索（备用版）API](apis/wechat/backup/posts/search.md) | `wechat.backup.posts.search` | $0.1 / 次 |
| [微信指数 API](apis/wechat/index/keywords/history.md) | `wechat.index.keywords.history` | $0.1 / 次 |
| [微信搜一搜推荐词 API](apis/wechat/keywords/related.md) | `wechat.keywords.related` | $0.1 / 次 |
| [微信小程序搜索 API](apis/wechat/miniprograms/search.md) | `wechat.miniprograms.search` | $0.1 / 次 |
| [微信搜一搜综合搜索 API](apis/wechat/posts/search.md) | `wechat.posts.search` | $0.0200 / 次 |

## 小红书 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [小红书评论回复 API](apis/xiaohongshu/comments/replies/list.md) | `xiaohongshu.comments.replies.list` | $0.0200 / 次 |
| [小红书图片搜索 API](apis/xiaohongshu/images/search.md) | `xiaohongshu.images.search` | $0.0200 / 次 |
| [小红书搜索框联想词 API](apis/xiaohongshu/keywords/related.md) | `xiaohongshu.keywords.related` | $0.0200 / 次 |
| [小红书笔记评论 API](apis/xiaohongshu/notes/comments/list.md) | `xiaohongshu.notes.comments.list` | $0.0200 / 次 |
| [小红书笔记详情 API](apis/xiaohongshu/notes/get.md) | `xiaohongshu.notes.get` | $0.0200 / 次 |
| [小红书无水印原图和实况图下载地址 API](apis/xiaohongshu/notes/media/get.md) | `xiaohongshu.notes.media.get` | $0.0200 / 次 |
| [小红书笔记搜索 API](apis/xiaohongshu/notes/search.md) | `xiaohongshu.notes.search` | $0.0200 / 次 |
| [小红书蒲公英博主粉丝画像 API](apis/xiaohongshu/pgy/creators/audience/get.md) | `xiaohongshu.pgy.creators.audience.get` | $0.0400 / 次 |
| [小红书蒲公英博主核心数据趋势 API](apis/xiaohongshu/pgy/creators/costs/history.md) | `xiaohongshu.pgy.creators.costs.history` | $0.0400 / 次 |
| [小红书蒲公英博主合作成本和数据概览 API](apis/xiaohongshu/pgy/creators/costs/metrics.md) | `xiaohongshu.pgy.creators.costs.metrics` | $0.0400 / 次 |
| [小红书蒲公英博主粉丝趋势 API](apis/xiaohongshu/pgy/creators/followers/history.md) | `xiaohongshu.pgy.creators.followers.history` | $0.0400 / 次 |
| [小红书蒲公英博主粉丝概览 API](apis/xiaohongshu/pgy/creators/followers/metrics.md) | `xiaohongshu.pgy.creators.followers.metrics` | $0.0400 / 次 |
| [小红书蒲公英博主详情 API](apis/xiaohongshu/pgy/creators/get.md) | `xiaohongshu.pgy.creators.get` | $0.0400 / 次 |
| [小红书蒲公英博主数据表现 API](apis/xiaohongshu/pgy/creators/metrics.md) | `xiaohongshu.pgy.creators.metrics` | $0.0400 / 次 |
| [小红书蒲公英博主笔记 API](apis/xiaohongshu/pgy/creators/notes/list.md) | `xiaohongshu.pgy.creators.notes.list` | $0.0400 / 次 |
| [小红书蒲公英相似博主 API](apis/xiaohongshu/pgy/creators/related.md) | `xiaohongshu.pgy.creators.related` | $0.0400 / 次 |
| [小红书蒲公英博主搜索 API](apis/xiaohongshu/pgy/creators/search.md) | `xiaohongshu.pgy.creators.search` | $0.0400 / 次 |
| [小红书蒲公英关键词逐日搜索指数 API](apis/xiaohongshu/pgy/keywords/history.md) | `xiaohongshu.pgy.keywords.history` | $0.0400 / 次 |
| [小红书蒲公英关联词 API](apis/xiaohongshu/pgy/keywords/related.md) | `xiaohongshu.pgy.keywords.related` | $0.0400 / 次 |
| [小红书蒲公英笔记数据 API](apis/xiaohongshu/pgy/notes/get.md) | `xiaohongshu.pgy.notes.get` | $0.0400 / 次 |
| [小红书蒲公英内容广场热门笔记 API](apis/xiaohongshu/pgy/notes/trending.md) | `xiaohongshu.pgy.notes.trending` | $0.0400 / 次 |
| [小红书商品详情 API](apis/xiaohongshu/shop/products/get.md) | `xiaohongshu.shop.products.get` | $0.0200 / 次 |
| [小红书商品评价 API](apis/xiaohongshu/shop/products/reviews/list.md) | `xiaohongshu.shop.products.reviews.list` | $0.0200 / 次 |
| [小红书商品搜索 API](apis/xiaohongshu/shop/products/search.md) | `xiaohongshu.shop.products.search` | $0.0200 / 次 |
| [小红书话题详情 API](apis/xiaohongshu/topics/get.md) | `xiaohongshu.topics.get` | $0.0200 / 次 |
| [小红书话题笔记 API](apis/xiaohongshu/topics/notes/list.md) | `xiaohongshu.topics.notes.list` | $0.0200 / 次 |
| [小红书热点 API](apis/xiaohongshu/trends/list.md) | `xiaohongshu.trends.list` | $0.0200 / 次 |
| [小红书用户资料 API](apis/xiaohongshu/users/get.md) | `xiaohongshu.users.get` | $0.0200 / 次 |
| [小红书用户笔记 API](apis/xiaohongshu/users/notes/list.md) | `xiaohongshu.users.notes.list` | $0.0200 / 次 |
| [小红书用户搜索 API](apis/xiaohongshu/users/search.md) | `xiaohongshu.users.search` | $0.0200 / 次 |
| [小红书视频笔记详情（视频地址和字幕）API](apis/xiaohongshu/videos/get.md) | `xiaohongshu.videos.get` | $0.0200 / 次 |
| [小红书无水印视频下载地址（各档清晰度和字幕）API](apis/xiaohongshu/videos/media/get.md) | `xiaohongshu.videos.media.get` | $0.0200 / 次 |
| [小红书视频转文字（文案提取、逐字稿）API](apis/xiaohongshu/videos/transcript/get.md) | `xiaohongshu.videos.transcript.get` | $0.0200 / 次，识别另按分钟 |

## 抖音 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [抖音用户视频（备用版）API](apis/douyin/backup/users/videos/list.md) | `douyin.backup.users.videos.list` | $0.0300 / 次 |
| [抖音视频搜索（备用版）API](apis/douyin/backup/videos/search.md) | `douyin.backup.videos.search` | $0.0300 / 次 |
| [抖音评论回复 API](apis/douyin/comments/replies/list.md) | `douyin.comments.replies.list` | $0.0020 / 次 |
| [抖音话题搜索 API](apis/douyin/hashtags/search.md) | `douyin.hashtags.search` | $0.0200 / 次 |
| [抖音话题视频 API](apis/douyin/hashtags/videos/list.md) | `douyin.hashtags.videos.list` | $0.0020 / 次 |
| [抖音巨量算数品牌指数趋势 API](apis/douyin/index/brands/history.md) | `douyin.index.brands.history` | $0.0020 / 次 |
| [抖音巨量算数品牌指数对比 API](apis/douyin/index/brands/metrics.md) | `douyin.index.brands.metrics` | $0.0020 / 次 |
| [抖音巨量算数达人粉丝画像 API](apis/douyin/index/creators/audience/get.md) | `douyin.index.creators.audience.get` | $0.0020 / 次 |
| [抖音巨量算数达人核心指标 API](apis/douyin/index/creators/metrics.md) | `douyin.index.creators.metrics` | $0.0020 / 次 |
| [抖音巨量算数达人热门视频 API](apis/douyin/index/creators/videos/list.md) | `douyin.index.creators.videos.list` | $0.0020 / 次 |
| [抖音巨量算数关键词人群画像 API](apis/douyin/index/keywords/audience/get.md) | `douyin.index.keywords.audience.get` | $0.0020 / 次 |
| [抖音巨量算数关键词热度趋势 API](apis/douyin/index/keywords/history.md) | `douyin.index.keywords.history` | $0.0060 / 次 |
| [抖音巨量算数关联词 API](apis/douyin/index/keywords/related.md) | `douyin.index.keywords.related` | $0.0020 / 次 |
| [抖音巨量算数飙升热点榜 API](apis/douyin/index/trends/list/rising.md) | `douyin.index.trends.list` | $0.0020 / 次 |
| [抖音巨量算数实时热点榜 API](apis/douyin/index/trends/list/topics.md) | `douyin.index.trends.list` | $0.0020 / 次 |
| [抖音巨量算数实时热点 API](apis/douyin/index/trends/list.md) | `douyin.index.trends.list` | $0.0020 / 次 |
| [抖音巨量算数关键词热门视频 API](apis/douyin/index/videos/search.md) | `douyin.index.videos.search` | $0.0020 / 次 |
| [抖音搜索框联想词 API](apis/douyin/keywords/related.md) | `douyin.keywords.related` | $0.0200 / 次 |
| [抖音直播搜索 API](apis/douyin/lives/search.md) | `douyin.lives.search` | $0.0200 / 次 |
| [抖音音乐详情（背景音乐 MP3 和使用人数）API](apis/douyin/music/get.md) | `douyin.music.get` | $0.0020 / 次 |
| [抖音音乐搜索 API](apis/douyin/music/search.md) | `douyin.music.search` | $0.0200 / 次 |
| [抖音商品详情 API](apis/douyin/shop/products/get.md) | `douyin.shop.products.get` | $0.0250 / 次 |
| [抖音商品评价 API](apis/douyin/shop/products/reviews/list.md) | `douyin.shop.products.reviews.list` | $0.0250 / 次 |
| [抖音商品搜索 API](apis/douyin/shop/products/search.md) | `douyin.shop.products.search` | $0.0250 / 次 |
| [抖音热搜榜 API](apis/douyin/trends/list/hot_search.md) | `douyin.trends.list` | $0.0020 / 次 |
| [抖音音乐榜 API](apis/douyin/trends/list/music.md) | `douyin.trends.list` | $0.0020 / 次 |
| [抖音实时上升热点 API](apis/douyin/trends/list/rising.md) | `douyin.trends.list` | $0.0020 / 次 |
| [抖音热门搜索词 API](apis/douyin/trends/list/searches.md) | `douyin.trends.list` | $0.0020 / 次 |
| [抖音话题热榜 API](apis/douyin/trends/list/topics.md) | `douyin.trends.list` | $0.0020 / 次 |
| [抖音热榜 API](apis/douyin/trends/list.md) | `douyin.trends.list` | $0.0020 / 次 |
| [抖音用户资料 API](apis/douyin/users/get.md) | `douyin.users.get` | $0.0020 / 次 |
| [抖音达人互动与粉丝趋势 API](apis/douyin/users/history.md) | `douyin.users.history` | $0.0020 / 次 |
| [抖音用户搜索 API](apis/douyin/users/search.md) | `douyin.users.search` | $0.0020 / 次 |
| [抖音用户视频 API](apis/douyin/users/videos/list.md) | `douyin.users.videos.list` | $0.0020 / 次 |
| [抖音视频评论 API](apis/douyin/videos/comments/list.md) | `douyin.videos.comments.list` | $0.0020 / 次 |
| [抖音视频详情 API](apis/douyin/videos/get.md) | `douyin.videos.get` | $0.0020 / 次 |
| [抖音无水印视频和图片下载地址 API](apis/douyin/videos/media/get.md) | `douyin.videos.media.get` | $0.0020 / 次 |
| [抖音视频播放量 API](apis/douyin/videos/metrics.md) | `douyin.videos.metrics` | $0.0020 / 次 |
| [抖音相关视频 API](apis/douyin/videos/related.md) | `douyin.videos.related` | $0.0020 / 次 |
| [抖音视频搜索 API](apis/douyin/videos/search.md) | `douyin.videos.search` | $0.0200 / 次 |
| [抖音视频转文字（文案提取、逐字稿）API](apis/douyin/videos/transcript/get.md) | `douyin.videos.transcript.get` | $0.0020 / 次，识别另按分钟 |
| [抖音高完播率榜 API](apis/douyin/videos/trending/high_completion.md) | `douyin.videos.trending` | $0.0020 / 次 |
| [抖音高涨粉率榜 API](apis/douyin/videos/trending/high_follow.md) | `douyin.videos.trending` | $0.0020 / 次 |
| [抖音高点赞率榜 API](apis/douyin/videos/trending/high_like.md) | `douyin.videos.trending` | $0.0020 / 次 |
| [抖音低粉爆款榜 API](apis/douyin/videos/trending/low_fan.md) | `douyin.videos.trending` | $0.0020 / 次 |
| [抖音视频榜 API](apis/douyin/videos/trending.md) | `douyin.videos.trending` | $0.0020 / 次 |
| [抖音星图达人粉丝画像（备用版）API](apis/douyin/xingtu/backup/creators/audience/get.md) | `douyin.xingtu.backup.creators.audience.get` | $0.0400 / 次 |
| [抖音星图营销活动日历 API](apis/douyin/xingtu/campaigns/list.md) | `douyin.xingtu.campaigns.list` | $0.0040 / 次 |
| [抖音星图达人粉丝画像 API](apis/douyin/xingtu/creators/audience/get.md) | `douyin.xingtu.creators.audience.get` | $0.0040 / 次 |
| [抖音星图达人内容分布 API](apis/douyin/xingtu/creators/content_mix/get.md) | `douyin.xingtu.creators.content_mix.get` | $0.0040 / 次 |
| [抖音星图达人转化能力 API](apis/douyin/xingtu/creators/conversion/get.md) | `douyin.xingtu.creators.conversion.get` | $0.0040 / 次 |
| [抖音星图达人资料 API](apis/douyin/xingtu/creators/get.md) | `douyin.xingtu.creators.get` | $0.0040 / 次 |
| [抖音星图达人内容热词 API](apis/douyin/xingtu/creators/keywords/get.md) | `douyin.xingtu.creators.keywords.get` | $0.0020 / 次 |
| [抖音星图达人传播数据 API](apis/douyin/xingtu/creators/metrics.md) | `douyin.xingtu.creators.metrics` | $0.0040 / 次 |
| [抖音星图达人商业报价 API](apis/douyin/xingtu/creators/rates/get.md) | `douyin.xingtu.creators.rates.get` | $0.0400 / 次 |
| [抖音星图达人星图指数 API](apis/douyin/xingtu/creators/scores/get.md) | `douyin.xingtu.creators.scores.get` | $0.0080 / 次 |
| [抖音星图达人搜索 API](apis/douyin/xingtu/creators/search.md) | `douyin.xingtu.creators.search` | $0.0040 / 次 |
| [抖音星图达人作品表现 API](apis/douyin/xingtu/creators/videos/list.md) | `douyin.xingtu.creators.videos.list` | $0.0040 / 次 |
| [抖音星图视频数据报告（播放量、完播率）API](apis/douyin/xingtu/videos/get.md) | `douyin.xingtu.videos.get` | $0.0040 / 次 |

## TikTok API

| 接口 | 编号 | 价格 |
|---|---|---|
| [TikTok 广告库广告详情 API](apis/tiktok/ads/get.md) | `tiktok.ads.get` | $0.0020 / 次 |
| [TikTok 广告库按国家搜索 API](apis/tiktok/ads/region/search.md) | `tiktok.ads.region.search` | $0.0020 / 次 |
| [TikTok 广告库搜索 API](apis/tiktok/ads/search.md) | `tiktok.ads.search` | $0.0020 / 次 |
| [TikTok 评论回复 API](apis/tiktok/comments/replies/list.md) | `tiktok.comments.replies.list` | $0.0020 / 次 |
| [TikTok 创意中心热门广告详情 API](apis/tiktok/creative_center/ads/get.md) | `tiktok.creative_center.ads.get` | $0.0020 / 次 |
| [TikTok 创意中心热门广告逐秒表现 API](apis/tiktok/creative_center/ads/metrics.md) | `tiktok.creative_center.ads.metrics` | $0.0020 / 次 |
| [TikTok 创意中心热门广告搜索 API](apis/tiktok/creative_center/ads/search.md) | `tiktok.creative_center.ads.search` | $0.0020 / 次 |
| [TikTok 创意中心热门广告素材详情 API](apis/tiktok/creative_center/ads/top/get.md) | `tiktok.creative_center.ads.top.get` | $0.0020 / 次 |
| [TikTok 创意中心按国家查热门广告 API](apis/tiktok/creative_center/ads/top/list.md) | `tiktok.creative_center.ads.top.list` | $0.0700 / 次 |
| [TikTok 热门广告搜索（关键词与投放国家）API](apis/tiktok/creative_center/ads/top/search.md) | `tiktok.creative_center.ads.top.search` | $0.12 / 次 |
| [TikTok 话题作品 API](apis/tiktok/hashtags/videos/list.md) | `tiktok.hashtags.videos.list` | $0.0020 / 次 |
| [TikTok 音乐详情 API](apis/tiktok/music/get.md) | `tiktok.music.get` | $0.0010 / 次 |
| [TikTok 音乐下的视频 API](apis/tiktok/music/videos/list.md) | `tiktok.music.videos.list` | $0.0010 / 次 |
| [TikTok Shop 商品详情 API](apis/tiktok/shop/products/get.md) | `tiktok.shop.products.get` | $0.0020 / 次 |
| [TikTok Shop 商品评价 API](apis/tiktok/shop/products/reviews/list.md) | `tiktok.shop.products.reviews.list` | $0.0020 / 次 |
| [TikTok Shop 商品搜索 API](apis/tiktok/shop/products/search.md) | `tiktok.shop.products.search` | $0.0020 / 次 |
| [TikTok Shop 店铺商品 API](apis/tiktok/shop/sellers/products/list.md) | `tiktok.shop.sellers.products.list` | $0.0020 / 次 |
| [TikTok 热门话题标签 API](apis/tiktok/trends/list.md) | `tiktok.trends.list` | $0.0020 / 次 |
| [TikTok 用户粉丝列表 API](apis/tiktok/users/followers/list.md) | `tiktok.users.followers.list` | $0.0020 / 次 |
| [TikTok 用户关注列表 API](apis/tiktok/users/following/list.md) | `tiktok.users.following.list` | $0.0020 / 次 |
| [TikTok 用户资料 API](apis/tiktok/users/get.md) | `tiktok.users.get` | $0.0020 / 次 |
| [TikTok 用户搜索 API](apis/tiktok/users/search.md) | `tiktok.users.search` | $0.0020 / 次 |
| [TikTok 用户作品 API](apis/tiktok/users/videos/list.md) | `tiktok.users.videos.list` | $0.0020 / 次 |
| [TikTok 视频评论 API](apis/tiktok/videos/comments/list.md) | `tiktok.videos.comments.list` | $0.0020 / 次 |
| [TikTok 视频详情 API](apis/tiktok/videos/get.md) | `tiktok.videos.get` | $0.0020 / 次 |
| [TikTok 无水印视频下载地址 API](apis/tiktok/videos/media/get.md) | `tiktok.videos.media.get` | $0.0020 / 次 |
| [TikTok 视频搜索 API](apis/tiktok/videos/search.md) | `tiktok.videos.search` | $0.0020 / 次 |
| [TikTok 视频字幕 API](apis/tiktok/videos/transcript/get.md) | `tiktok.videos.transcript.get` | $0.0020 / 次 |
| [TikTok 推荐流视频 API](apis/tiktok/videos/trending.md) | `tiktok.videos.trending` | $0.0015 / 次 |

## X（推特）API

| 接口 | 编号 | 价格 |
|---|---|---|
| [X（推特）社群资料 API](apis/x/communities/get.md) | `x.communities.get` | $0.0004 / 次 |
| [X（推特）社群成员 API](apis/x/communities/members/list.md) | `x.communities.members.list` | $0.0004 / 条 |
| [X（推特）社群帖子 API](apis/x/communities/posts/list.md) | `x.communities.posts.list` | $0.0003 / 条 |
| [X（推特）列表关注者 API](apis/x/lists/followers/list.md) | `x.lists.followers.list` | $0.0004 / 条 |
| [X（推特）列表成员 API](apis/x/lists/members/list.md) | `x.lists.members.list` | $0.0004 / 条 |
| [X（推特）列表帖子 API](apis/x/lists/posts/list.md) | `x.lists.posts.list` | $0.0020 / 次 |
| [X（推特）长文详情 API](apis/x/posts/article/get.md) | `x.posts.article.get` | $0.0020 / 次 |
| [X（推特）帖子详情 API](apis/x/posts/get.md) | `x.posts.get` | $0.0003 / 次 |
| [X（推特）帖子引用列表 API](apis/x/posts/quotes/list.md) | `x.posts.quotes.list` | $0.0003 / 条 |
| [X（推特）帖子回复列表 API](apis/x/posts/replies/list.md) | `x.posts.replies.list` | $0.0020 / 次 |
| [X（推特）帖子转推用户 API](apis/x/posts/retweeters/list.md) | `x.posts.retweeters.list` | $0.0020 / 次 |
| [X（推特）帖子搜索 API](apis/x/posts/search.md) | `x.posts.search` | $0.0020 / 次 |
| [X（推特）视频字幕 API](apis/x/posts/transcript/get.md) | `x.posts.transcript.get` | $0.0020 / 次 |
| [X（推特）帖子对话串 API](apis/x/threads/posts/list.md) | `x.threads.posts.list` | $0.0003 / 条 |
| [X（推特）趋势榜 API](apis/x/trends/list.md) | `x.trends.list` | $0.0090 / 次 |
| [X（推特）用户粉丝列表 API](apis/x/users/followers/list.md) | `x.users.followers.list` | $0.0001 / 条 |
| [X（推特）用户关注列表 API](apis/x/users/following/list.md) | `x.users.following.list` | $0.0001 / 条 |
| [X（推特）用户资料 API](apis/x/users/get.md) | `x.users.get` | $0.0004 / 条 |
| [X（推特）用户提及 API](apis/x/users/mentions/list.md) | `x.users.mentions.list` | $0.0003 / 条 |
| [X（推特）用户媒体帖子 API](apis/x/users/posts/list/media.md) | `x.users.posts.list` | $0.0020 / 次 |
| [X（推特）用户回复 API](apis/x/users/posts/list/replies.md) | `x.users.posts.list` | $0.0020 / 次 |
| [X（推特）用户帖子列表 API](apis/x/users/posts/list.md) | `x.users.posts.list` | $0.0020 / 次 |
| [X（推特）用户搜索 API](apis/x/users/search.md) | `x.users.search` | $0.0004 / 条 |

## Instagram API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Instagram 评论回复 API](apis/instagram/comments/replies/list.md) | `instagram.comments.replies.list` | $0.0020 / 次 |
| [Instagram 话题帖子 API](apis/instagram/hashtags/posts/list.md) | `instagram.hashtags.posts.list` | $0.0020 / 次 |
| [Instagram 地点详情 API](apis/instagram/locations/get.md) | `instagram.locations.get` | $0.0020 / 次 |
| [Instagram 地点下的帖子 API](apis/instagram/locations/posts/list.md) | `instagram.locations.posts.list` | $0.0020 / 次 |
| [Instagram 帖子评论 API](apis/instagram/posts/comments/list.md) | `instagram.posts.comments.list` | $0.0020 / 次 |
| [Instagram 帖子详情 API](apis/instagram/posts/get.md) | `instagram.posts.get` | $0.0020 / 次 |
| [Instagram 帖子点赞用户 API](apis/instagram/posts/likers/list.md) | `instagram.posts.likers.list` | $0.0020 / 次 |
| [Instagram 视频和图片下载地址 API](apis/instagram/posts/media/get.md) | `instagram.posts.media.get` | $0.0020 / 次 |
| [Instagram 视频字幕 API](apis/instagram/posts/transcript/get.md) | `instagram.posts.transcript.get` | $0.0020 / 次 |
| [Instagram Reels 搜索 API](apis/instagram/reels/search.md) | `instagram.reels.search` | $0.0020 / 次 |
| [Instagram 粉丝列表 API](apis/instagram/users/followers/list.md) | `instagram.users.followers.list` | $0.0030 / 次 |
| [Instagram 关注列表 API](apis/instagram/users/following/list.md) | `instagram.users.following.list` | $0.0030 / 次 |
| [Instagram 用户资料 API](apis/instagram/users/get.md) | `instagram.users.get` | $0.0011 / 次 |
| [Instagram 用户短视频 API](apis/instagram/users/posts/list/reel.md) | `instagram.users.posts.list` | $0.0020 / 次 |
| [Instagram 用户帖子 API](apis/instagram/users/posts/list.md) | `instagram.users.posts.list` | $0.0020 / 次 |
| [Instagram 相似账号 API](apis/instagram/users/related.md) | `instagram.users.related` | $0.0030 / 次 |
| [Instagram 用户搜索 API](apis/instagram/users/search.md) | `instagram.users.search` | $0.0040 / 次 |
| [Instagram 用户快拍 API](apis/instagram/users/stories/list.md) | `instagram.users.stories.list` | $0.0040 / 次 |
| [Instagram 用户被标记的帖子 API](apis/instagram/users/tagged_posts/list.md) | `instagram.users.tagged_posts.list` | $0.0030 / 次 |

## 知乎 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [知乎回答评论 API](apis/zhihu/answers/comments/list.md) | `zhihu.answers.comments.list` | $0.0020 / 次 |
| [知乎回答详情 API](apis/zhihu/answers/get.md) | `zhihu.answers.get` | $0.0020 / 次 |
| [知乎文章详情 API](apis/zhihu/articles/get.md) | `zhihu.articles.get` | $0.0020 / 次 |
| [知乎专栏文章列表 API](apis/zhihu/columns/articles/list.md) | `zhihu.columns.articles.list` | $0.0020 / 次 |
| [知乎评论回复 API](apis/zhihu/comments/replies/list.md) | `zhihu.comments.replies.list` | $0.0020 / 次 |
| [知乎搜索框联想词 API](apis/zhihu/keywords/related.md) | `zhihu.keywords.related` | $0.0020 / 次 |
| [知乎想法详情 API](apis/zhihu/pins/get.md) | `zhihu.pins.get` | $0.0020 / 次 |
| [知乎内容搜索 API](apis/zhihu/posts/search.md) | `zhihu.posts.search` | $0.0020 / 次 |
| [知乎问题回答 API](apis/zhihu/questions/answers/list.md) | `zhihu.questions.answers.list` | $0.0020 / 次 |
| [知乎问题详情 API](apis/zhihu/questions/get.md) | `zhihu.questions.get` | $0.0020 / 次 |
| [知乎话题搜索 API](apis/zhihu/topics/search.md) | `zhihu.topics.search` | $0.0020 / 次 |
| [知乎热榜 API](apis/zhihu/trends/list.md) | `zhihu.trends.list` | $0.0020 / 次 |
| [知乎用户回答 API](apis/zhihu/users/answers/list.md) | `zhihu.users.answers.list` | $0.0020 / 次 |
| [知乎用户文章 API](apis/zhihu/users/articles/list.md) | `zhihu.users.articles.list` | $0.0020 / 次 |
| [知乎用户粉丝列表 API](apis/zhihu/users/followers/list.md) | `zhihu.users.followers.list` | $0.0020 / 次 |
| [知乎用户资料 API](apis/zhihu/users/get.md) | `zhihu.users.get` | $0.0020 / 次 |
| [知乎用户想法 API](apis/zhihu/users/pins/list.md) | `zhihu.users.pins.list` | $0.0020 / 次 |
| [知乎用户搜索 API](apis/zhihu/users/search.md) | `zhihu.users.search` | $0.0020 / 次 |

## 微博 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [微博热搜榜（备用版）API](apis/weibo/backup/trends/list.md) | `weibo.backup.trends.list` | $0.0300 / 次 |
| [微博评论回复 API](apis/weibo/comments/replies/list.md) | `weibo.comments.replies.list` | $0.0020 / 次 |
| [微博评论 API](apis/weibo/posts/comments/list.md) | `weibo.posts.comments.list` | $0.0020 / 次 |
| [微博详情 API](apis/weibo/posts/get.md) | `weibo.posts.get` | $0.0020 / 次 |
| [微博点赞用户 API](apis/weibo/posts/likers/list.md) | `weibo.posts.likers.list` | $0.0020 / 次 |
| [微博视频和图片下载地址 API](apis/weibo/posts/media/get.md) | `weibo.posts.media.get` | $0.0020 / 次 |
| [微博转发列表 API](apis/weibo/posts/reposts/list.md) | `weibo.posts.reposts.list` | $0.0020 / 次 |
| [微博实时搜索 API](apis/weibo/posts/search.md) | `weibo.posts.search` | $0.0020 / 次 |
| [微博按时间搜索 API](apis/weibo/posts/timerange/search.md) | `weibo.posts.timerange.search` | $0.0300 / 次 |
| [微博视频转文字（文案提取、逐字稿）API](apis/weibo/posts/transcript/get.md) | `weibo.posts.transcript.get` | $0.0020 / 次，识别另按分钟 |
| [微博话题搜索 API](apis/weibo/topics/search.md) | `weibo.topics.search` | $0.0020 / 次 |
| [微博热搜榜 API](apis/weibo/trends/list.md) | `weibo.trends.list` | $0.0020 / 次 |
| [微博用户粉丝列表 API](apis/weibo/users/followers/list.md) | `weibo.users.followers.list` | $0.0020 / 次 |
| [微博用户资料 API](apis/weibo/users/get.md) | `weibo.users.get` | $0.0020 / 次 |
| [微博用户微博 API](apis/weibo/users/posts/list.md) | `weibo.users.posts.list` | $0.0020 / 次 |
| [微博用户搜索 API](apis/weibo/users/search.md) | `weibo.users.search` | $0.0020 / 次 |

## B站 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [B站用户投稿（备用版）API](apis/bilibili/backup/users/videos/list.md) | `bilibili.backup.users.videos.list` | $0.0300 / 次 |
| [B站评论回复 API](apis/bilibili/comments/replies/list.md) | `bilibili.comments.replies.list` | $0.0020 / 次 |
| [B站热搜榜 API](apis/bilibili/trends/list.md) | `bilibili.trends.list` | $0.0020 / 次 |
| [B站用户资料 API](apis/bilibili/users/get.md) | `bilibili.users.get` | $0.0020 / 次 |
| [B站UP主搜索 API](apis/bilibili/users/search.md) | `bilibili.users.search` | $0.0020 / 次 |
| [B站用户投稿 API](apis/bilibili/users/videos/list.md) | `bilibili.users.videos.list` | $0.0020 / 次 |
| [B站视频评论 API](apis/bilibili/videos/comments/list.md) | `bilibili.videos.comments.list` | $0.0020 / 次 |
| [B站视频弹幕 API](apis/bilibili/videos/danmaku/list.md) | `bilibili.videos.danmaku.list` | $0.0020 / 次 |
| [B站视频详情 API](apis/bilibili/videos/get.md) | `bilibili.videos.get` | $0.0020 / 次 |
| [B 站视频和音频下载地址 API](apis/bilibili/videos/media/get.md) | `bilibili.videos.media.get` | $0.0020 / 次 |
| [B站视频搜索 API](apis/bilibili/videos/search.md) | `bilibili.videos.search` | $0.0020 / 次 |
| [B站视频转文字（文案提取、逐字稿）API](apis/bilibili/videos/transcript/get.md) | `bilibili.videos.transcript.get` | $0.0040 / 次，识别另按分钟 |
| [B站综合热门 API](apis/bilibili/videos/trending.md) | `bilibili.videos.trending` | $0.0020 / 次 |

## Reddit API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Reddit 帖子评论 API](apis/reddit/posts/comments/list.md) | `reddit.posts.comments.list` | $0.0020 / 次 |
| [Reddit 帖子详情 API](apis/reddit/posts/get.md) | `reddit.posts.get` | $0.0020 / 次 |
| [Reddit 帖子搜索 API](apis/reddit/posts/search.md) | `reddit.posts.search` | $0.0020 / 次 |
| [Reddit 视频字幕 API](apis/reddit/posts/transcript/get.md) | `reddit.posts.transcript.get` | $0.0020 / 次 |
| [Reddit 热门帖子 API](apis/reddit/posts/trending.md) | `reddit.posts.trending` | $0.0020 / 次 |
| [Reddit 社区资料 API](apis/reddit/subreddits/get.md) | `reddit.subreddits.get` | $0.0020 / 次 |
| [Reddit 社区帖子 API](apis/reddit/subreddits/posts/list.md) | `reddit.subreddits.posts.list` | $0.0020 / 次 |
| [Reddit 社区内搜索 API](apis/reddit/subreddits/posts/search.md) | `reddit.subreddits.posts.search` | $0.0008 / 次 |
| [Reddit 趋势搜索词 API](apis/reddit/trends/list.md) | `reddit.trends.list` | $0.0020 / 次 |
| [Reddit 用户评论 API](apis/reddit/users/comments/list.md) | `reddit.users.comments.list` | $0.0020 / 次 |
| [Reddit 用户资料 API](apis/reddit/users/get.md) | `reddit.users.get` | $0.0020 / 次 |
| [Reddit 用户帖子 API](apis/reddit/users/posts/list.md) | `reddit.users.posts.list` | $0.0020 / 次 |
| [Reddit 用户活跃社区 API](apis/reddit/users/subreddits/list.md) | `reddit.users.subreddits.list` | $0.0020 / 次 |

## LinkedIn API

| 接口 | 编号 | 价格 |
|---|---|---|
| [LinkedIn 广告详情 API](apis/linkedin/ads/get.md) | `linkedin.ads.get` | $0.0020 / 次 |
| [LinkedIn 广告库搜索 API](apis/linkedin/ads/search.md) | `linkedin.ads.search` | $0.0020 / 次 |
| [LinkedIn 公司主页 API](apis/linkedin/companies/get.md) | `linkedin.companies.get` | $0.0020 / 次 |
| [LinkedIn 公司帖子 API](apis/linkedin/companies/posts/list.md) | `linkedin.companies.posts.list` | $0.0020 / 次 |
| [LinkedIn 公司搜索 API](apis/linkedin/companies/search.md) | `linkedin.companies.search` | $0.0080 / 次 |
| [LinkedIn 职位搜索 API](apis/linkedin/jobs/search.md) | `linkedin.jobs.search` | $0.0008 / 次 |
| [LinkedIn 帖子评论 API](apis/linkedin/posts/comments/list.md) | `linkedin.posts.comments.list` | $0.0050 / 次 |
| [LinkedIn 帖子详情 API](apis/linkedin/posts/get.md) | `linkedin.posts.get` | $0.0020 / 次 |
| [LinkedIn 帖子搜索 API](apis/linkedin/posts/search.md) | `linkedin.posts.search` | $0.0020 / 次 |
| [LinkedIn 视频字幕 API](apis/linkedin/posts/transcript/get.md) | `linkedin.posts.transcript.get` | $0.0020 / 次 |
| [LinkedIn 个人主页 API](apis/linkedin/users/get.md) | `linkedin.users.get` | $0.0040 / 次 |
| [LinkedIn 个人帖子 API](apis/linkedin/users/posts/list.md) | `linkedin.users.posts.list` | $0.0080 / 次 |

## YouTube API

| 接口 | 编号 | 价格 |
|---|---|---|
| [YouTube 频道资料 API](apis/youtube/channels/get.md) | `youtube.channels.get` | $0.0010 / 次 |
| [YouTube 频道帖子 API](apis/youtube/channels/posts/list.md) | `youtube.channels.posts.list` | $0.0020 / 次 |
| [YouTube 频道搜索 API](apis/youtube/channels/search.md) | `youtube.channels.search` | $0.0020 / 次 |
| [YouTube 频道短视频 API](apis/youtube/channels/videos/list/short.md) | `youtube.channels.videos.list` | $0.0020 / 次 |
| [YouTube 频道视频 API](apis/youtube/channels/videos/list.md) | `youtube.channels.videos.list` | $0.0020 / 次 |
| [YouTube 评论回复 API](apis/youtube/comments/replies/list.md) | `youtube.comments.replies.list` | $0.0020 / 次 |
| [YouTube 帖子详情 API](apis/youtube/posts/get.md) | `youtube.posts.get` | $0.0020 / 次 |
| [YouTube 视频评论 API](apis/youtube/videos/comments/list.md) | `youtube.videos.comments.list` | $0.0020 / 次 |
| [YouTube 视频详情 API](apis/youtube/videos/get.md) | `youtube.videos.get` | $0.0010 / 次 |
| [YouTube 视频搜索 API](apis/youtube/videos/search.md) | `youtube.videos.search` | $0.0010 / 次 |
| [YouTube 视频字幕 API](apis/youtube/videos/transcript/get.md) | `youtube.videos.transcript.get` | $0.0020 / 次 |

## Facebook API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Facebook 活动详情 API](apis/facebook/events/get.md) | `facebook.events.get` | $0.0007 / 次 |
| [Facebook 活动搜索 API](apis/facebook/events/search.md) | `facebook.events.search` | $0.0020 / 次 |
| [Facebook 群组帖子 API](apis/facebook/groups/posts/list.md) | `facebook.groups.posts.list` | $0.0020 / 次 |
| [Facebook 主页资料 API](apis/facebook/pages/get.md) | `facebook.pages.get` | $0.0020 / 次 |
| [Facebook 主页帖子 API](apis/facebook/pages/posts/list.md) | `facebook.pages.posts.list` | $0.0020 / 次 |
| [Facebook 主页 Reels API](apis/facebook/pages/reels/list.md) | `facebook.pages.reels.list` | $0.0020 / 次 |
| [Facebook 帖子评论 API](apis/facebook/posts/comments/list.md) | `facebook.posts.comments.list` | $0.0020 / 次 |
| [Facebook 帖子详情 API](apis/facebook/posts/get.md) | `facebook.posts.get` | $0.0020 / 次 |
| [Facebook 帖子搜索 API](apis/facebook/posts/search.md) | `facebook.posts.search` | $0.0250 / 次 |
| [Facebook 视频字幕 API](apis/facebook/posts/transcript/get.md) | `facebook.posts.transcript.get` | $0.0020 / 次 |

## 快手 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [快手评论回复 API](apis/kuaishou/comments/replies/list.md) | `kuaishou.comments.replies.list` | $0.0020 / 次 |
| [快手热榜 API](apis/kuaishou/trends/list.md) | `kuaishou.trends.list` | $0.0020 / 次 |
| [快手用户资料 API](apis/kuaishou/users/get.md) | `kuaishou.users.get` | $0.0200 / 次 |
| [快手用户搜索 API](apis/kuaishou/users/search.md) | `kuaishou.users.search` | $0.0200 / 次 |
| [快手用户作品 API](apis/kuaishou/users/videos/list.md) | `kuaishou.users.videos.list` | $0.0200 / 次 |
| [快手作品评论 API](apis/kuaishou/videos/comments/list.md) | `kuaishou.videos.comments.list` | $0.0020 / 次 |
| [快手作品详情 API](apis/kuaishou/videos/get.md) | `kuaishou.videos.get` | $0.0020 / 次 |
| [快手视频和图集下载地址 API](apis/kuaishou/videos/media/get.md) | `kuaishou.videos.media.get` | $0.0020 / 次 |
| [快手视频搜索 API](apis/kuaishou/videos/search.md) | `kuaishou.videos.search` | $0.0200 / 次 |
| [快手视频转文字（文案提取、逐字稿）API](apis/kuaishou/videos/transcript/get.md) | `kuaishou.videos.transcript.get` | $0.0020 / 次，识别另按分钟 |

## Meta 广告库 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Meta 广告详情 API](apis/meta/ads/get.md) | `meta.ads.get` | $0.0020 / 次 |
| [Meta 广告库历史搜索 API](apis/meta/ads/history/search.md) | `meta.ads.history.search` | $0.0020 / 次 |
| [Meta 广告库搜索 API](apis/meta/ads/search.md) | `meta.ads.search` | $0.0020 / 次 |
| [Meta 广告视频字幕 API](apis/meta/ads/transcript/get.md) | `meta.ads.transcript.get` | $0.0020 / 次 |
| [Meta 广告主历史广告 API](apis/meta/advertisers/ads/history/list.md) | `meta.advertisers.ads.history.list` | $0.0020 / 次 |
| [Meta 广告主的广告 API](apis/meta/advertisers/ads/list.md) | `meta.advertisers.ads.list` | $0.0020 / 次 |
| [Meta 广告主搜索 API](apis/meta/advertisers/search.md) | `meta.advertisers.search` | $0.0020 / 次 |

## Google 广告 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Google 广告详情 API](apis/google/ads/get.md) | `google.ads.get` | $0.0020 / 次 |
| [Google 广告透明度中心视频原片链接 API](apis/google/ads/media/get.md) | `google.ads.media.get` | $0.0030 / 次 |
| [Google 广告主的广告 API](apis/google/advertisers/ads/list.md) | `google.advertisers.ads.list` | $0.0020 / 次 |
| [Google 广告主搜索 API](apis/google/advertisers/search.md) | `google.advertisers.search` | $0.0020 / 次 |
| [Google 官网域名广告查询 API](apis/google/domains/ads/list.md) | `google.domains.ads.list` | $0.0020 / 次 |

## Threads API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Threads 帖子详情 API](apis/threads/posts/get.md) | `threads.posts.get` | $0.0020 / 次 |
| [Threads 帖子搜索 API](apis/threads/posts/search.md) | `threads.posts.search` | $0.0020 / 次 |
| [Threads 用户资料 API](apis/threads/users/get.md) | `threads.users.get` | $0.0020 / 次 |
| [Threads 用户帖子 API](apis/threads/users/posts/list.md) | `threads.users.posts.list` | $0.0020 / 次 |
| [Threads 账号搜索 API](apis/threads/users/search.md) | `threads.users.search` | $0.0020 / 次 |

## Telegram API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Telegram 频道资料 API](apis/telegram/channels/get.md) | `telegram.channels.get` | $0.0020 / 次 |
| [Telegram 频道消息 API](apis/telegram/channels/messages/list.md) | `telegram.channels.messages.list` | $0.0020 / 次 |
| [Telegram 单条消息 API](apis/telegram/messages/get.md) | `telegram.messages.get` | $0.0020 / 次 |

## Pinterest API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Pinterest 图钉详情 API](apis/pinterest/pins/get.md) | `pinterest.pins.get` | $0.0020 / 次 |
| [Pinterest 图钉搜索 API](apis/pinterest/pins/search.md) | `pinterest.pins.search` | $0.0020 / 次 |
