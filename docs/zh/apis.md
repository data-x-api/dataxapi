# 数据 API 目录

覆盖 94 个平台、546 个接口，提供社交媒体、电商、网页搜索、SEO、AI 搜索与 GEO、广告、达人、AI 生图与视频等数据和 AI 服务。统一接入，按量计费，每次 $0.0003 起。每个接口都列出输入参数、返回数据和价格。

## [抖音 API](https://dataxapi.com/zh/apis/douyin.md)

56 个接口 · $0.0015 起

### 视频 (11)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [抖音视频搜索](https://dataxapi.com/zh/apis/douyin/videos/search.md) | 关键词 · `GET /v1/douyin/videos/search` | 内容列表 | $0.0200/次 |
| [抖音批量作品详情](https://dataxapi.com/zh/apis/douyin/videos/batch/get.md) | 一次查多个编号 · `POST /v1/douyin/videos/batch/get` | 内容 | $0.00115/条，每次最低 $0.0015 |
| [抖音视频详情](https://dataxapi.com/zh/apis/douyin/videos/get.md) | 视频编号 或 链接 · `GET /v1/douyin/videos/get` | 内容 | $0.0020/次 |
| [抖音无水印视频和图片下载地址](https://dataxapi.com/zh/apis/douyin/videos/media/get.md) | 视频编号 或 链接 · `GET /v1/douyin/videos/media/get` | 视频和图片文件 | $0.0020/次 |
| [抖音视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/douyin/videos/transcript/get.md) | 视频编号 或 链接 · `GET /v1/douyin/videos/transcript/get` | 逐字稿 | $0.0020 / 次 + 识别 $0.0038 / 分钟 |
| [抖音热门视频评论关键词](https://dataxapi.com/zh/apis/douyin/videos/comment_keywords/list.md) | 视频编号 · `GET /v1/douyin/videos/comment_keywords/list` | 评论关键词列表 | $0.0025/次 |
| [抖音视频评论](https://dataxapi.com/zh/apis/douyin/videos/comments/list.md) | 视频编号 或 链接 · `GET /v1/douyin/videos/comments/list` | 评论列表 | $0.0020/次 |
| [抖音热门视频点赞者省份分布](https://dataxapi.com/zh/apis/douyin/videos/like_provinces/list.md) | 视频编号 · `GET /v1/douyin/videos/like_provinces/list` | 点赞者省份列表 | $0.0030/次 |
| [抖音视频播放量](https://dataxapi.com/zh/apis/douyin/videos/metrics.md) | 视频编号 或 链接 · `GET /v1/douyin/videos/metrics` | 内容 | $0.0020/次 |
| [抖音相关视频](https://dataxapi.com/zh/apis/douyin/videos/related.md) | 视频编号 · `GET /v1/douyin/videos/related` | 内容列表 | $0.0020/次 |
| [抖音视频榜](https://dataxapi.com/zh/apis/douyin/videos/trending.md) | 无需参数 · `GET /v1/douyin/videos/trending` | 内容列表 | $0.0020/次 |

### 话题 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [抖音话题搜索](https://dataxapi.com/zh/apis/douyin/hashtags/search.md) | 关键词 · `GET /v1/douyin/hashtags/search` | 话题列表 | $0.0200/次 |
| [抖音话题视频](https://dataxapi.com/zh/apis/douyin/hashtags/videos/list.md) | 编号 · `GET /v1/douyin/hashtags/videos/list` | 内容列表 | $0.0020/次 |

### 用户 (5)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [抖音用户搜索](https://dataxapi.com/zh/apis/douyin/users/search.md) | 关键词 · `GET /v1/douyin/users/search` | 账号列表 | $0.0020/次 |
| [抖音批量作者资料](https://dataxapi.com/zh/apis/douyin/users/batch/get.md) | 一次查多个编号 · `POST /v1/douyin/users/batch/get` | 账号 | $0.00115/条，每次最低 $0.0015 |
| [抖音用户资料](https://dataxapi.com/zh/apis/douyin/users/get.md) | 用户编号 或 链接 · `GET /v1/douyin/users/get` | 账号 | $0.0020/次 |
| [抖音达人互动与粉丝趋势](https://dataxapi.com/zh/apis/douyin/users/history.md) | 用户编号 · `GET/POST /v1/douyin/users/history` | 账号近期变化 | $0.0020/次 |
| [抖音用户视频](https://dataxapi.com/zh/apis/douyin/users/videos/list.md) | 用户编号 或 链接 · `GET /v1/douyin/users/videos/list` | 内容列表 | $0.0020/次 |

### 评论 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [抖音评论回复](https://dataxapi.com/zh/apis/douyin/comments/replies/list.md) | 评论编号 + 所属内容的编号 · `GET /v1/douyin/comments/replies/list` | 评论列表 | $0.0020/次 |

### 热榜 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [抖音热词上榜历史](https://dataxapi.com/zh/apis/douyin/trends/history/list.md) | 无需参数 · `GET /v1/douyin/trends/history/list` | 热词上榜记录列表 | $0.0020/次 |
| [抖音热榜](https://dataxapi.com/zh/apis/douyin/trends/list.md) | 无需参数 · `GET /v1/douyin/trends/list` | 热点列表 | $0.0020/次 |

### 关键词 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [抖音搜索框联想词](https://dataxapi.com/zh/apis/douyin/keywords/related.md) | 要查的关键词 · `GET /v1/douyin/keywords/related` | 关联词列表 | $0.0200/次 |

### 音乐 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [抖音音乐搜索](https://dataxapi.com/zh/apis/douyin/music/search.md) | 关键词 · `GET /v1/douyin/music/search` | 音乐列表 | $0.0200/次 |
| [抖音音乐详情（背景音乐 MP3 和使用人数）](https://dataxapi.com/zh/apis/douyin/music/get.md) | 编号 · `GET /v1/douyin/music/get` | 音乐 | $0.0020/次 |
| [抖音同款音乐作品](https://dataxapi.com/zh/apis/douyin/tracks/videos/list.md) | 编号 · `GET /v1/douyin/tracks/videos/list` | 内容列表 | $0.0020/次 |

### 直播 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [抖音直播搜索](https://dataxapi.com/zh/apis/douyin/lives/search.md) | 关键词 · `GET /v1/douyin/lives/search` | 账号列表 | $0.0200/次 |
| [抖音直播间状态](https://dataxapi.com/zh/apis/douyin/live/rooms/get.md) | 编号 · `GET /v1/douyin/live/rooms/get` | 直播间 | $0.0020/次 |

### 商城 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [抖音商品搜索](https://dataxapi.com/zh/apis/douyin/shop/products/search.md) | 关键词 · `GET /v1/douyin/shop/products/search` | 商品列表 | $0.0250/次 |
| [抖音商品详情](https://dataxapi.com/zh/apis/douyin/shop/products/get.md) | 商品编号 或 链接 · `GET /v1/douyin/shop/products/get` | 商品 | $0.0250/次 |
| [抖音商品评价](https://dataxapi.com/zh/apis/douyin/shop/products/reviews/list.md) | 商品编号 或 链接 · `GET /v1/douyin/shop/products/reviews/list` | 评价列表 | $0.0250/次 |

### 智能搜索 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [抖音 AI 搜索回答](https://dataxapi.com/zh/apis/douyin/ai_search/get.md) | 问题 · `POST /v1/douyin/ai_search/get` | AI 回答与来源 | $0.03036/次 |

### [巨量算数](https://dataxapi.com/zh/apis/douyin/index.md) (10)

抖音官方的指数工具：关键词和品牌的逐日指数、搜索人群画像、关联词、实时热点和达人指标。

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [抖音巨量算数关键词热门视频](https://dataxapi.com/zh/apis/douyin/index/videos/search.md) | 关键词 · `GET /v1/douyin/index/videos/search` | 内容列表 | $0.0020/次 |
| [抖音巨量算数达人粉丝画像](https://dataxapi.com/zh/apis/douyin/index/creators/audience/get.md) | 编号 · `GET /v1/douyin/index/creators/audience/get` | 粉丝画像 | $0.0020/次 |
| [抖音巨量算数关键词人群画像](https://dataxapi.com/zh/apis/douyin/index/keywords/audience/get.md) | 要查的关键词 · `GET /v1/douyin/index/keywords/audience/get` | 关键词人群画像 | $0.0020/次 |
| [抖音巨量算数品牌指数趋势](https://dataxapi.com/zh/apis/douyin/index/brands/history.md) | 要查的品牌名 · `GET /v1/douyin/index/brands/history` | 品牌指数历史 | $0.0020/次 |
| [抖音巨量算数品牌指数对比](https://dataxapi.com/zh/apis/douyin/index/brands/metrics.md) | 要查的品牌名 · `GET /v1/douyin/index/brands/metrics` | 品牌指数均值 | $0.0020/次 |
| [抖音巨量算数达人核心指标](https://dataxapi.com/zh/apis/douyin/index/creators/metrics.md) | 编号 · `GET /v1/douyin/index/creators/metrics` | 巨量算数达人核心指标 | $0.0020/次 |
| [抖音巨量算数达人热门视频](https://dataxapi.com/zh/apis/douyin/index/creators/videos/list.md) | 编号 · `GET /v1/douyin/index/creators/videos/list` | 内容列表 | $0.0020/次 |
| [抖音巨量算数关键词热度趋势](https://dataxapi.com/zh/apis/douyin/index/keywords/history.md) | 发布时间不早于 · `GET/POST /v1/douyin/index/keywords/history` | 关键词指数历史列表 | $0.0060/次 |
| [抖音巨量算数关联词](https://dataxapi.com/zh/apis/douyin/index/keywords/related.md) | 要查的关键词 · `GET /v1/douyin/index/keywords/related` | 关联词列表 | $0.0020/次 |
| [抖音巨量算数实时热点](https://dataxapi.com/zh/apis/douyin/index/trends/list.md) | 无需参数 · `GET /v1/douyin/index/trends/list` | 热点列表 | $0.0020/次 |

### [星图](https://dataxapi.com/zh/apis/douyin/xingtu.md) (13)

抖音官方的达人合作平台：达人搜索、报价、粉丝画像、传播和转化数据。

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [抖音星图达人搜索](https://dataxapi.com/zh/apis/douyin/xingtu/creators/search.md) | 关键词 · `GET /v1/douyin/xingtu/creators/search` | 达人列表 | $0.0040/次 |
| [抖音星图达人粉丝画像（备用版）](https://dataxapi.com/zh/apis/douyin/xingtu/backup/creators/audience/get.md) | 编号 · `GET /v1/douyin/xingtu/backup/creators/audience/get` | 粉丝画像 | $0.0400/次 |
| [抖音星图达人粉丝画像](https://dataxapi.com/zh/apis/douyin/xingtu/creators/audience/get.md) | 编号 · `GET /v1/douyin/xingtu/creators/audience/get` | 粉丝画像 | $0.0040/次 |
| [抖音星图达人内容分布](https://dataxapi.com/zh/apis/douyin/xingtu/creators/content_mix/get.md) | 编号 · `GET /v1/douyin/xingtu/creators/content_mix/get` | 星图达人内容分布 | $0.0040/次 |
| [抖音星图达人转化能力](https://dataxapi.com/zh/apis/douyin/xingtu/creators/conversion/get.md) | 编号 · `GET /v1/douyin/xingtu/creators/conversion/get` | 星图达人转化能力 | $0.0040/次 |
| [抖音星图达人资料](https://dataxapi.com/zh/apis/douyin/xingtu/creators/get.md) | 编号 · `GET/POST /v1/douyin/xingtu/creators/get` | 达人 | $0.0040/次 |
| [抖音星图达人内容热词](https://dataxapi.com/zh/apis/douyin/xingtu/creators/keywords/get.md) | 编号 · `GET /v1/douyin/xingtu/creators/keywords/get` | 星图达人内容热词 | $0.0020/次 |
| [抖音星图达人商业报价](https://dataxapi.com/zh/apis/douyin/xingtu/creators/rates/get.md) | 编号 · `GET /v1/douyin/xingtu/creators/rates/get` | 达人报价 | $0.0400/次 |
| [抖音星图达人星图指数](https://dataxapi.com/zh/apis/douyin/xingtu/creators/scores/get.md) | 编号 · `GET /v1/douyin/xingtu/creators/scores/get` | 星图达人指数 | $0.0080/次 |
| [抖音星图视频数据报告（播放量、完播率）](https://dataxapi.com/zh/apis/douyin/xingtu/videos/get.md) | 编号 或 链接 · `GET /v1/douyin/xingtu/videos/get` | 内容 | $0.0040/次 |
| [抖音星图营销活动日历](https://dataxapi.com/zh/apis/douyin/xingtu/campaigns/list.md) | 发布时间不早于 + 发布时间不晚于 · `GET /v1/douyin/xingtu/campaigns/list` | 星图营销活动列表 | $0.0040/次 |
| [抖音星图达人传播数据](https://dataxapi.com/zh/apis/douyin/xingtu/creators/metrics.md) | 编号 · `GET /v1/douyin/xingtu/creators/metrics` | 星图达人传播数据 | $0.0040/次 |
| [抖音星图达人作品表现](https://dataxapi.com/zh/apis/douyin/xingtu/creators/videos/list.md) | 编号 · `GET /v1/douyin/xingtu/creators/videos/list` | 星图达人作品列表 | $0.0040/次 |

### 备用版 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [抖音视频搜索（备用版）](https://dataxapi.com/zh/apis/douyin/backup/videos/search.md) | 关键词 · `GET /v1/douyin/backup/videos/search` | 内容列表 | $0.0300/次 |
| [抖音用户视频（备用版）](https://dataxapi.com/zh/apis/douyin/backup/users/videos/list.md) | 编号 或 链接 · `GET /v1/douyin/backup/users/videos/list` | 内容列表 | $0.0300/次 |

## [小红书 API](https://dataxapi.com/zh/apis/xiaohongshu.md)

42 个接口 · $0.0150 起

### 视频 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [小红书视频笔记详情（视频地址和字幕）](https://dataxapi.com/zh/apis/xiaohongshu/videos/get.md) | 视频编号 或 链接 · `GET /v1/xiaohongshu/videos/get` | 内容 | $0.0200/次 |
| [小红书无水印视频下载地址（各档清晰度和字幕）](https://dataxapi.com/zh/apis/xiaohongshu/videos/media/get.md) | 视频编号 或 链接 · `GET /v1/xiaohongshu/videos/media/get` | 视频和图片文件 | $0.0200/次 |
| [小红书视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/xiaohongshu/videos/transcript/get.md) | 视频编号 或 链接 · `GET /v1/xiaohongshu/videos/transcript/get` | 逐字稿 | $0.0200 / 次 + 识别 $0.0038 / 分钟 |

### 笔记 (5)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [小红书笔记搜索](https://dataxapi.com/zh/apis/xiaohongshu/notes/search.md) | 关键词 · `GET /v1/xiaohongshu/notes/search` | 内容列表 | $0.0200/次 |
| [小红书笔记详情](https://dataxapi.com/zh/apis/xiaohongshu/notes/get.md) | 笔记编号 或 链接 · `GET /v1/xiaohongshu/notes/get` | 内容 | $0.0200/次 |
| [小红书无水印原图和实况图下载地址](https://dataxapi.com/zh/apis/xiaohongshu/notes/media/get.md) | 笔记编号 或 链接 · `GET /v1/xiaohongshu/notes/media/get` | 视频和图片文件 | $0.0200/次 |
| [小红书低粉黑马爆文榜](https://dataxapi.com/zh/apis/xiaohongshu/notes/breakout/list.md) | 哪一天，写成 2026-12-24 + 只要这个内容类目的，类目照平台的原话写 · `GET /v1/xiaohongshu/notes/breakout/list` | 低粉爆文列表 | $0.0150/次 |
| [小红书笔记评论](https://dataxapi.com/zh/apis/xiaohongshu/notes/comments/list.md) | 笔记编号 或 链接 · `GET /v1/xiaohongshu/notes/comments/list` | 评论列表 | $0.0200/次 |

### 图片 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [小红书图片搜索](https://dataxapi.com/zh/apis/xiaohongshu/images/search.md) | 关键词 · `GET /v1/xiaohongshu/images/search` | 内容列表 | $0.0200/次 |

### 话题 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [小红书话题详情](https://dataxapi.com/zh/apis/xiaohongshu/topics/get.md) | 编号 · `GET /v1/xiaohongshu/topics/get` | 话题 | $0.0200/次 |
| [小红书话题笔记](https://dataxapi.com/zh/apis/xiaohongshu/topics/notes/list.md) | 编号 · `GET /v1/xiaohongshu/topics/notes/list` | 内容列表 | $0.0200/次 |

### 用户 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [小红书用户搜索](https://dataxapi.com/zh/apis/xiaohongshu/users/search.md) | 关键词 · `GET /v1/xiaohongshu/users/search` | 账号列表 | $0.0200/次 |
| [小红书用户资料](https://dataxapi.com/zh/apis/xiaohongshu/users/get.md) | 用户编号 或 链接 · `GET /v1/xiaohongshu/users/get` | 账号 | $0.0200/次 |
| [小红书用户笔记](https://dataxapi.com/zh/apis/xiaohongshu/users/notes/list.md) | 用户编号 或 链接 · `GET /v1/xiaohongshu/users/notes/list` | 内容列表 | $0.0200/次 |

### 评论 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [小红书评论回复](https://dataxapi.com/zh/apis/xiaohongshu/comments/replies/list.md) | 评论编号 + 所属内容的编号 · `GET /v1/xiaohongshu/comments/replies/list` | 评论列表 | $0.0200/次 |

### 热榜 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [小红书热点](https://dataxapi.com/zh/apis/xiaohongshu/trends/list.md) | 无需参数 · `GET /v1/xiaohongshu/trends/list` | 热点列表 | $0.0200/次 |

### 关键词 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [小红书搜索框联想词](https://dataxapi.com/zh/apis/xiaohongshu/keywords/related.md) | 要查的关键词 · `GET /v1/xiaohongshu/keywords/related` | 关联词列表 | $0.0200/次 |

### 点点 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [小红书点点网页版回答](https://dataxapi.com/zh/apis/xiaohongshu/diandian/get.md) | 问题 · `POST /v1/xiaohongshu/diandian/get` | AI 回答与来源 | $0.12684/次 |
| [小红书点点 App 回答](https://dataxapi.com/zh/apis/xiaohongshu/app/diandian/get.md) | 问题 · `POST /v1/xiaohongshu/app/diandian/get` | AI 回答与来源 | $0.25356/次 |

### 网页版 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [小红书点点网页版回答与截图](https://dataxapi.com/zh/apis/xiaohongshu/web/diandian/get.md) | 问题 · `POST /v1/xiaohongshu/web/diandian/get` | AI 回答与来源 | $0.25356/次 |

### [蒲公英](https://dataxapi.com/zh/apis/xiaohongshu/pgy.md) (17)

小红书官方的博主合作平台：博主搜索、报价、粉丝画像和数据表现，以及关键词搜索指数。

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [小红书蒲公英博主搜索](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/search.md) | 无需参数 · `GET /v1/xiaohongshu/pgy/creators/search` | 达人列表 | $0.0400/次 |
| [小红书蒲公英直播买手搜索](https://dataxapi.com/zh/apis/xiaohongshu/pgy/live_creators/search.md) | 无需参数 · `GET /v1/xiaohongshu/pgy/live_creators/search` | 直播买手列表 | $0.0450/次 |
| [小红书蒲公英内容广场搜索](https://dataxapi.com/zh/apis/xiaohongshu/pgy/posts/search.md) | 关键词 · `GET /v1/xiaohongshu/pgy/posts/search` | 蒲公英博主笔记列表 | $0.0350/次 |
| [小红书蒲公英博主粉丝画像](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/audience/get.md) | 编号 · `GET /v1/xiaohongshu/pgy/creators/audience/get` | 粉丝画像 | $0.0400/次 |
| [小红书蒲公英博主详情](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/get.md) | 编号 · `GET /v1/xiaohongshu/pgy/creators/get` | 达人 | $0.0400/次 |
| [小红书蒲公英笔记数据](https://dataxapi.com/zh/apis/xiaohongshu/pgy/notes/get.md) | 编号 · `GET /v1/xiaohongshu/pgy/notes/get` | 蒲公英笔记详情 | $0.0400/次 |
| [小红书蒲公英博主核心数据趋势](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/costs/history.md) | 编号 · `GET /v1/xiaohongshu/pgy/creators/costs/history` | 蒲公英博主核心数据趋势 | $0.0400/次 |
| [小红书蒲公英博主合作成本和数据概览](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/costs/metrics.md) | 编号 · `GET /v1/xiaohongshu/pgy/creators/costs/metrics` | 蒲公英博主合作成本和数据概览 | $0.0400/次 |
| [小红书蒲公英博主粉丝趋势](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/followers/history.md) | 编号 · `GET /v1/xiaohongshu/pgy/creators/followers/history` | 粉丝数变化 | $0.0400/次 |
| [小红书蒲公英博主粉丝概览](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/followers/metrics.md) | 编号 · `GET /v1/xiaohongshu/pgy/creators/followers/metrics` | 蒲公英博主粉丝概览 | $0.0400/次 |
| [小红书蒲公英博主数据表现](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/metrics.md) | 编号 · `GET /v1/xiaohongshu/pgy/creators/metrics` | 蒲公英博主数据表现 | $0.0400/次 |
| [小红书蒲公英博主笔记](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/notes/list.md) | 编号 · `GET /v1/xiaohongshu/pgy/creators/notes/list` | 蒲公英博主笔记列表 | $0.0400/次 |
| [小红书蒲公英相似博主](https://dataxapi.com/zh/apis/xiaohongshu/pgy/creators/related.md) | 编号 · `GET /v1/xiaohongshu/pgy/creators/related` | 达人列表 | $0.0400/次 |
| [小红书蒲公英关键词逐日搜索指数](https://dataxapi.com/zh/apis/xiaohongshu/pgy/keywords/history.md) | 要查的关键词 · `GET /v1/xiaohongshu/pgy/keywords/history` | 关键词指数历史 | $0.0400/次 |
| [小红书蒲公英关键词大盘](https://dataxapi.com/zh/apis/xiaohongshu/pgy/keywords/metrics.md) | 要查的关键词 · `GET /v1/xiaohongshu/pgy/keywords/metrics` | 蒲公英关键词大盘 | $0.0450/次 |
| [小红书蒲公英关联词](https://dataxapi.com/zh/apis/xiaohongshu/pgy/keywords/related.md) | 要查的关键词 · `GET /v1/xiaohongshu/pgy/keywords/related` | 关联词列表 | $0.0400/次 |
| [小红书蒲公英内容广场热门笔记](https://dataxapi.com/zh/apis/xiaohongshu/pgy/notes/trending.md) | 无需参数 · `GET /v1/xiaohongshu/pgy/notes/trending` | 内容列表 | $0.0400/次 |

### [小红书商城](https://dataxapi.com/zh/apis/xiaohongshu/shop.md) (5)

小红书商城的公开商品数据：商品搜索、商品详情和买家评价。

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [小红书商品搜索](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/search.md) | 关键词 · `GET /v1/xiaohongshu/shop/products/search` | 商品列表 | $0.0200/次 |
| [小红书商品详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/get.md) | 商品编号 · `GET /v1/xiaohongshu/shop/products/get` | 商品 | $0.0200/次 |
| [小红书店铺详情](https://dataxapi.com/zh/apis/xiaohongshu/shop/sellers/get.md) | 店铺编号 · `GET /v1/xiaohongshu/shop/sellers/get` | 店铺概况 | $0.0450/次 |
| [小红书商品评价](https://dataxapi.com/zh/apis/xiaohongshu/shop/products/reviews/list.md) | 商品编号 · `GET /v1/xiaohongshu/shop/products/reviews/list` | 评价列表 | $0.0200/次 |
| [小红书店铺在售商品](https://dataxapi.com/zh/apis/xiaohongshu/shop/sellers/products/list.md) | 店铺编号 · `GET /v1/xiaohongshu/shop/sellers/products/list` | 店铺商品规格列表 | $0.0450/次 |

## [微信公众号 API](https://dataxapi.com/zh/apis/wechat_mp.md)

11 个接口 · $0.0120 起

### 文章 (6)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信公众号文章详情和互动数据](https://dataxapi.com/zh/apis/wechat_mp/articles/full/get.md) | 链接 · `GET /v1/wechat_mp/articles/full/get` | 内容 | $0.0400/次 |
| [微信公众号文章详情](https://dataxapi.com/zh/apis/wechat_mp/articles/get.md) | 链接 · `GET /v1/wechat_mp/articles/get` | 内容 | $0.0200/次 |
| [微信公众号文章评论](https://dataxapi.com/zh/apis/wechat_mp/articles/comments/list.md) | 链接 · `GET /v1/wechat_mp/articles/comments/list` | 评论列表 | $0.0200/次 |
| [微信公众号文章互动数据](https://dataxapi.com/zh/apis/wechat_mp/articles/metrics.md) | 链接 · `GET /v1/wechat_mp/articles/metrics` | 内容 | $0.0200/次 |
| [微信公众号十万加爆款文章榜](https://dataxapi.com/zh/apis/wechat_mp/articles/top_reads/list.md) | 哪一天，写成 2026-12-24 + 只要这个内容类目的，类目照平台的原话写 · `GET /v1/wechat_mp/articles/top_reads/list` | 十万加文章列表 | $0.0120/次 |
| [微信公众号低粉爆文榜](https://dataxapi.com/zh/apis/wechat_mp/articles/trending.md) | 发布时间不晚于 · `GET /v1/wechat_mp/articles/trending` | 内容列表 | $0.0600/次 |

### 公众号 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信公众号账号搜索](https://dataxapi.com/zh/apis/wechat_mp/accounts/search.md) | 关键词 · `GET /v1/wechat_mp/accounts/search` | 账号列表 | $0.05635/条，每次最低 $0.0600 |
| [微信公众号资料](https://dataxapi.com/zh/apis/wechat_mp/accounts/get.md) | 账号编号 · `GET /v1/wechat_mp/accounts/get` | 账号 | $0.0200/次 |
| [微信公众号主体信息](https://dataxapi.com/zh/apis/wechat_mp/accounts/owner/get.md) | 账号编号 · `GET /v1/wechat_mp/accounts/owner/get` | 账号主体 | $0.1/次 |
| [微信公众号文章列表](https://dataxapi.com/zh/apis/wechat_mp/accounts/articles/list.md) | 账号编号 · `GET /v1/wechat_mp/accounts/articles/list` | 内容列表 | $0.0200/次 |

### 评论 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信公众号评论回复](https://dataxapi.com/zh/apis/wechat_mp/comments/replies/list.md) | 评论编号 + 所属内容的编号 · `GET /v1/wechat_mp/comments/replies/list` | 评论列表 | $0.0200/次 |

## [B站 API](https://dataxapi.com/zh/apis/bilibili.md)

14 个接口 · $0.0020 起

### 视频 (7)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [B站视频搜索](https://dataxapi.com/zh/apis/bilibili/videos/search.md) | 关键词 · `GET /v1/bilibili/videos/search` | 内容列表 | $0.0020/次 |
| [B站视频详情](https://dataxapi.com/zh/apis/bilibili/videos/get.md) | 视频编号 或 链接 · `GET /v1/bilibili/videos/get` | 内容 | $0.0020/次 |
| [B 站视频和音频下载地址](https://dataxapi.com/zh/apis/bilibili/videos/media/get.md) | 视频编号 或 链接 · `GET /v1/bilibili/videos/media/get` | 视频和图片文件 | $0.0020/次 |
| [B站视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/bilibili/videos/transcript/get.md) | 视频编号 或 链接 · `GET /v1/bilibili/videos/transcript/get` | 逐字稿 | $0.0040 / 次 + 识别 $0.0038 / 分钟 |
| [B站视频评论](https://dataxapi.com/zh/apis/bilibili/videos/comments/list.md) | 视频编号 · `GET /v1/bilibili/videos/comments/list` | 评论列表 | $0.0020/次 |
| [B站视频弹幕](https://dataxapi.com/zh/apis/bilibili/videos/danmaku/list.md) | 视频分 P 的编号（cid） · `GET /v1/bilibili/videos/danmaku/list` | 弹幕列表 | $0.0020/次 |
| [B站综合热门](https://dataxapi.com/zh/apis/bilibili/videos/trending.md) | 无需参数 · `GET /v1/bilibili/videos/trending` | 内容列表 | $0.0020/次 |

### 用户 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [B站UP主搜索](https://dataxapi.com/zh/apis/bilibili/users/search.md) | 关键词 · `GET /v1/bilibili/users/search` | 账号列表 | $0.0020/次 |
| [B站用户资料](https://dataxapi.com/zh/apis/bilibili/users/get.md) | 用户编号 · `GET /v1/bilibili/users/get` | 账号 | $0.0020/次 |
| [B站用户动态](https://dataxapi.com/zh/apis/bilibili/users/posts/list.md) | 用户编号 · `GET /v1/bilibili/users/posts/list` | 内容列表 | $0.0020/次 |
| [B站用户投稿](https://dataxapi.com/zh/apis/bilibili/users/videos/list.md) | 用户编号 · `GET /v1/bilibili/users/videos/list` | 内容列表 | $0.0020/次 |

### 评论 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [B站评论回复](https://dataxapi.com/zh/apis/bilibili/comments/replies/list.md) | 评论编号 + 所属内容的编号 · `GET /v1/bilibili/comments/replies/list` | 评论列表 | $0.0020/次 |

### 热榜 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [B站热搜榜](https://dataxapi.com/zh/apis/bilibili/trends/list.md) | 无需参数 · `GET /v1/bilibili/trends/list` | 热点列表 | $0.0020/次 |

### 备用版 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [B站用户投稿（备用版）](https://dataxapi.com/zh/apis/bilibili/backup/users/videos/list.md) | 编号 · `GET /v1/bilibili/backup/users/videos/list` | 内容列表 | $0.0300/次 |

## [快手 API](https://dataxapi.com/zh/apis/kuaishou.md)

11 个接口 · $0.0020 起

### 视频 (5)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [快手视频搜索](https://dataxapi.com/zh/apis/kuaishou/videos/search.md) | 关键词 · `GET /v1/kuaishou/videos/search` | 内容列表 | $0.0200/次 |
| [快手作品详情](https://dataxapi.com/zh/apis/kuaishou/videos/get.md) | 视频编号 或 链接 · `GET /v1/kuaishou/videos/get` | 内容 | $0.0020/次 |
| [快手视频和图集下载地址](https://dataxapi.com/zh/apis/kuaishou/videos/media/get.md) | 视频编号 或 链接 · `GET /v1/kuaishou/videos/media/get` | 视频和图片文件 | $0.0020/次 |
| [快手视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/kuaishou/videos/transcript/get.md) | 视频编号 或 链接 · `GET /v1/kuaishou/videos/transcript/get` | 逐字稿 | $0.0020 / 次 + 识别 $0.0038 / 分钟 |
| [快手作品评论](https://dataxapi.com/zh/apis/kuaishou/videos/comments/list.md) | 视频编号 或 链接 · `GET /v1/kuaishou/videos/comments/list` | 评论列表 | $0.0020/次 |

### 用户 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [快手用户搜索](https://dataxapi.com/zh/apis/kuaishou/users/search.md) | 关键词 · `GET /v1/kuaishou/users/search` | 账号列表 | $0.0200/次 |
| [快手用户资料](https://dataxapi.com/zh/apis/kuaishou/users/get.md) | 用户编号 · `GET /v1/kuaishou/users/get` | 账号 | $0.0200/次 |
| [快手用户作品](https://dataxapi.com/zh/apis/kuaishou/users/videos/list.md) | 用户编号 · `GET /v1/kuaishou/users/videos/list` | 内容列表 | $0.0200/次 |

### 评论 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [快手评论回复](https://dataxapi.com/zh/apis/kuaishou/comments/replies/list.md) | 评论编号 + 所属内容的编号 · `GET /v1/kuaishou/comments/replies/list` | 评论列表 | $0.0020/次 |

### 热榜 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [快手热榜](https://dataxapi.com/zh/apis/kuaishou/trends/list.md) | 无需参数 · `GET /v1/kuaishou/trends/list` | 热点列表 | $0.0020/次 |

### 商城 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [快手小店热销榜](https://dataxapi.com/zh/apis/kuaishou/shop/products/trending.md) | 无需参数 · `GET /v1/kuaishou/shop/products/trending` | 商品列表 | $0.0020/次 |

## [Telegram API](https://dataxapi.com/zh/apis/telegram.md)

3 个接口 · $0.0020 起

### 频道 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Telegram 频道资料](https://dataxapi.com/zh/apis/telegram/channels/get.md) | 用户名 · `GET /v1/telegram/channels/get` | 账号 | $0.0020/次 |
| [Telegram 频道消息](https://dataxapi.com/zh/apis/telegram/channels/messages/list.md) | 用户名 · `GET /v1/telegram/channels/messages/list` | 内容列表 | $0.0020/次 |

### 消息 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Telegram 单条消息](https://dataxapi.com/zh/apis/telegram/messages/get.md) | 编号 或 链接 · `GET /v1/telegram/messages/get` | 内容 | $0.0020/次 |

## [X（推特）API](https://dataxapi.com/zh/apis/x.md)

21 个接口 · $0.0003 起

### 帖子 (7)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [X 帖子搜索](https://dataxapi.com/zh/apis/x/posts/search.md) | 关键词 · `GET /v1/x/posts/search` | 内容列表 | $0.0020/次 |
| [X 长文详情](https://dataxapi.com/zh/apis/x/posts/article/get.md) | 帖子编号 · `GET /v1/x/posts/article/get` | 内容 | $0.0020/次 |
| [X 帖子详情](https://dataxapi.com/zh/apis/x/posts/get.md) | 帖子编号 或 链接 · `GET /v1/x/posts/get` | 内容 | $0.0003/次 |
| [X 视频字幕](https://dataxapi.com/zh/apis/x/posts/transcript/get.md) | 帖子编号 或 链接 · `GET /v1/x/posts/transcript/get` | 逐字稿 | $0.0020/次 |
| [X 帖子引用列表](https://dataxapi.com/zh/apis/x/posts/quotes/list.md) | 帖子编号 · `GET /v1/x/posts/quotes/list` | 内容列表 | $0.0003/条 |
| [X 帖子回复列表](https://dataxapi.com/zh/apis/x/posts/replies/list.md) | 帖子编号 · `GET /v1/x/posts/replies/list` | 内容列表 | $0.0020/次 |
| [X 帖子转推用户](https://dataxapi.com/zh/apis/x/posts/retweeters/list.md) | 帖子编号 · `GET /v1/x/posts/retweeters/list` | 账号列表 | $0.0020/次 |

### 用户 (6)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [X 用户搜索](https://dataxapi.com/zh/apis/x/users/search.md) | 关键词 · `GET /v1/x/users/search` | 账号列表 | $0.0004/条 |
| [X 用户资料](https://dataxapi.com/zh/apis/x/users/get.md) | 用户编号 或 用户名 · `GET/POST /v1/x/users/get` | 账号 | $0.0004/条 |
| [X 用户粉丝列表](https://dataxapi.com/zh/apis/x/users/followers/list.md) | 用户名 · `GET /v1/x/users/followers/list` | 账号列表 | $0.0001/条，每次最低 $0.0004 |
| [X 用户关注列表](https://dataxapi.com/zh/apis/x/users/following/list.md) | 用户名 · `GET /v1/x/users/following/list` | 账号列表 | $0.0001/条，每次最低 $0.0004 |
| [X 用户提及](https://dataxapi.com/zh/apis/x/users/mentions/list.md) | 用户名 · `GET /v1/x/users/mentions/list` | 内容列表 | $0.0003/条 |
| [X 用户帖子列表](https://dataxapi.com/zh/apis/x/users/posts/list.md) | 用户名 · `GET /v1/x/users/posts/list` | 内容列表 | $0.0020/次 |

### 对话串 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [X 帖子对话串](https://dataxapi.com/zh/apis/x/threads/posts/list.md) | 编号 · `GET /v1/x/threads/posts/list` | 内容列表 | $0.0003/条 |

### 热榜 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [X 趋势榜](https://dataxapi.com/zh/apis/x/trends/list.md) | 无需参数 · `GET /v1/x/trends/list` | 热点列表 | $0.0090/次 |

### [社群](https://dataxapi.com/zh/apis/x/communities.md) (3)

X 的社群（Communities）：社群资料、社群里的帖子和成员。

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [X 社群资料](https://dataxapi.com/zh/apis/x/communities/get.md) | 编号 · `GET /v1/x/communities/get` | 社区 | $0.0004/次 |
| [X 社群成员](https://dataxapi.com/zh/apis/x/communities/members/list.md) | 编号 · `GET /v1/x/communities/members/list` | 账号列表 | $0.0004/条 |
| [X 社群帖子](https://dataxapi.com/zh/apis/x/communities/posts/list.md) | 编号 · `GET /v1/x/communities/posts/list` | 内容列表 | $0.0003/条 |

### [列表](https://dataxapi.com/zh/apis/x/lists.md) (3)

X 的列表（Lists）：列表里的帖子、成员和关注者。

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [X 列表关注者](https://dataxapi.com/zh/apis/x/lists/followers/list.md) | 编号 · `GET /v1/x/lists/followers/list` | 账号列表 | $0.0004/条 |
| [X 列表成员](https://dataxapi.com/zh/apis/x/lists/members/list.md) | 编号 · `GET /v1/x/lists/members/list` | 账号列表 | $0.0004/条 |
| [X 列表帖子](https://dataxapi.com/zh/apis/x/lists/posts/list.md) | 编号 · `GET /v1/x/lists/posts/list` | 内容列表 | $0.0020/次 |

## [Facebook API](https://dataxapi.com/zh/apis/facebook.md)

12 个接口 · $0.0007 起

### 帖子 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Facebook 帖子搜索](https://dataxapi.com/zh/apis/facebook/posts/search.md) | 关键词 · `GET /v1/facebook/posts/search` | 内容列表 | $0.0250/次 |
| [Facebook 帖子详情](https://dataxapi.com/zh/apis/facebook/posts/get.md) | 链接 · `GET /v1/facebook/posts/get` | 内容 | $0.0020/次 |
| [Facebook 视频字幕](https://dataxapi.com/zh/apis/facebook/posts/transcript/get.md) | 帖子编号 · `GET /v1/facebook/posts/transcript/get` | 逐字稿 | $0.0020/次 |
| [Facebook 帖子评论](https://dataxapi.com/zh/apis/facebook/posts/comments/list.md) | 帖子编号 · `GET /v1/facebook/posts/comments/list` | 评论列表 | $0.0020/次 |

### 主页 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Facebook 主页搜索](https://dataxapi.com/zh/apis/facebook/pages/search.md) | 关键词 · `GET /v1/facebook/pages/search` | 账号列表 | $0.0035/次 |
| [Facebook 主页资料](https://dataxapi.com/zh/apis/facebook/pages/get.md) | 编号 或 用户名 或 链接 · `GET /v1/facebook/pages/get` | 账号 | $0.0020/次 |
| [Facebook 主页帖子](https://dataxapi.com/zh/apis/facebook/pages/posts/list.md) | 编号 或 用户名 或 链接 · `GET /v1/facebook/pages/posts/list` | 内容列表 | $0.0020/次 |
| [Facebook 主页 Reels](https://dataxapi.com/zh/apis/facebook/pages/reels/list.md) | 用户名 或 链接 · `GET /v1/facebook/pages/reels/list` | 内容列表 | $0.0020/次 |

### 群组 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Facebook 群组帖子](https://dataxapi.com/zh/apis/facebook/groups/posts/list.md) | 编号 或 链接 · `GET /v1/facebook/groups/posts/list` | 内容列表 | $0.0020/次 |

### 活动 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Facebook 活动搜索](https://dataxapi.com/zh/apis/facebook/events/search.md) | 关键词 · `GET /v1/facebook/events/search` | 活动列表 | $0.0020/次 |
| [Facebook 活动详情](https://dataxapi.com/zh/apis/facebook/events/get.md) | 编号 或 链接 · `GET /v1/facebook/events/get` | 活动 | $0.0007/次 |

### Marketplace (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Facebook 市集商品详情](https://dataxapi.com/zh/apis/facebook/marketplace/products/get.md) | 商品编号 · `GET /v1/facebook/marketplace/products/get` | 市集商品 | $0.0020/次 |

## [Google 广告 API](https://dataxapi.com/zh/apis/google.md)

5 个接口 · $0.0020 起

### 广告库 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 广告详情](https://dataxapi.com/zh/apis/google/ads/get.md) | 广告编号 或 链接 · `GET /v1/google/ads/get` | 广告 | $0.0020/次 |
| [Google 广告透明度中心视频原片链接](https://dataxapi.com/zh/apis/google/ads/media/get.md) | 广告编号 或 链接 · `GET /v1/google/ads/media/get` | 广告 | $0.0030/次 |

### 广告主 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 广告主搜索](https://dataxapi.com/zh/apis/google/advertisers/search.md) | 关键词 · `GET /v1/google/advertisers/search` | 广告主列表 | $0.0020/次 |
| [Google 广告主的广告](https://dataxapi.com/zh/apis/google/advertisers/ads/list.md) | 编号 · `GET /v1/google/advertisers/ads/list` | 广告列表 | $0.0020/次 |

### 域名 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 官网域名广告查询](https://dataxapi.com/zh/apis/google/domains/ads/list.md) | 网站的域名，如 example.com · `GET /v1/google/domains/ads/list` | 广告列表 | $0.0020/次 |

## [LinkedIn API](https://dataxapi.com/zh/apis/linkedin.md)

13 个接口 · $0.0008 起

### 帖子 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [LinkedIn 帖子搜索](https://dataxapi.com/zh/apis/linkedin/posts/search.md) | 关键词 · `GET /v1/linkedin/posts/search` | 内容列表 | $0.0020/次 |
| [LinkedIn 帖子详情](https://dataxapi.com/zh/apis/linkedin/posts/get.md) | 帖子编号 或 链接 · `GET /v1/linkedin/posts/get` | 内容 | $0.0020/次 |
| [LinkedIn 视频字幕](https://dataxapi.com/zh/apis/linkedin/posts/transcript/get.md) | 帖子编号 或 链接 · `GET /v1/linkedin/posts/transcript/get` | 逐字稿 | $0.0020/次 |
| [LinkedIn 帖子评论](https://dataxapi.com/zh/apis/linkedin/posts/comments/list.md) | 链接 · `GET /v1/linkedin/posts/comments/list` | 评论列表 | $0.0050/次 |

### 用户 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [LinkedIn 个人主页](https://dataxapi.com/zh/apis/linkedin/users/get.md) | 用户名 或 链接 · `GET /v1/linkedin/users/get` | 账号 | $0.0040/次 |
| [LinkedIn 个人帖子](https://dataxapi.com/zh/apis/linkedin/users/posts/list.md) | 用户名 或 链接 · `GET /v1/linkedin/users/posts/list` | 内容列表 | $0.0080/次 |

### 公司 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [LinkedIn 公司搜索](https://dataxapi.com/zh/apis/linkedin/companies/search.md) | 关键词 · `GET /v1/linkedin/companies/search` | 账号列表 | $0.0080/次 |
| [LinkedIn 公司主页](https://dataxapi.com/zh/apis/linkedin/companies/get.md) | 用户名 或 链接 · `GET /v1/linkedin/companies/get` | 账号 | $0.0020/次 |
| [LinkedIn 公司帖子](https://dataxapi.com/zh/apis/linkedin/companies/posts/list.md) | 用户名 或 链接 · `GET /v1/linkedin/companies/posts/list` | 内容列表 | $0.0020/次 |

### 广告库 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [LinkedIn 广告库搜索](https://dataxapi.com/zh/apis/linkedin/ads/search.md) | 关键词 · `GET /v1/linkedin/ads/search` | 广告列表 | $0.0020/次 |
| [LinkedIn 广告详情](https://dataxapi.com/zh/apis/linkedin/ads/get.md) | 广告编号 或 链接 · `GET /v1/linkedin/ads/get` | 广告 | $0.0020/次 |

### 职位 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [LinkedIn 职位搜索](https://dataxapi.com/zh/apis/linkedin/jobs/search.md) | 关键词 · `GET /v1/linkedin/jobs/search` | 职位列表 | $0.0008/次 |
| [领英职位详情](https://dataxapi.com/zh/apis/linkedin/jobs/get.md) | 编号 · `GET /v1/linkedin/jobs/get` | 招聘职位 | $0.0030/次 |

## [Meta 广告库 API](https://dataxapi.com/zh/apis/meta.md)

7 个接口 · $0.0020 起

### 广告库 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Meta 广告库历史搜索](https://dataxapi.com/zh/apis/meta/ads/history/search.md) | 关键词 · `GET /v1/meta/ads/history/search` | 广告列表 | $0.0020/次 |
| [Meta 广告库搜索](https://dataxapi.com/zh/apis/meta/ads/search.md) | 关键词 · `GET /v1/meta/ads/search` | 广告列表 | $0.0020/次 |
| [Meta 广告详情](https://dataxapi.com/zh/apis/meta/ads/get.md) | 广告编号 或 链接 · `GET /v1/meta/ads/get` | 广告 | $0.0020/次 |
| [Meta 广告视频字幕](https://dataxapi.com/zh/apis/meta/ads/transcript/get.md) | 广告编号 或 链接 · `GET /v1/meta/ads/transcript/get` | 逐字稿 | $0.0020/次 |

### 广告主 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Meta 广告主搜索](https://dataxapi.com/zh/apis/meta/advertisers/search.md) | 关键词 · `GET /v1/meta/advertisers/search` | 广告主列表 | $0.0020/次 |
| [Meta 广告主历史广告](https://dataxapi.com/zh/apis/meta/advertisers/ads/history/list.md) | 编号 · `GET /v1/meta/advertisers/ads/history/list` | 广告列表 | $0.0020/次 |
| [Meta 广告主的广告](https://dataxapi.com/zh/apis/meta/advertisers/ads/list.md) | 编号 · `GET /v1/meta/advertisers/ads/list` | 广告列表 | $0.0020/次 |

## [Threads API](https://dataxapi.com/zh/apis/threads.md)

5 个接口 · $0.0020 起

### 帖子 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Threads 帖子搜索](https://dataxapi.com/zh/apis/threads/posts/search.md) | 关键词 · `GET /v1/threads/posts/search` | 内容列表 | $0.0020/次 |
| [Threads 帖子详情](https://dataxapi.com/zh/apis/threads/posts/get.md) | 帖子编号 或 链接 · `GET /v1/threads/posts/get` | 内容 | $0.0020/次 |

### 用户 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Threads 账号搜索](https://dataxapi.com/zh/apis/threads/users/search.md) | 关键词 · `GET /v1/threads/users/search` | 账号列表 | $0.0020/次 |
| [Threads 用户资料](https://dataxapi.com/zh/apis/threads/users/get.md) | 用户名 · `GET /v1/threads/users/get` | 账号 | $0.0020/次 |
| [Threads 用户帖子](https://dataxapi.com/zh/apis/threads/users/posts/list.md) | 用户名 · `GET /v1/threads/users/posts/list` | 内容列表 | $0.0020/次 |

## [Instagram API](https://dataxapi.com/zh/apis/instagram.md)

21 个接口 · $0.0011 起

### 帖子 (5)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Instagram 帖子详情](https://dataxapi.com/zh/apis/instagram/posts/get.md) | 帖子编号 或 链接 · `GET /v1/instagram/posts/get` | 内容 | $0.0020/次 |
| [Instagram 视频和图片下载地址](https://dataxapi.com/zh/apis/instagram/posts/media/get.md) | 帖子编号 或 链接 · `GET /v1/instagram/posts/media/get` | 视频和图片文件 | $0.0020/次 |
| [Instagram 视频字幕](https://dataxapi.com/zh/apis/instagram/posts/transcript/get.md) | 帖子编号 或 链接 · `GET /v1/instagram/posts/transcript/get` | 逐字稿 | $0.0020/次 |
| [Instagram 帖子评论](https://dataxapi.com/zh/apis/instagram/posts/comments/list.md) | 帖子编号 或 链接 · `GET /v1/instagram/posts/comments/list` | 评论列表 | $0.0020/次 |
| [Instagram 帖子点赞用户](https://dataxapi.com/zh/apis/instagram/posts/likers/list.md) | 帖子编号 或 链接 · `GET /v1/instagram/posts/likers/list` | 账号列表 | $0.0020/次 |

### 话题 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Instagram 话题帖子搜索（按时间）](https://dataxapi.com/zh/apis/instagram/hashtags/search.md) | 关键词 · `GET /v1/instagram/hashtags/search` | 内容列表 | $0.0025/次 |
| [Instagram 话题帖子](https://dataxapi.com/zh/apis/instagram/hashtags/posts/list.md) | 编号 · `GET /v1/instagram/hashtags/posts/list` | 内容列表 | $0.0020/次 |

### 用户 (10)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Instagram 用户搜索](https://dataxapi.com/zh/apis/instagram/users/search.md) | 关键词 · `GET /v1/instagram/users/search` | 账号列表 | $0.0040/次 |
| [Instagram 批量账号资料](https://dataxapi.com/zh/apis/instagram/users/batch/get.md) | 一次查多个编号 · `POST /v1/instagram/users/batch/get` | 账号 | $0.00115/条，每次最低 $0.0015 |
| [Instagram 用户资料](https://dataxapi.com/zh/apis/instagram/users/get.md) | 用户名 · `GET /v1/instagram/users/get` | 账号 | $0.0011/次 |
| [Instagram 账号注册时间和改名次数](https://dataxapi.com/zh/apis/instagram/users/history/get.md) | 用户名 · `GET /v1/instagram/users/history/get` | 账号注册与改名信息 | $0.0015/次 |
| [Instagram 粉丝列表](https://dataxapi.com/zh/apis/instagram/users/followers/list.md) | 用户名 · `GET /v1/instagram/users/followers/list` | 账号列表 | $0.0030/次 |
| [Instagram 关注列表](https://dataxapi.com/zh/apis/instagram/users/following/list.md) | 用户名 · `GET /v1/instagram/users/following/list` | 账号列表 | $0.0030/次 |
| [Instagram 用户帖子](https://dataxapi.com/zh/apis/instagram/users/posts/list.md) | 用户名 · `GET /v1/instagram/users/posts/list` | 内容列表 | $0.0020/次 |
| [Instagram 相似账号](https://dataxapi.com/zh/apis/instagram/users/related.md) | 用户名 · `GET /v1/instagram/users/related` | 账号列表 | $0.0030/次 |
| [Instagram 用户快拍](https://dataxapi.com/zh/apis/instagram/users/stories/list.md) | 用户名 · `GET /v1/instagram/users/stories/list` | 内容列表 | $0.0040/次 |
| [Instagram 用户被标记的帖子](https://dataxapi.com/zh/apis/instagram/users/tagged_posts/list.md) | 用户名 · `GET /v1/instagram/users/tagged_posts/list` | 内容列表 | $0.0030/次 |

### 评论 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Instagram 评论回复](https://dataxapi.com/zh/apis/instagram/comments/replies/list.md) | 评论编号 + 所属内容的编号 · `GET /v1/instagram/comments/replies/list` | 评论列表 | $0.0020/次 |

### 短视频 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Instagram Reels 搜索](https://dataxapi.com/zh/apis/instagram/reels/search.md) | 关键词 · `GET /v1/instagram/reels/search` | 内容列表 | $0.0020/次 |

### 地点 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Instagram 地点详情](https://dataxapi.com/zh/apis/instagram/locations/get.md) | 编号 或 链接 · `GET /v1/instagram/locations/get` | 话题 | $0.0020/次 |
| [Instagram 地点下的帖子](https://dataxapi.com/zh/apis/instagram/locations/posts/list.md) | 编号 或 链接 · `GET /v1/instagram/locations/posts/list` | 内容列表 | $0.0020/次 |

## [TikTok API](https://dataxapi.com/zh/apis/tiktok.md)

39 个接口 · $0.0010 起

### 视频 (6)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [TikTok 视频搜索](https://dataxapi.com/zh/apis/tiktok/videos/search.md) | 关键词 · `GET /v1/tiktok/videos/search` | 内容列表 | $0.0020/次 |
| [TikTok 视频详情](https://dataxapi.com/zh/apis/tiktok/videos/get.md) | 视频编号 或 链接 · `GET /v1/tiktok/videos/get` | 内容 | $0.0020/次 |
| [TikTok 无水印视频下载地址](https://dataxapi.com/zh/apis/tiktok/videos/media/get.md) | 视频编号 或 链接 · `GET /v1/tiktok/videos/media/get` | 视频和图片文件 | $0.0020/次 |
| [TikTok 视频字幕](https://dataxapi.com/zh/apis/tiktok/videos/transcript/get.md) | 视频编号 或 链接 · `GET /v1/tiktok/videos/transcript/get` | 逐字稿 | $0.0020/次 |
| [TikTok 视频评论](https://dataxapi.com/zh/apis/tiktok/videos/comments/list.md) | 视频编号 或 链接 · `GET /v1/tiktok/videos/comments/list` | 评论列表 | $0.0020/次 |
| [TikTok 推荐流视频](https://dataxapi.com/zh/apis/tiktok/videos/trending.md) | 无需参数 · `GET /v1/tiktok/videos/trending` | 内容列表 | $0.0015/次 |

### 话题 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [TikTok 话题作品](https://dataxapi.com/zh/apis/tiktok/hashtags/videos/list.md) | 编号 · `GET /v1/tiktok/hashtags/videos/list` | 内容列表 | $0.0020/次 |

### 用户 (7)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [TikTok 用户搜索](https://dataxapi.com/zh/apis/tiktok/users/search.md) | 关键词 · `GET /v1/tiktok/users/search` | 账号列表 | $0.0020/次 |
| [TikTok 用户资料](https://dataxapi.com/zh/apis/tiktok/users/get.md) | 用户编号 或 用户名 · `GET /v1/tiktok/users/get` | 账号 | $0.0020/次 |
| [TikTok 账号所属地区](https://dataxapi.com/zh/apis/tiktok/users/region/get.md) | 用户名 · `GET /v1/tiktok/users/region/get` | 账号地区 | $0.0025/次 |
| [TikTok 达人粉丝国家分布](https://dataxapi.com/zh/apis/tiktok/users/audience/metrics.md) | 用户名 · `GET /v1/tiktok/users/audience/metrics` | 受众国家分布 | $0.0350/次 |
| [TikTok 用户粉丝列表](https://dataxapi.com/zh/apis/tiktok/users/followers/list.md) | 用户名 · `GET /v1/tiktok/users/followers/list` | 账号列表 | $0.0020/次 |
| [TikTok 用户关注列表](https://dataxapi.com/zh/apis/tiktok/users/following/list.md) | 用户名 · `GET /v1/tiktok/users/following/list` | 账号列表 | $0.0020/次 |
| [TikTok 用户作品](https://dataxapi.com/zh/apis/tiktok/users/videos/list.md) | 用户名 · `GET /v1/tiktok/users/videos/list` | 内容列表 | $0.0020/次 |

### 评论 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [TikTok 评论回复](https://dataxapi.com/zh/apis/tiktok/comments/replies/list.md) | 评论编号 + 所属内容的编号 · `GET /v1/tiktok/comments/replies/list` | 评论列表 | $0.0020/次 |

### 热榜 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [TikTok 话题榜历史快照](https://dataxapi.com/zh/apis/tiktok/trends/history/list.md) | 无需参数 · `GET /v1/tiktok/trends/history/list` | 话题榜快照列表 | $0.0020/次 |
| [TikTok 热门话题标签](https://dataxapi.com/zh/apis/tiktok/trends/list.md) | 无需参数 · `GET /v1/tiktok/trends/list` | 热点列表 | $0.0020/次 |

### 广告库 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [TikTok 广告库按国家搜索](https://dataxapi.com/zh/apis/tiktok/ads/region/search.md) | 国家或地区代码 · `GET /v1/tiktok/ads/region/search` | 广告列表 | $0.0020/次 |
| [TikTok 广告库搜索](https://dataxapi.com/zh/apis/tiktok/ads/search.md) | 关键词 · `GET /v1/tiktok/ads/search` | 广告列表 | $0.0020/次 |
| [TikTok 广告库广告详情](https://dataxapi.com/zh/apis/tiktok/ads/get.md) | 广告编号 或 链接 · `GET /v1/tiktok/ads/get` | 广告 | $0.0020/次 |

### 音乐 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [TikTok 音乐详情](https://dataxapi.com/zh/apis/tiktok/music/get.md) | 编号 或 链接 · `GET /v1/tiktok/music/get` | 音乐 | $0.0010/次 |
| [TikTok 音乐下的视频](https://dataxapi.com/zh/apis/tiktok/music/videos/list.md) | 编号 或 链接 · `GET /v1/tiktok/music/videos/list` | 内容列表 | $0.0010/次 |

### [创意中心](https://dataxapi.com/zh/apis/tiktok/creative_center.md) (6)

TikTok 创意中心的热门广告（Top Ads）：搜索榜单上投放中的广告，读单条广告的详情和表现。

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [TikTok 创意中心热门广告搜索](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/search.md) | 关键词 · `GET /v1/tiktok/creative_center/ads/search` | 广告列表 | $0.0020/次 |
| [TikTok 热门广告搜索（关键词与投放国家）](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/search.md) | 关键词 + 国家或地区代码 · `GET /v1/tiktok/creative_center/ads/top/search` | 广告列表 | $0.12/次 |
| [TikTok 创意中心热门广告详情](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/get.md) | 编号 · `GET /v1/tiktok/creative_center/ads/get` | 广告 | $0.0020/次 |
| [TikTok 创意中心热门广告素材详情](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/get.md) | 编号 · `GET /v1/tiktok/creative_center/ads/top/get` | 广告 | $0.0020/次 |
| [TikTok 创意中心热门广告逐秒表现](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/metrics.md) | 编号 · `GET /v1/tiktok/creative_center/ads/metrics` | 广告逐秒分析 | $0.0020/次 |
| [TikTok 创意中心按国家查热门广告](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/list.md) | 国家或地区代码 · `GET /v1/tiktok/creative_center/ads/top/list` | 广告列表 | $0.0700/次 |

### [商城](https://dataxapi.com/zh/apis/tiktok/shop.md) (11)

TikTok Shop 的公开商品数据：商品搜索、商品详情、买家评价和店铺在售商品。

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search.md) | 关键词 · `GET /v1/tiktok/shop/products/search` | 商品列表 | $0.0020/次 |
| [TikTok Shop 达人带货数据](https://dataxapi.com/zh/apis/tiktok/shop/creators/get.md) | 用户名 · `GET /v1/tiktok/shop/creators/get` | 带货达人 | $0.0015/次 |
| [TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get.md) | 商品编号 · `GET /v1/tiktok/shop/products/get` | 商品 | $0.0020/次 |
| [TikTok Shop 类目列表](https://dataxapi.com/zh/apis/tiktok/shop/categories/list.md) | 国家或地区代码 · `GET /v1/tiktok/shop/categories/list` | 商品类目列表 | $0.0020/次 |
| [TikTok Shop 类目商品](https://dataxapi.com/zh/apis/tiktok/shop/categories/products/list.md) | 国家或地区代码 + 商品类目编号 · `GET /v1/tiktok/shop/categories/products/list` | 商品列表 | $0.0020/次 |
| [TikTok Shop 达人橱窗商品](https://dataxapi.com/zh/apis/tiktok/shop/creators/products/list.md) | 用户名 · `GET /v1/tiktok/shop/creators/products/list` | 商品列表 | $0.0025/次 |
| [TikTok Shop 搜索联想词](https://dataxapi.com/zh/apis/tiktok/shop/keywords/related.md) | 关键词 · `GET /v1/tiktok/shop/keywords/related` | 购物搜索词列表 | $0.0020/次 |
| [TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list.md) | 商品编号 · `GET /v1/tiktok/shop/products/reviews/list` | 评价列表 | $0.0020/次 |
| [TikTok Shop 商品规格价格](https://dataxapi.com/zh/apis/tiktok/shop/products/skus/list.md) | 商品编号 · `GET /v1/tiktok/shop/products/skus/list` | 商品规格价格列表 | $0.0020/次 |
| [TikTok Shop 热销榜](https://dataxapi.com/zh/apis/tiktok/shop/products/trending.md) | 国家或地区代码 · `GET /v1/tiktok/shop/products/trending` | 商品列表 | $0.0020/次 |
| [TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list.md) | 店铺编号 · `GET /v1/tiktok/shop/sellers/products/list` | 商品列表 | $0.0020/次 |

## [微博 API](https://dataxapi.com/zh/apis/weibo.md)

19 个接口 · $0.0020 起

### 帖子 (8)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微博实时搜索](https://dataxapi.com/zh/apis/weibo/posts/search.md) | 关键词 · `GET /v1/weibo/posts/search` | 内容列表 | $0.0020/次 |
| [微博按时间搜索](https://dataxapi.com/zh/apis/weibo/posts/timerange/search.md) | 关键词 + 发布时间不早于 + 发布时间不晚于 · `GET /v1/weibo/posts/timerange/search` | 内容列表 | $0.0300/次 |
| [微博详情](https://dataxapi.com/zh/apis/weibo/posts/get.md) | 帖子编号 或 链接 · `GET /v1/weibo/posts/get` | 内容 | $0.0020/次 |
| [微博视频和图片下载地址](https://dataxapi.com/zh/apis/weibo/posts/media/get.md) | 帖子编号 或 链接 · `GET /v1/weibo/posts/media/get` | 视频和图片文件 | $0.0020/次 |
| [微博视频转文字（文案提取、逐字稿）](https://dataxapi.com/zh/apis/weibo/posts/transcript/get.md) | 帖子编号 或 链接 · `GET /v1/weibo/posts/transcript/get` | 逐字稿 | $0.0020 / 次 + 识别 $0.0038 / 分钟 |
| [微博评论](https://dataxapi.com/zh/apis/weibo/posts/comments/list.md) | 帖子编号 或 链接 · `GET /v1/weibo/posts/comments/list` | 评论列表 | $0.0020/次 |
| [微博点赞用户](https://dataxapi.com/zh/apis/weibo/posts/likers/list.md) | 帖子编号 或 链接 · `GET /v1/weibo/posts/likers/list` | 账号列表 | $0.0020/次 |
| [微博转发列表](https://dataxapi.com/zh/apis/weibo/posts/reposts/list.md) | 帖子编号 或 链接 · `GET /v1/weibo/posts/reposts/list` | 内容列表 | $0.0020/次 |

### 话题 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微博话题搜索](https://dataxapi.com/zh/apis/weibo/topics/search.md) | 关键词 · `GET /v1/weibo/topics/search` | 话题列表 | $0.0020/次 |

### 用户 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微博用户搜索](https://dataxapi.com/zh/apis/weibo/users/search.md) | 关键词 · `GET /v1/weibo/users/search` | 账号列表 | $0.0020/次 |
| [微博用户资料](https://dataxapi.com/zh/apis/weibo/users/get.md) | 用户编号 · `GET /v1/weibo/users/get` | 账号 | $0.0020/次 |
| [微博用户粉丝列表](https://dataxapi.com/zh/apis/weibo/users/followers/list.md) | 用户编号 · `GET /v1/weibo/users/followers/list` | 账号列表 | $0.0020/次 |
| [微博用户微博](https://dataxapi.com/zh/apis/weibo/users/posts/list.md) | 用户编号 · `GET /v1/weibo/users/posts/list` | 内容列表 | $0.0020/次 |

### 评论 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微博评论回复](https://dataxapi.com/zh/apis/weibo/comments/replies/list.md) | 评论编号 · `GET /v1/weibo/comments/replies/list` | 评论列表 | $0.0020/次 |

### 热榜 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微博每日热搜明细](https://dataxapi.com/zh/apis/weibo/trends/daily/list.md) | 哪一天，写成 2026-12-24 · `GET /v1/weibo/trends/daily/list` | 热搜日榜条目列表 | $0.0040/次 |
| [微博热搜榜](https://dataxapi.com/zh/apis/weibo/trends/list.md) | 无需参数 · `GET /v1/weibo/trends/list` | 热点列表 | $0.0020/次 |
| [微博热搜历史快照](https://dataxapi.com/zh/apis/weibo/trends/snapshot/list.md) | 含时区的指定时刻 · `GET /v1/weibo/trends/snapshot/list` | 热搜快照列表 | $0.0030/次 |

### 智能搜索 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微博智搜回答与视频](https://dataxapi.com/zh/apis/weibo/ai_search/get.md) | 问题 · `POST /v1/weibo/ai_search/get` | AI 回答与来源 | $0.02292/次 |

### 备用版 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微博热搜榜（备用版）](https://dataxapi.com/zh/apis/weibo/backup/trends/list.md) | 无需参数 · `GET /v1/weibo/backup/trends/list` | 热点列表 | $0.0300/次 |

## [YouTube API](https://dataxapi.com/zh/apis/youtube.md)

13 个接口 · $0.0010 起

### 视频 (6)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [YouTube 视频搜索](https://dataxapi.com/zh/apis/youtube/videos/search.md) | 关键词 · `GET /v1/youtube/videos/search` | 内容列表 | $0.0010/次 |
| [YouTube 视频详情](https://dataxapi.com/zh/apis/youtube/videos/get.md) | 视频编号 或 链接 · `GET /v1/youtube/videos/get` | 内容 | $0.0010/次 |
| [YouTube 视频音频文件地址](https://dataxapi.com/zh/apis/youtube/videos/media/get.md) | 视频编号 · `GET /v1/youtube/videos/media/get` | 视频和图片文件 | $0.0015/次 |
| [YouTube 视频字幕](https://dataxapi.com/zh/apis/youtube/videos/transcript/get.md) | 视频编号 或 链接 · `GET /v1/youtube/videos/transcript/get` | 逐字稿 | $0.0020/次 |
| [YouTube 视频评论](https://dataxapi.com/zh/apis/youtube/videos/comments/list.md) | 视频编号 或 链接 · `GET /v1/youtube/videos/comments/list` | 评论列表 | $0.0020/次 |
| [YouTube 视频回看热度曲线](https://dataxapi.com/zh/apis/youtube/videos/replays/list.md) | 视频编号 · `GET /v1/youtube/videos/replays/list` | 回看区间列表 | $0.0030/次 |

### 帖子 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [YouTube 帖子详情](https://dataxapi.com/zh/apis/youtube/posts/get.md) | 帖子编号 或 链接 · `GET /v1/youtube/posts/get` | 内容 | $0.0020/次 |

### 频道 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [YouTube 频道搜索](https://dataxapi.com/zh/apis/youtube/channels/search.md) | 关键词 · `GET /v1/youtube/channels/search` | 账号列表 | $0.0020/次 |
| [YouTube 频道资料](https://dataxapi.com/zh/apis/youtube/channels/get.md) | 频道编号 或 用户名 · `GET /v1/youtube/channels/get` | 账号 | $0.0010/次 |
| [YouTube 频道帖子](https://dataxapi.com/zh/apis/youtube/channels/posts/list.md) | 频道编号 或 用户名 · `GET /v1/youtube/channels/posts/list` | 内容列表 | $0.0020/次 |
| [YouTube 频道视频](https://dataxapi.com/zh/apis/youtube/channels/videos/list.md) | 频道编号 或 用户名 · `GET /v1/youtube/channels/videos/list` | 内容列表 | $0.0020/次 |

### 评论 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [YouTube 评论回复](https://dataxapi.com/zh/apis/youtube/comments/replies/list.md) | 评论编号 · `GET /v1/youtube/comments/replies/list` | 评论列表 | $0.0020/次 |

### 短视频 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [YouTube Shorts 搜索](https://dataxapi.com/zh/apis/youtube/shorts/search.md) | 关键词 · `GET /v1/youtube/shorts/search` | 内容列表 | $0.0020/次 |

## [微信视频号 API](https://dataxapi.com/zh/apis/wechat_channels.md)

17 个接口 · $0.0150 起

### 视频 (7)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信搜一搜视频号视频搜索](https://dataxapi.com/zh/apis/wechat_channels/videos/search.md) | 关键词 · `GET /v1/wechat_channels/videos/search` | 内容列表 | $0.0200/次 |
| [微信视频号作品详情](https://dataxapi.com/zh/apis/wechat_channels/videos/get.md) | 视频编号 或 链接 · `GET /v1/wechat_channels/videos/get` | 内容 | $0.0200/次 |
| [视频号视频下载（文件地址和解密）](https://dataxapi.com/zh/apis/wechat_channels/videos/media/get.md) | 视频编号 或 链接 · `GET /v1/wechat_channels/videos/media/get` | 视频和图片文件 | $0.0200/次 |
| [微信视频号作品分享链接](https://dataxapi.com/zh/apis/wechat_channels/videos/share_link/get.md) | 视频编号 · `GET /v1/wechat_channels/videos/share_link/get` | 视频号分享链接 | $0.0200/次 |
| [视频号视频转文字（逐字稿）](https://dataxapi.com/zh/apis/wechat_channels/videos/transcript/get.md) | 视频编号 或 链接 · `GET /v1/wechat_channels/videos/transcript/get` | 逐字稿 | $0.0200 / 次 + 识别 $0.0038 / 分钟 |
| [微信视频号作品评论](https://dataxapi.com/zh/apis/wechat_channels/videos/comments/list.md) | 视频编号 · `GET /v1/wechat_channels/videos/comments/list` | 评论列表 | $0.0200/次 |
| [微信视频号作品互动数据](https://dataxapi.com/zh/apis/wechat_channels/videos/metrics.md) | 视频编号 · `GET /v1/wechat_channels/videos/metrics` | 内容 | $0.0150/次 |

### 用户 (5)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信视频号账号搜索](https://dataxapi.com/zh/apis/wechat_channels/users/search.md) | 关键词 · `GET /v1/wechat_channels/users/search` | 账号列表 | $0.0600/次 |
| [微信视频号账号资料](https://dataxapi.com/zh/apis/wechat_channels/users/get.md) | 用户编号 · `GET /v1/wechat_channels/users/get` | 账号 | $0.0200/次 |
| [微信视频号账号的合集](https://dataxapi.com/zh/apis/wechat_channels/users/collections/list.md) | 用户编号 · `GET /v1/wechat_channels/users/collections/list` | 视频号合集列表 | $0.0200/次 |
| [微信视频号直播回放](https://dataxapi.com/zh/apis/wechat_channels/users/live_replays/list.md) | 用户编号 · `GET /v1/wechat_channels/users/live_replays/list` | 内容列表 | $0.0200/次 |
| [微信视频号用户作品](https://dataxapi.com/zh/apis/wechat_channels/users/videos/list.md) | 用户编号 · `GET /v1/wechat_channels/users/videos/list` | 内容列表 | $0.0200/次 |

### 合集 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信视频号合集里的视频](https://dataxapi.com/zh/apis/wechat_channels/collections/videos/list.md) | 编号 · `GET /v1/wechat_channels/collections/videos/list` | 内容列表 | $0.0200/次 |

### 评论 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信视频号评论回复](https://dataxapi.com/zh/apis/wechat_channels/comments/replies/list.md) | 评论编号 + 所属内容的编号 · `GET /v1/wechat_channels/comments/replies/list` | 评论列表 | $0.0150/次 |

### 备用版 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信搜一搜视频号视频搜索（备用版）](https://dataxapi.com/zh/apis/wechat_channels/backup/videos/search.md) | 关键词 · `GET /v1/wechat_channels/backup/videos/search` | 内容列表 | $0.1/次 |
| [微信视频号账号资料（备用版）](https://dataxapi.com/zh/apis/wechat_channels/backup/users/get.md) | 编号 · `GET /v1/wechat_channels/backup/users/get` | 账号 | $0.0300/次 |
| [微信视频号用户作品（备用版）](https://dataxapi.com/zh/apis/wechat_channels/backup/users/videos/list.md) | 编号 · `GET /v1/wechat_channels/backup/users/videos/list` | 内容列表 | $0.0600/次 |

## [微信搜一搜 API](https://dataxapi.com/zh/apis/wechat.md)

7 个接口 · $0.0200 起

### 帖子 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信搜一搜综合搜索](https://dataxapi.com/zh/apis/wechat/posts/search.md) | 关键词 · `GET /v1/wechat/posts/search` | 内容列表 | $0.0200/次 |

### 公众号 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信公众号实时查找](https://dataxapi.com/zh/apis/wechat/accounts/search.md) | 关键词 · `GET /v1/wechat/accounts/search` | 账号列表 | $0.0200/次 |

### 关键词 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信搜一搜推荐词](https://dataxapi.com/zh/apis/wechat/keywords/related.md) | 要查的关键词 · `GET /v1/wechat/keywords/related` | 关联词列表 | $0.1/次 |

### 微信指数 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信指数](https://dataxapi.com/zh/apis/wechat/index/keywords/history.md) | 要查的关键词 · `GET /v1/wechat/index/keywords/history` | 关键词指数历史列表 | $0.1/次 |

### 小程序 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信小程序搜索](https://dataxapi.com/zh/apis/wechat/miniprograms/search.md) | 关键词 · `GET /v1/wechat/miniprograms/search` | 小程序列表 | $0.1/次 |

### 智能搜索 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信搜一搜 AI 回答（测试中）](https://dataxapi.com/zh/apis/wechat/ai_search/get.md) | 问题 · `POST /v1/wechat/ai_search/get` | AI 回答与来源 | $0.25356/次 |

### 备用版 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信搜一搜综合搜索（备用版）](https://dataxapi.com/zh/apis/wechat/backup/posts/search.md) | 关键词 · `GET /v1/wechat/backup/posts/search` | 内容列表 | $0.1/次 |

## [Reddit API](https://dataxapi.com/zh/apis/reddit.md)

13 个接口 · $0.0008 起

### 帖子 (5)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Reddit 帖子搜索](https://dataxapi.com/zh/apis/reddit/posts/search.md) | 关键词 · `GET /v1/reddit/posts/search` | 内容列表 | $0.0020/次 |
| [Reddit 帖子详情](https://dataxapi.com/zh/apis/reddit/posts/get.md) | 帖子编号 或 链接 · `GET /v1/reddit/posts/get` | 内容 | $0.0020/次 |
| [Reddit 视频字幕](https://dataxapi.com/zh/apis/reddit/posts/transcript/get.md) | 帖子编号 或 链接 · `GET /v1/reddit/posts/transcript/get` | 逐字稿 | $0.0020/次 |
| [Reddit 帖子评论](https://dataxapi.com/zh/apis/reddit/posts/comments/list.md) | 帖子编号 或 链接 · `GET /v1/reddit/posts/comments/list` | 评论列表 | $0.0020/次 |
| [Reddit 热门帖子](https://dataxapi.com/zh/apis/reddit/posts/trending.md) | 无需参数 · `GET /v1/reddit/posts/trending` | 内容列表 | $0.0020/次 |

### 用户 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Reddit 用户资料](https://dataxapi.com/zh/apis/reddit/users/get.md) | 用户名 · `GET /v1/reddit/users/get` | 账号 | $0.0020/次 |
| [Reddit 用户评论](https://dataxapi.com/zh/apis/reddit/users/comments/list.md) | 用户名 · `GET /v1/reddit/users/comments/list` | 评论列表 | $0.0020/次 |
| [Reddit 用户帖子](https://dataxapi.com/zh/apis/reddit/users/posts/list.md) | 用户名 · `GET /v1/reddit/users/posts/list` | 内容列表 | $0.0020/次 |
| [Reddit 用户活跃社区](https://dataxapi.com/zh/apis/reddit/users/subreddits/list.md) | 用户名 · `GET /v1/reddit/users/subreddits/list` | 社区列表 | $0.0020/次 |

### 社区 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Reddit 社区内搜索](https://dataxapi.com/zh/apis/reddit/subreddits/posts/search.md) | 编号 + 关键词 · `GET /v1/reddit/subreddits/posts/search` | 内容列表 | $0.0008/次 |
| [Reddit 社区资料](https://dataxapi.com/zh/apis/reddit/subreddits/get.md) | 编号 · `GET /v1/reddit/subreddits/get` | 社区 | $0.0020/次 |
| [Reddit 社区帖子](https://dataxapi.com/zh/apis/reddit/subreddits/posts/list.md) | 编号 · `GET /v1/reddit/subreddits/posts/list` | 内容列表 | $0.0020/次 |

### 热榜 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Reddit 趋势搜索词](https://dataxapi.com/zh/apis/reddit/trends/list.md) | 无需参数 · `GET /v1/reddit/trends/list` | 热点列表 | $0.0020/次 |

## [知乎 API](https://dataxapi.com/zh/apis/zhihu.md)

19 个接口 · $0.0020 起

### 帖子 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [知乎内容搜索](https://dataxapi.com/zh/apis/zhihu/posts/search.md) | 关键词 · `GET /v1/zhihu/posts/search` | 内容列表 | $0.0020/次 |

### 文章 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [知乎文章详情](https://dataxapi.com/zh/apis/zhihu/articles/get.md) | 编号 或 链接 · `GET /v1/zhihu/articles/get` | 内容 | $0.0020/次 |

### 想法 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [知乎想法详情](https://dataxapi.com/zh/apis/zhihu/pins/get.md) | 编号 或 链接 · `GET /v1/zhihu/pins/get` | 内容 | $0.0020/次 |

### 问题 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [知乎问题详情](https://dataxapi.com/zh/apis/zhihu/questions/get.md) | 编号 或 链接 · `GET /v1/zhihu/questions/get` | 内容 | $0.0020/次 |
| [知乎问题回答](https://dataxapi.com/zh/apis/zhihu/questions/answers/list.md) | 编号 或 链接 · `GET /v1/zhihu/questions/answers/list` | 内容列表 | $0.0020/次 |

### 回答 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [知乎回答详情](https://dataxapi.com/zh/apis/zhihu/answers/get.md) | 编号 或 链接 · `GET /v1/zhihu/answers/get` | 内容 | $0.0020/次 |
| [知乎回答评论](https://dataxapi.com/zh/apis/zhihu/answers/comments/list.md) | 编号 · `GET /v1/zhihu/answers/comments/list` | 评论列表 | $0.0020/次 |

### 话题 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [知乎话题搜索](https://dataxapi.com/zh/apis/zhihu/topics/search.md) | 关键词 · `GET /v1/zhihu/topics/search` | 话题列表 | $0.0020/次 |

### 用户 (6)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [知乎用户搜索](https://dataxapi.com/zh/apis/zhihu/users/search.md) | 关键词 · `GET /v1/zhihu/users/search` | 账号列表 | $0.0020/次 |
| [知乎用户资料](https://dataxapi.com/zh/apis/zhihu/users/get.md) | 用户名 · `GET /v1/zhihu/users/get` | 账号 | $0.0020/次 |
| [知乎用户回答](https://dataxapi.com/zh/apis/zhihu/users/answers/list.md) | 用户名 · `GET /v1/zhihu/users/answers/list` | 内容列表 | $0.0020/次 |
| [知乎用户文章](https://dataxapi.com/zh/apis/zhihu/users/articles/list.md) | 用户名 · `GET /v1/zhihu/users/articles/list` | 内容列表 | $0.0020/次 |
| [知乎用户粉丝列表](https://dataxapi.com/zh/apis/zhihu/users/followers/list.md) | 用户名 · `GET /v1/zhihu/users/followers/list` | 账号列表 | $0.0020/次 |
| [知乎用户想法](https://dataxapi.com/zh/apis/zhihu/users/pins/list.md) | 用户名 · `GET /v1/zhihu/users/pins/list` | 内容列表 | $0.0020/次 |

### 专栏 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [知乎专栏文章列表](https://dataxapi.com/zh/apis/zhihu/columns/articles/list.md) | 编号 · `GET /v1/zhihu/columns/articles/list` | 内容列表 | $0.0020/次 |

### 评论 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [知乎评论回复](https://dataxapi.com/zh/apis/zhihu/comments/replies/list.md) | 评论编号 · `GET /v1/zhihu/comments/replies/list` | 评论列表 | $0.0020/次 |

### 热榜 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [知乎热榜](https://dataxapi.com/zh/apis/zhihu/trends/list.md) | 无需参数 · `GET /v1/zhihu/trends/list` | 热点列表 | $0.0020/次 |

### 关键词 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [知乎搜索框联想词](https://dataxapi.com/zh/apis/zhihu/keywords/related.md) | 要查的关键词 · `GET /v1/zhihu/keywords/related` | 关联词列表 | $0.0020/次 |

### Zhida (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [知乎直答回答与引文](https://dataxapi.com/zh/apis/zhihu/zhida/get.md) | 问题 · `POST /v1/zhihu/zhida/get` | AI 回答与来源 | $0.00918/次 |

## [Pinterest API](https://dataxapi.com/zh/apis/pinterest.md)

2 个接口 · $0.0020 起

### 图钉 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Pinterest 图钉搜索](https://dataxapi.com/zh/apis/pinterest/pins/search.md) | 关键词 · `GET /v1/pinterest/pins/search` | 内容列表 | $0.0020/次 |
| [Pinterest 图钉详情](https://dataxapi.com/zh/apis/pinterest/pins/get.md) | 编号 或 链接 · `GET /v1/pinterest/pins/get` | 内容 | $0.0020/次 |

## Google 地图 API

5 个接口 · $0.0012 起

### 地点 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 地图周边搜索](https://dataxapi.com/zh/apis/google_maps/places/nearby/search.md) | 关键词 + 地图上的一个点：纬度和经度，十进制度数，用英文逗号隔开 · `GET /v1/google_maps/places/nearby/search` | 地点列表 | $0.0020/次 |
| [Google 地图地点搜索](https://dataxapi.com/zh/apis/google_maps/places/search.md) | 关键词 + 所在地，照平台的原话写 · `GET /v1/google_maps/places/search` | 地点列表 | $0.0020/次 |
| [Google 地图地点详情](https://dataxapi.com/zh/apis/google_maps/places/get.md) | 关键词 · `GET /v1/google_maps/places/get` | 地点 | $0.0020/次 |
| [Google 地图地点评价](https://dataxapi.com/zh/apis/google_maps/places/reviews/list.md) | 编号 · `GET /v1/google_maps/places/reviews/list` | 地点评价列表 | $0.0012/次 |

### 联系方式 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 地图商家联系方式](https://dataxapi.com/zh/apis/google_maps/contacts/search.md) | 关键词 + 所在地，照平台的原话写 · `GET /v1/google_maps/contacts/search` | 商家联系方式列表 | $0.0050/次 |

## [百度贴吧 API](https://dataxapi.com/zh/apis/tieba.md)

1 个接口 · $0.0210 起

### 帖子 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [百度贴吧帖子搜索](https://dataxapi.com/zh/apis/tieba/posts/search.md) | 关键词 · `GET /v1/tieba/posts/search` | 内容列表 | $0.0210/次 |

## 今日头条 API

7 个接口 · $0.0020 起

### 帖子 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [今日头条内容搜索](https://dataxapi.com/zh/apis/toutiao/posts/search.md) | 关键词 · `GET /v1/toutiao/posts/search` | 内容列表 | $0.0300/次 |
| [今日头条内容详情](https://dataxapi.com/zh/apis/toutiao/posts/get.md) | 帖子编号 · `GET /v1/toutiao/posts/get` | 内容 | $0.0300/次 |
| [今日头条评论](https://dataxapi.com/zh/apis/toutiao/posts/comments/list.md) | 帖子编号 · `GET /v1/toutiao/posts/comments/list` | 评论列表 | $0.0020/次 |

### 用户 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [今日头条账号资料](https://dataxapi.com/zh/apis/toutiao/users/get.md) | 用户编号 · `GET /v1/toutiao/users/get` | 账号 | $0.0300/次 |
| [今日头条账号作品](https://dataxapi.com/zh/apis/toutiao/users/posts/list.md) | 用户编号 · `GET /v1/toutiao/users/posts/list` | 内容列表 | $0.0300/次 |

### 评论 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [今日头条评论回复](https://dataxapi.com/zh/apis/toutiao/comments/replies/list.md) | 评论编号 · `GET /v1/toutiao/comments/replies/list` | 评论列表 | $0.0300/次 |

### 热榜 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [今日头条热榜](https://dataxapi.com/zh/apis/toutiao/trends/list.md) | 无需参数 · `GET /v1/toutiao/trends/list` | 热点列表 | $0.0300/次 |

## 阿里巴巴国际站 API

2 个接口 · $0.0020 起

### 商品 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [阿里巴巴国际站商品搜索](https://dataxapi.com/zh/apis/alibaba/products/search.md) | 关键词 · `GET /v1/alibaba/products/search` | 商品列表 | $0.0020/次 |
| [阿里巴巴国际站商品详情](https://dataxapi.com/zh/apis/alibaba/products/get.md) | 商品编号 或 链接 · `GET /v1/alibaba/products/get` | 国际站货品报价 | $0.0020/次 |

## [1688 API](https://dataxapi.com/zh/apis/alibaba_1688.md)

7 个接口 · $0.0020 起

### 商品 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [1688 以图搜货](https://dataxapi.com/zh/apis/alibaba_1688/products/image/search.md) | 图片链接 · `POST /v1/alibaba_1688/products/image/search` | 商品列表 | $0.0150/次 |
| [1688 货源搜索](https://dataxapi.com/zh/apis/alibaba_1688/products/search.md) | 关键词 · `GET /v1/alibaba_1688/products/search` | 商品列表 | $0.0020/次 |
| [1688 商品详情](https://dataxapi.com/zh/apis/alibaba_1688/products/get.md) | 商品编号 或 链接 · `GET /v1/alibaba_1688/products/get` | 商品 | $0.0050/次 |
| [1688 商品评价](https://dataxapi.com/zh/apis/alibaba_1688/products/reviews/list.md) | 商品编号 或 链接 · `GET /v1/alibaba_1688/products/reviews/list` | 评价列表 | $0.0150/次 |

### Factories (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [1688 源头工厂搜索](https://dataxapi.com/zh/apis/alibaba_1688/factories/search.md) | 关键词 · `GET /v1/alibaba_1688/factories/search` | 源头工厂列表 | $0.0200/次 |
| [1688 工厂资质档案](https://dataxapi.com/zh/apis/alibaba_1688/factories/get.md) | 编号 · `GET /v1/alibaba_1688/factories/get` | 工厂资质 | $0.0030/次 |
| [1688 工厂在售商品](https://dataxapi.com/zh/apis/alibaba_1688/factories/products/list.md) | 商品编号 · `GET /v1/alibaba_1688/factories/products/list` | 工厂在售商品列表 | $0.0150/次 |

## [速卖通 API](https://dataxapi.com/zh/apis/aliexpress.md)

3 个接口 · $0.0020 起

### 商品 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [速卖通商品搜索](https://dataxapi.com/zh/apis/aliexpress/products/search.md) | 关键词 · `GET /v1/aliexpress/products/search` | 商品列表 | $0.0020/次 |
| [速卖通商品详情](https://dataxapi.com/zh/apis/aliexpress/products/get.md) | 商品编号 · `GET /v1/aliexpress/products/get` | 商品 | $0.0030/次 |
| [速卖通商品评价](https://dataxapi.com/zh/apis/aliexpress/products/reviews/list.md) | 商品编号 · `GET /v1/aliexpress/products/reviews/list` | 评价列表 | $0.0030/次 |

## [亚马逊 API](https://dataxapi.com/zh/apis/amazon.md)

8 个接口 · $0.0003 起

### 商品 (6)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [亚马逊商品搜索](https://dataxapi.com/zh/apis/amazon/products/search.md) | 关键词 · `GET /v1/amazon/products/search` | 商品列表 | $0.0003/次 |
| [亚马逊商品详情](https://dataxapi.com/zh/apis/amazon/products/get.md) | 商品编号 · `GET /v1/amazon/products/get` | 商品 | $0.0030/次 |
| [亚马逊库存查询](https://dataxapi.com/zh/apis/amazon/products/stock/get.md) | 商品编号 · `GET /v1/amazon/products/stock/get` | 库存读数 | $0.0150/次 |
| [亚马逊跟卖报价](https://dataxapi.com/zh/apis/amazon/products/offers/list.md) | 商品编号 · `GET /v1/amazon/products/offers/list` | 卖家报价列表 | $0.0020/次 |
| [亚马逊商品评价](https://dataxapi.com/zh/apis/amazon/products/reviews/list.md) | 商品编号 · `GET /v1/amazon/products/reviews/list` | 评价列表 | $0.0030/次 |
| [亚马逊热销榜（Best Sellers）](https://dataxapi.com/zh/apis/amazon/products/trending.md) | 关键词 · `GET /v1/amazon/products/trending` | 商品列表 | $0.0030/次 |

### 购物助手 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [亚马逊 AI 购物助手回答](https://dataxapi.com/zh/apis/amazon/assistant/get.md) | 问题 · `POST /v1/amazon/assistant/get` | AI 回答与来源 | $0.01356/次 |

### 增强搜索 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [亚马逊搜索结果（含广告位和排名）](https://dataxapi.com/zh/apis/amazon/enhanced/products/search.md) | 关键词 · `GET /v1/amazon/enhanced/products/search` | 含推广位的商品列表 | $0.00594/次 |

## [eBay API](https://dataxapi.com/zh/apis/ebay.md)

2 个接口 · $0.0003 起

### 商品 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [eBay 在售商品搜索](https://dataxapi.com/zh/apis/ebay/products/search.md) | 关键词 · `GET /v1/ebay/products/search` | 商品列表 | $0.0003/次 |

### 已售记录 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [eBay 已售商品记录](https://dataxapi.com/zh/apis/ebay/sold/list.md) | 关键词 · `GET /v1/ebay/sold/list` | 商品列表 | $0.0060/次 |

## 得物 API

1 个接口 · $0.0150 起

### 商品 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [得物商品价格](https://dataxapi.com/zh/apis/dewu/products/get.md) | 商品编号 · `GET /v1/dewu/products/get` | 商品 | $0.0150/次 |

## [闲鱼 API](https://dataxapi.com/zh/apis/xianyu.md)

4 个接口 · $0.0020 起

### 关键词 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [闲鱼热搜词](https://dataxapi.com/zh/apis/xianyu/keywords/trending.md) | 无需参数 · `GET /v1/xianyu/keywords/trending` | 购物搜索词列表 | $0.0020/次 |

### 商品 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [闲鱼商品搜索](https://dataxapi.com/zh/apis/xianyu/products/search.md) | 关键词 · `GET /v1/xianyu/products/search` | 商品列表 | $0.0200/次 |
| [闲鱼商品详情](https://dataxapi.com/zh/apis/xianyu/products/get.md) | 商品编号 · `GET /v1/xianyu/products/get` | 商品 | $0.0150/次 |

### 店铺 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [闲鱼卖家在售商品](https://dataxapi.com/zh/apis/xianyu/sellers/products/list.md) | 卖家编号 · `GET /v1/xianyu/sellers/products/list` | 商品列表 | $0.0040/次 |

## [Etsy API](https://dataxapi.com/zh/apis/etsy.md)

2 个接口 · $0.0003 起

### 商品 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Etsy 商品搜索](https://dataxapi.com/zh/apis/etsy/products/search.md) | 关键词 · `GET /v1/etsy/products/search` | 商品列表 | $0.0020/次 |
| [Etsy 商品详情](https://dataxapi.com/zh/apis/etsy/products/get.md) | 商品编号 · `GET /v1/etsy/products/get` | 商品 | $0.0003/次 |

## [京东 API](https://dataxapi.com/zh/apis/jd.md)

4 个接口 · $0.0050 起

### 商品 (4)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [京东商品搜索](https://dataxapi.com/zh/apis/jd/products/search.md) | 关键词 · `GET /v1/jd/products/search` | 商品列表 | $0.0200/次 |
| [京东商品详情](https://dataxapi.com/zh/apis/jd/products/get.md) | 商品编号 · `GET /v1/jd/products/get` | 商品 | $0.0050/次 |
| [京东商品评价](https://dataxapi.com/zh/apis/jd/products/reviews/list.md) | 商品编号 · `GET /v1/jd/products/reviews/list` | 评价列表 | $0.0200/次 |
| [京东商品规格价格与库存](https://dataxapi.com/zh/apis/jd/products/skus/list.md) | 商品编号 · `GET /v1/jd/products/skus/list` | 商品规格列表 | $0.0250/次 |

## [Shopee API](https://dataxapi.com/zh/apis/shopee.md)

2 个接口 · $0.0015 起

### 商品 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Shopee 虾皮商品搜索](https://dataxapi.com/zh/apis/shopee/products/search.md) | 关键词 · `GET /v1/shopee/products/search` | 商品列表 | $0.0150/次 |
| [Shopee 虾皮商品规格与库存状态](https://dataxapi.com/zh/apis/shopee/products/skus/list.md) | 商品编号 + 店铺编号 · `GET /v1/shopee/products/skus/list` | 商品规格列表 | $0.0015/次 |

## Shopify API

1 个接口 · $0.0020 起

### 店铺 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Shopify 店铺商品](https://dataxapi.com/zh/apis/shopify/sellers/products/list.md) | 店铺域名 · `GET /v1/shopify/sellers/products/list` | 商品列表 | $0.0020/次 |

## [淘宝 API](https://dataxapi.com/zh/apis/taobao.md)

2 个接口 · $0.0150 起

### 商品 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [淘宝商品搜索](https://dataxapi.com/zh/apis/taobao/products/search.md) | 关键词 · `GET /v1/taobao/products/search` | 商品列表 | $0.0300/次 |

### 店铺 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [淘宝店铺商品](https://dataxapi.com/zh/apis/taobao/sellers/products/list.md) | 店铺编号 · `GET /v1/taobao/sellers/products/list` | 商品列表 | $0.0150/次 |

## [Temu API](https://dataxapi.com/zh/apis/temu.md)

2 个接口 · $0.0030 起

### 商品 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Temu 商品搜索](https://dataxapi.com/zh/apis/temu/products/search.md) | 关键词 · `GET /v1/temu/products/search` | 商品列表 | $0.0030/次 |
| [Temu 商品详情](https://dataxapi.com/zh/apis/temu/products/get.md) | 商品编号 · `GET /v1/temu/products/get` | 商品 | $0.0050/次 |

## 沃尔玛 API

1 个接口 · $0.0030 起

### 商品 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [沃尔玛商品搜索](https://dataxapi.com/zh/apis/walmart/products/search.md) | 关键词 · `GET /v1/walmart/products/search` | 商品列表 | $0.0030/次 |

## 豆瓣 API

2 个接口 · $0.0030 起

### 话题 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [豆瓣小组话题回复](https://dataxapi.com/zh/apis/douban/topics/comments/list.md) | 链接 · `GET /v1/douban/topics/comments/list` | 评论列表 | $0.0030/次 |

### 书影音 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [豆瓣图书和音乐短评](https://dataxapi.com/zh/apis/douban/subjects/comments/list.md) | 链接 · `GET /v1/douban/subjects/comments/list` | 图书和音乐短评列表 | $0.0030/次 |

## 红果短剧 API

1 个接口 · $0.0035 起

### 短剧 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [红果短剧详情](https://dataxapi.com/zh/apis/hongguo/series/get.md) | 编号 · `GET /v1/hongguo/series/get` | 短剧 | $0.0035/次 |

## [网页 API](https://dataxapi.com/zh/apis/web.md)

10 个接口 · $0.0010 起

### 网页正文 (6)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网页 SEO 体检](https://dataxapi.com/zh/apis/web/pages/audit/get.md) | 链接 · `GET /v1/web/pages/audit/get` | 网页 SEO 体检 | $0.0010/次 |
| [网页转 Markdown](https://dataxapi.com/zh/apis/web/pages/get.md) | 链接 · `GET /v1/web/pages/get` | 网页 | $0.0010/次 |
| [网页速度与 Lighthouse 体检](https://dataxapi.com/zh/apis/web/pages/speed/get.md) | 链接 · `POST /v1/web/pages/speed/get` | 网页速度与 Lighthouse 体检 | $0.0100/次 |
| [整站网页正文抓取](https://dataxapi.com/zh/apis/web/pages/list.md) | 链接 · `GET /v1/web/pages/list` | 站内页面列表 | $0.0015/次 |
| [批量读网页并只取相关段落](https://dataxapi.com/zh/apis/web/pages/passages/list.md) | 多个网址 + 关键词 · `POST /v1/web/pages/passages/list` | 网页里的相关段落列表 | $0.0015/条 |
| [按字段抽取网页数据](https://dataxapi.com/zh/apis/web/pages/records/list.md) | 链接 + 要抽取的字段名 · `POST /v1/web/pages/records/list` | 网页里的一条数据列表 | $0.0020/次 |

### 网页源码 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网页 HTML 抓取](https://dataxapi.com/zh/apis/web/html/get.md) | 链接 · `GET /v1/web/html/get` | 网页 | $0.0015/次 |

### 网址 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网站链接发现](https://dataxapi.com/zh/apis/web/urls/list.md) | 链接 · `GET /v1/web/urls/list` | 站内链接列表 | $0.0015/次 |

### 搜索结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [全网搜索](https://dataxapi.com/zh/apis/web/results/search.md) | 关键词 · `GET /v1/web/results/search` | 网页搜索结果列表 | $0.0015/次 |

### 网页截图 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网页整页长截图](https://dataxapi.com/zh/apis/web/screenshots/get.md) | 链接 · `GET /v1/web/screenshots/get` | 整页截图 | $0.00234/次 |

## DuckDuckGo API

1 个接口 · $0.0015 起

### 搜索结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [DuckDuckGo 搜索结果](https://dataxapi.com/zh/apis/duckduckgo/results/search.md) | 关键词 · `GET /v1/duckduckgo/results/search` | 网页搜索结果列表 | $0.0015/次 |

## Brave API

1 个接口 · $0.0013 起

### 搜索结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Brave 搜索结果](https://dataxapi.com/zh/apis/brave/results/search.md) | 关键词 · `GET /v1/brave/results/search` | 网页搜索结果列表 | $0.0013/次 |

## [Google 搜索 API](https://dataxapi.com/zh/apis/google_search.md)

27 个接口 · $0.0003 起

### 视频 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 视频搜索](https://dataxapi.com/zh/apis/google_search/videos/search.md) | 关键词 · `GET /v1/google_search/videos/search` | 网页搜索结果列表 | $0.0015/次 |

### 图片 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 图片搜索](https://dataxapi.com/zh/apis/google_search/images/search.md) | 关键词 · `GET /v1/google_search/images/search` | 网页图片列表 | $0.0009/次 |

### 关键词 (7)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 搜索热度对比](https://dataxapi.com/zh/apis/google_search/keywords/comparison/list.md) | 一次查多个词 + 国家或地区代码 · `POST /v1/google_search/keywords/comparison/list` | 搜索热度序列列表 | $0.0040/次 |
| [Google 搜索热度趋势](https://dataxapi.com/zh/apis/google_search/keywords/history.md) | 要查的关键词 + 国家或地区代码 · `GET /v1/google_search/keywords/history` | 搜索热度序列 | $0.0040/次 |
| [Google 搜索热度的地区分布](https://dataxapi.com/zh/apis/google_search/keywords/regions/list.md) | 一次查多个词 · `POST /v1/google_search/keywords/regions/list` | 各地区的搜索热度列表 | $0.0040/次 |
| [Google 搜索联想词](https://dataxapi.com/zh/apis/google_search/keywords/related.md) | 关键词 · `GET /v1/google_search/keywords/related` | 补全建议列表 | $0.0009/次 |
| [Google 趋势飙升关联词](https://dataxapi.com/zh/apis/google_search/keywords/rising/list.md) | 要查的关键词 + 国家或地区代码 · `GET /v1/google_search/keywords/rising/list` | 关联搜索列表 | $0.0040/次 |
| [Google 实时突发热词](https://dataxapi.com/zh/apis/google_search/keywords/trending/list.md) | 国家或地区代码 · `GET /v1/google_search/keywords/trending/list` | 实时热词列表 | $0.0040/次 |
| [Google 关键词月搜索量](https://dataxapi.com/zh/apis/google_search/keywords/volume/get.md) | 一次查多个词 · `POST /v1/google_search/keywords/volume/get` | 关键词月度数据列表 | $0.162/次 |

### 商品 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 购物搜索](https://dataxapi.com/zh/apis/google_search/products/search.md) | 关键词 · `GET /v1/google_search/products/search` | 商品列表 | $0.0010/次 |

### 搜索与阅读 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 搜索并读取网页正文](https://dataxapi.com/zh/apis/google_search/sources/search.md) | 关键词 · `GET /v1/google_search/sources/search` | 搜索结果和正文列表 | $0.0075/次 |

### 搜索结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 搜索结果](https://dataxapi.com/zh/apis/google_search/results/search.md) | 关键词 · `GET /v1/google_search/results/search` | 网页搜索结果列表 | $0.0009/次 |

### 学术搜索 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 学术搜索](https://dataxapi.com/zh/apis/google_search/scholar/search.md) | 关键词 · `GET /v1/google_search/scholar/search` | 学术论文列表 | $0.0020/次 |

### 专利 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 专利搜索](https://dataxapi.com/zh/apis/google_search/patents/search.md) | 关键词 · `GET /v1/google_search/patents/search` | 专利文献列表 | $0.0009/次 |

### 本地商户 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 本地商户结果](https://dataxapi.com/zh/apis/google_search/local_results/search.md) | 关键词 + 所在地，照平台的原话写 · `GET /v1/google_search/local_results/search` | 本地商户列表 | $0.0003/次 |

### 新闻 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 新闻搜索](https://dataxapi.com/zh/apis/google_search/news/search.md) | 关键词 · `GET /v1/google_search/news/search` | 新闻条目列表 | $0.0007/次 |

### 航班 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 航班搜索](https://dataxapi.com/zh/apis/google_search/flights/search.md) | 出发机场的三字码 + 到达机场的三字码 + 出发日期，写成 2027-03-10 · `GET /v1/google_search/flights/search` | 航班列表 | $0.0030/次 |
| [Google 航班价格日历](https://dataxapi.com/zh/apis/google_search/flights/calendar/list.md) | 出发机场的三字码 + 到达机场的三字码 + 首个采样日 + 最后采样日 · `GET /v1/google_search/flights/calendar/list` | 每天的最低机票价列表 | $0.0030/次 |

### 酒店 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 酒店搜索](https://dataxapi.com/zh/apis/google_search/hotels/search.md) | 关键词 + 入住日期，写成 2027-03-10 + 退房日期，要晚于入住日期 · `GET /v1/google_search/hotels/search` | 酒店列表 | $0.0030/次 |
| [Google 酒店详情与报价](https://dataxapi.com/zh/apis/google_search/hotels/get.md) | 编号 + 入住日期，写成 2027-03-10 + 退房日期，要晚于入住日期 · `GET /v1/google_search/hotels/get` | 酒店 | $0.0030/次 |

### 职位 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 职位搜索](https://dataxapi.com/zh/apis/google_search/jobs/search.md) | 关键词 + 国家或地区代码 + 语言代码 + 所在地，照平台的原话写 · `GET /v1/google_search/jobs/search` | 招聘职位列表 | $0.0020/次 |

### 智能概览 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google AI 概览（AI Overviews）](https://dataxapi.com/zh/apis/google_search/ai_overviews/get.md) | 问题 · `POST /v1/google_search/ai_overviews/get` | AI 回答与来源 | $0.00192/次 |

### 智能模式 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google AI 模式回答（AI Mode）](https://dataxapi.com/zh/apis/google_search/ai_mode/get.md) | 问题 · `POST /v1/google_search/ai_mode/get` | AI 回答与来源 | $0.00372/次 |

### 完整结果 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 搜索结果整页（SERP）](https://dataxapi.com/zh/apis/google_search/full/results/search.md) | 关键词 · `GET /v1/google_search/full/results/search` | 搜索结果页 | $0.00138/次 |
| [Google AI 概览（完整档）](https://dataxapi.com/zh/apis/google_search/full/ai_overviews/get.md) | 问题 · `POST /v1/google_search/full/ai_overviews/get` | AI 回答与来源 | $0.00564/次 |

### 链接还原 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 跳转链接还原](https://dataxapi.com/zh/apis/google_search/links/list.md) | 需要还原的链接 · `POST /v1/google_search/links/list` | 链接还原结果列表 | $0.00018/次 |

### 以图搜图 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google 以图搜图](https://dataxapi.com/zh/apis/google_search/lens/search.md) | 图片链接 · `GET /v1/google_search/lens/search` | 网页图片列表 | $0.0015/次 |

## [百度 API](https://dataxapi.com/zh/apis/baidu.md)

3 个接口 · $0.0050 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [百度 AI 搜索回答](https://dataxapi.com/zh/apis/baidu/answers/get.md) | 问题 · `POST /v1/baidu/answers/get` | AI 回答与来源 | $0.0075/次 |

### 关键词 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [百度指数（一个词一天）](https://dataxapi.com/zh/apis/baidu/keywords/index/get.md) | 要查的关键词 · `GET /v1/baidu/keywords/index/get` | 一天的搜索指数 | $0.0650/次 |

### 搜索结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [百度搜索结果](https://dataxapi.com/zh/apis/baidu/results/search.md) | 关键词 · `GET/POST /v1/baidu/results/search` | 带名次的搜索结果列表 | $0.0050/次 |

## [App Store API](https://dataxapi.com/zh/apis/app_store.md)

3 个接口 · $0.0009 起

### 应用 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [App Store 应用搜索](https://dataxapi.com/zh/apis/app_store/apps/search.md) | 关键词 + 国家或地区代码 · `GET /v1/app_store/apps/search` | 商店应用列表 | $0.0009/次 |
| [App Store 应用详情](https://dataxapi.com/zh/apis/app_store/apps/get.md) | 编号 + 国家或地区代码 · `GET /v1/app_store/apps/get` | 商店应用 | $0.0009/次 |
| [App Store 应用评价](https://dataxapi.com/zh/apis/app_store/apps/reviews/list.md) | 编号 + 国家或地区代码 · `GET /v1/app_store/apps/reviews/list` | 应用或商家评价列表 | $0.0030/次 |

## [Google Play API](https://dataxapi.com/zh/apis/google_play.md)

3 个接口 · $0.0009 起

### 应用 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google Play 应用搜索](https://dataxapi.com/zh/apis/google_play/apps/search.md) | 关键词 + 国家或地区代码 · `GET /v1/google_play/apps/search` | 商店应用列表 | $0.0009/次 |
| [Google Play 应用详情](https://dataxapi.com/zh/apis/google_play/apps/get.md) | 编号 + 国家或地区代码 · `GET /v1/google_play/apps/get` | 商店应用 | $0.0009/次 |
| [Google Play 应用评价](https://dataxapi.com/zh/apis/google_play/apps/reviews/list.md) | 编号 + 国家或地区代码 + 语言代码 · `GET /v1/google_play/apps/reviews/list` | 应用或商家评价列表 | $0.0030/次 |

## Trustpilot API

1 个接口 · $0.0020 起

### 公司 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Trustpilot 企业评价](https://dataxapi.com/zh/apis/trustpilot/companies/reviews/list.md) | 网站的域名，如 example.com · `GET /v1/trustpilot/companies/reviews/list` | 应用或商家评价列表 | $0.0020/次 |

## [Airbnb API](https://dataxapi.com/zh/apis/airbnb.md)

2 个接口 · $0.0030 起

### 房源 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Airbnb 房源搜索](https://dataxapi.com/zh/apis/airbnb/listings/search.md) | 关键词 · `GET /v1/airbnb/listings/search` | 短租房源列表 | $0.0030/次 |
| [Airbnb 房源评价](https://dataxapi.com/zh/apis/airbnb/listings/reviews/list.md) | 编号 · `GET /v1/airbnb/listings/reviews/list` | 应用或商家评价列表 | $0.0030/次 |

## Tripadvisor API

1 个接口 · $0.0009 起

### 地点 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Tripadvisor 点评](https://dataxapi.com/zh/apis/tripadvisor/places/reviews/list.md) | 链接 · `GET /v1/tripadvisor/places/reviews/list` | 应用或商家评价列表 | $0.0009/次 |

## 企业数据 API

2 个接口 · $0.0065 起

### 企业资料 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [企业搜索](https://dataxapi.com/zh/apis/company/profiles/search.md) | 关键词 · `GET /v1/company/profiles/search` | 企业资料列表 | $0.0065/次 |
| [企业信息查询](https://dataxapi.com/zh/apis/company/profiles/get.md) | 网站的域名，如 example.com · `GET /v1/company/profiles/get` | 企业资料 | $0.0250/次 |

## [Similarweb API](https://dataxapi.com/zh/apis/similarweb.md)

3 个接口 · $0.0020 起

### 网站 (3)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Similarweb 网站访客画像](https://dataxapi.com/zh/apis/similarweb/sites/audience/get.md) | 网站的域名，如 example.com · `POST /v1/similarweb/sites/audience/get` | 网站访客画像 | $0.0020/次 |
| [Similarweb 网站流量估算](https://dataxapi.com/zh/apis/similarweb/sites/metrics.md) | 网站的域名，如 example.com · `GET /v1/similarweb/sites/metrics` | 站点访问估算 | $0.0020/次 |
| [Similarweb 相似网站](https://dataxapi.com/zh/apis/similarweb/sites/related.md) | 网站的域名，如 example.com · `GET /v1/similarweb/sites/related` | 同类网站列表 | $0.0020/次 |

## [Ahrefs API](https://dataxapi.com/zh/apis/ahrefs.md)

4 个接口 · $0.0055 起

### 关键词 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Ahrefs 关键词难度与搜索量](https://dataxapi.com/zh/apis/ahrefs/keywords/metrics.md) | 要查的关键词 · `GET /v1/ahrefs/keywords/metrics` | 关键词数据 | $0.0080/次 |
| [Ahrefs 关键词拓展与难度档次](https://dataxapi.com/zh/apis/ahrefs/keywords/related.md) | 要查的关键词 + 国家或地区代码 · `GET /v1/ahrefs/keywords/related` | 建议词列表 | $0.0055/次 |

### 域名 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Ahrefs 域名外链列表](https://dataxapi.com/zh/apis/ahrefs/domains/backlinks/list.md) | 网站的域名，如 example.com · `GET /v1/ahrefs/domains/backlinks/list` | 外链列表 | $0.0150/次 |
| [Ahrefs 域名权重与自然流量](https://dataxapi.com/zh/apis/ahrefs/domains/metrics.md) | 网站的域名，如 example.com · `GET /v1/ahrefs/domains/metrics` | 域名权重与流量 | $0.0075/次 |

## [SEO 数据 API](https://dataxapi.com/zh/apis/seo.md)

9 个接口 · $0.0300 起

### 关键词 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [批量关键词搜索量与难度](https://dataxapi.com/zh/apis/seo/keywords/metrics/list.md) | 一次查多个词 · `POST /v1/seo/keywords/metrics/list` | 关键词数据列表 | $0.0450/次 |
| [长尾关键词拓展](https://dataxapi.com/zh/apis/seo/keywords/suggestions/list.md) | 要查的关键词 · `GET /v1/seo/keywords/suggestions/list` | 关键词数据列表 | $0.0450/次 |

### 域名 (6)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网站的外链锚文本](https://dataxapi.com/zh/apis/seo/domains/anchors/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/anchors/list` | 外链锚文本列表 | $0.0400/次 |
| [网站的搜索竞争对手](https://dataxapi.com/zh/apis/seo/domains/competitors/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/competitors/list` | 搜索竞争对手列表 | $0.0300/次 |
| [两个网站的关键词对比](https://dataxapi.com/zh/apis/seo/domains/keyword_gap/list.md) | 网站的域名，如 example.com + 对手网站的域名 · `GET /v1/seo/domains/keyword_gap/list` | 两站对比的关键词列表 | $0.0350/次 |
| [网站有搜索流量的页面](https://dataxapi.com/zh/apis/seo/domains/pages/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/pages/list` | 有搜索流量的网页列表 | $0.0450/次 |
| [网站排名关键词](https://dataxapi.com/zh/apis/seo/domains/ranked_keywords/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/ranked_keywords/list` | 自然排名词列表 | $0.0650/次 |
| [网站的引用域名](https://dataxapi.com/zh/apis/seo/domains/referring_domains/list.md) | 网站的域名，如 example.com · `GET /v1/seo/domains/referring_domains/list` | 引用域名列表 | $0.0400/次 |

### 外链 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [网站或网址的外链明细](https://dataxapi.com/zh/apis/seo/backlinks/list.md) | 链接 · `GET /v1/seo/backlinks/list` | 外链列表 | $0.0500/次 |

## [Indeed API](https://dataxapi.com/zh/apis/indeed.md)

2 个接口 · $0.0003 起

### 职位 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Indeed 职位搜索](https://dataxapi.com/zh/apis/indeed/jobs/search.md) | 关键词 + 所在地，照平台的原话写 · `GET /v1/indeed/jobs/search` | 招聘职位列表 | $0.0003/次 |
| [Indeed 职位详情](https://dataxapi.com/zh/apis/indeed/jobs/get.md) | 编号 · `GET /v1/indeed/jobs/get` | 招聘职位 | $0.0020/次 |

## Glassdoor API

1 个接口 · $0.0030 起

### 职位 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Glassdoor 公司在招职位](https://dataxapi.com/zh/apis/glassdoor/jobs/search.md) | 链接 · `GET /v1/glassdoor/jobs/search` | 招聘职位列表 | $0.0030/次 |

## Yelp API

1 个接口 · $0.0003 起

### 地点 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Yelp 商户评价](https://dataxapi.com/zh/apis/yelp/places/reviews/list.md) | 编号 · `GET /v1/yelp/places/reviews/list` | 应用或商家评价列表 | $0.0003/次 |

## [Zillow API](https://dataxapi.com/zh/apis/zillow.md)

2 个接口 · $0.0020 起

### 房源 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Zillow 房源搜索](https://dataxapi.com/zh/apis/zillow/listings/search.md) | 关键词 · `GET /v1/zillow/listings/search` | 在售或出租房源列表 | $0.0030/次 |
| [Zillow 房源详情与估价](https://dataxapi.com/zh/apis/zillow/listings/get.md) | 链接 · `GET /v1/zillow/listings/get` | 在售或出租房源 | $0.0020/次 |

## [ChatGPT API](https://dataxapi.com/zh/apis/chatgpt.md)

2 个接口 · $0.00216 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [ChatGPT 网页版回答与引用](https://dataxapi.com/zh/apis/chatgpt/answers/get.md) | 问题 · `POST /v1/chatgpt/answers/get` | AI 回答与来源 | $0.00216/次 |

### 完整结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [ChatGPT 手机网页版回答（完整档）](https://dataxapi.com/zh/apis/chatgpt/full/answers/get.md) | 问题 · `POST /v1/chatgpt/full/answers/get` | AI 回答与来源 | $0.0027/次 |

## [Gemini API](https://dataxapi.com/zh/apis/gemini.md)

1 个接口 · $0.0027 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Gemini 网页版回答与引用](https://dataxapi.com/zh/apis/gemini/answers/get.md) | 问题 · `POST /v1/gemini/answers/get` | AI 回答与来源 | $0.0027/次 |

## [Perplexity API](https://dataxapi.com/zh/apis/perplexity.md)

2 个接口 · $0.00384 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Perplexity 网页版回答与引用](https://dataxapi.com/zh/apis/perplexity/answers/get.md) | 问题 · `POST /v1/perplexity/answers/get` | AI 回答与来源 | $0.00384/次 |

### 官方接口 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Perplexity Sonar 接口回答](https://dataxapi.com/zh/apis/perplexity/api/answers/get.md) | 问题 · `POST /v1/perplexity/api/answers/get` | AI 回答与来源 | $0.01104/次 |

## [DeepSeek API](https://dataxapi.com/zh/apis/deepseek.md)

3 个接口 · $0.00768 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [DeepSeek 联网回答（官方接口）](https://dataxapi.com/zh/apis/deepseek/answers/get.md) | 问题 · `POST /v1/deepseek/answers/get` | AI 回答与来源 | $0.00768/次 |

### 应用端 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [DeepSeek App 回答与引用](https://dataxapi.com/zh/apis/deepseek/app/answers/get.md) | 问题 · `POST /v1/deepseek/app/answers/get` | AI 回答与来源 | $0.02652/次 |

### 网页版 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [DeepSeek 网页版回答与引用](https://dataxapi.com/zh/apis/deepseek/web/answers/get.md) | 问题 · `POST /v1/deepseek/web/answers/get` | AI 回答与来源 | $0.02292/次 |

## [千问 API](https://dataxapi.com/zh/apis/qwen.md)

4 个接口 · $0.0075 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [千问网页版回答与引用](https://dataxapi.com/zh/apis/qwen/answers/get.md) | 问题 · `POST /v1/qwen/answers/get` | AI 回答与来源 | $0.0075/次 |

### 应用端 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [千问 App 回答与引用](https://dataxapi.com/zh/apis/qwen/app/answers/get.md) | 问题 · `POST /v1/qwen/app/answers/get` | AI 回答与来源 | $0.02292/次 |

### 网页版 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [千问网页版回答与截图](https://dataxapi.com/zh/apis/qwen/web/answers/get.md) | 问题 · `POST /v1/qwen/web/answers/get` | AI 回答与来源 | $0.02292/次 |

### Shopping (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [千问购物问答与商品卡](https://dataxapi.com/zh/apis/qwen/shopping/get.md) | 问题 · `POST /v1/qwen/shopping/get` | 导购回答 | $0.0600/次 |

## [文心 API](https://dataxapi.com/zh/apis/ernie.md)

4 个接口 · $0.00252 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [文心网页版回答与引用](https://dataxapi.com/zh/apis/ernie/answers/get.md) | 问题 · `POST /v1/ernie/answers/get` | AI 回答与来源 | $0.00252/次 |

### 应用端 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [文心 App 回答与引用](https://dataxapi.com/zh/apis/ernie/app/answers/get.md) | 问题 · `POST /v1/ernie/app/answers/get` | AI 回答与来源 | $0.02652/次 |

### 完整结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [文心网页版回答（完整档）](https://dataxapi.com/zh/apis/ernie/full/answers/get.md) | 问题 · `POST /v1/ernie/full/answers/get` | AI 回答与来源 | $0.0075/次 |

### 网页版 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [文心网页版回答与截图](https://dataxapi.com/zh/apis/ernie/web/answers/get.md) | 问题 · `POST /v1/ernie/web/answers/get` | AI 回答与来源 | $0.02292/次 |

## [豆包 API](https://dataxapi.com/zh/apis/doubao.md)

3 个接口 · $0.0075 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [豆包网页版回答（未登录）](https://dataxapi.com/zh/apis/doubao/answers/get.md) | 问题 · `POST /v1/doubao/answers/get` | AI 回答与来源 | $0.0075/次 |

### 网页版 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [豆包网页版回答与引用](https://dataxapi.com/zh/apis/doubao/web/answers/get.md) | 问题 · `POST /v1/doubao/web/answers/get` | AI 回答与来源 | $0.02292/次 |

### 应用端 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [豆包 App 回答与引用](https://dataxapi.com/zh/apis/doubao/app/answers/get.md) | 问题 · `POST /v1/doubao/app/answers/get` | AI 回答与来源 | $0.02292/次 |

## [Copilot API](https://dataxapi.com/zh/apis/copilot.md)

1 个接口 · $0.00498 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微软 Copilot 回答与引用](https://dataxapi.com/zh/apis/copilot/answers/get.md) | 问题 · `POST /v1/copilot/answers/get` | AI 回答与来源 | $0.00498/次 |

## Claude API

2 个接口 · $0.00936 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Claude 联网回答](https://dataxapi.com/zh/apis/claude/answers/get.md) | 问题 · `POST /v1/claude/answers/get` | AI 回答与来源 | $0.02268/次 |

### 网页版 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Claude 网页版回答与来源](https://dataxapi.com/zh/apis/claude/web/answers/get.md) | 问题 · `POST /v1/claude/web/answers/get` | AI 回答与来源 | $0.00936/次 |

## [元宝 API](https://dataxapi.com/zh/apis/yuanbao.md)

2 个接口 · $0.02292 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [元宝网页版回答与引用](https://dataxapi.com/zh/apis/yuanbao/answers/get.md) | 问题 · `POST /v1/yuanbao/answers/get` | AI 回答与来源 | $0.02292/次 |

### 应用端 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [元宝 App 回答与引用](https://dataxapi.com/zh/apis/yuanbao/app/answers/get.md) | 问题 · `POST /v1/yuanbao/app/answers/get` | AI 回答与来源 | $0.02292/次 |

## Meta AI API

2 个接口 · $0.0045 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Meta AI 回答与引用](https://dataxapi.com/zh/apis/meta_ai/answers/get.md) | 问题 · `POST /v1/meta_ai/answers/get` | AI 回答与来源 | $0.0045/次 |

### 完整结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Meta AI 网页版回答（完整档）](https://dataxapi.com/zh/apis/meta_ai/full/answers/get.md) | 问题 · `POST /v1/meta_ai/full/answers/get` | AI 回答与来源 | $0.0045/次 |

## 必应 API

4 个接口 · $0.0013 起

### 智能搜索 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [必应 Copilot 搜索回答](https://dataxapi.com/zh/apis/bing/copilot_search/get.md) | 问题 · `POST /v1/bing/copilot_search/get` | AI 回答与来源 | $0.00156/次 |

### 完整结果 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [必应搜索结果整页（SERP）](https://dataxapi.com/zh/apis/bing/full/results/search.md) | 关键词 · `GET /v1/bing/full/results/search` | 搜索结果页 | $0.0045/次 |
| [必应 Copilot 搜索回答（完整档）](https://dataxapi.com/zh/apis/bing/full/copilot_search/get.md) | 问题 · `POST /v1/bing/full/copilot_search/get` | AI 回答与来源 | $0.00564/次 |

### 搜索结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [必应网页搜索结果](https://dataxapi.com/zh/apis/bing/results/search.md) | 关键词 · `GET /v1/bing/results/search` | 网页搜索结果列表 | $0.0013/次 |

## Naver API

5 个接口 · $0.00108 起

### 智能简报 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Naver AI 简报](https://dataxapi.com/zh/apis/naver/ai_briefing/get.md) | 问题 · `POST /v1/naver/ai_briefing/get` | AI 回答与来源 | $0.00252/次 |

### 智能问答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Naver AI Tab 回答](https://dataxapi.com/zh/apis/naver/ai_tab/get.md) | 问题 · `POST /v1/naver/ai_tab/get` | AI 回答与来源 | $0.00252/次 |

### 完整结果 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Naver AI 简报（完整档）](https://dataxapi.com/zh/apis/naver/full/ai_briefing/get.md) | 问题 · `POST /v1/naver/full/ai_briefing/get` | AI 回答与来源 | $0.00564/次 |
| [Naver AI Tab 回答（完整档）](https://dataxapi.com/zh/apis/naver/full/ai_tab/get.md) | 问题 · `POST /v1/naver/full/ai_tab/get` | AI 回答与来源 | $0.00564/次 |

### 搜索结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Naver 搜索结果](https://dataxapi.com/zh/apis/naver/results/search.md) | 关键词 · `GET /v1/naver/results/search` | 搜索结果页 | $0.00108/次 |

## 智谱 API

1 个接口 · $0.07608 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [智谱清言回答与引用](https://dataxapi.com/zh/apis/zhipu/answers/get.md) | 问题 · `POST /v1/zhipu/answers/get` | AI 回答与来源 | $0.07608/次 |

## 秘塔 API

1 个接口 · $0.07608 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [秘塔 AI 搜索回答](https://dataxapi.com/zh/apis/metaso/answers/get.md) | 问题 · `POST /v1/metaso/answers/get` | AI 回答与来源 | $0.07608/次 |

## 蚂蚁阿福 API

1 个接口 · $0.02652 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [蚂蚁阿福回答与引用](https://dataxapi.com/zh/apis/afu/answers/get.md) | 问题 · `POST /v1/afu/answers/get` | AI 回答与来源 | $0.02652/次 |

## 夸克 API

2 个接口 · $0.02292 起

### 搜索 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [夸克 AI 搜索回答](https://dataxapi.com/zh/apis/quark/search/get.md) | 问题 · `POST /v1/quark/search/get` | AI 回答与来源 | $0.02292/次 |

### 对话 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [夸克对话回答](https://dataxapi.com/zh/apis/quark/chat/get.md) | 问题 · `POST /v1/quark/chat/get` | AI 回答与来源 | $0.02292/次 |

## Grok API

2 个接口 · $0.00522 起

### 视频 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Grok Video 1.5 Lite 视频生成](https://dataxapi.com/zh/apis/grok/videos/generate.md) | 提示词 + 参考图链接 + 宽高比 · `POST /v1/grok/videos/generate` | 生成的文件 | $0.0300/秒起 |

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Grok 网页版回答与来源](https://dataxapi.com/zh/apis/grok/answers/get.md) | 问题 · `POST /v1/grok/answers/get` | AI 回答与来源 | $0.00522/次 |

## Kimi API

1 个接口 · $0.02292 起

### 应用端 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Kimi App 回答与引用](https://dataxapi.com/zh/apis/kimi/app/answers/get.md) | 问题 · `POST /v1/kimi/app/answers/get` | AI 回答与来源 | $0.02292/次 |

## 讯飞星火 API

1 个接口 · $0.07608 起

### 回答 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [讯飞星火网页版回答与来源](https://dataxapi.com/zh/apis/spark/answers/get.md) | 问题 · `POST /v1/spark/answers/get` | AI 回答与来源 | $0.07608/次 |

## 必应国内版 API

1 个接口 · $0.02292 起

### 智能搜索 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [必应国内版 AI 搜索回答](https://dataxapi.com/zh/apis/bing_cn/ai_search/get.md) | 问题 · `POST /v1/bing_cn/ai_search/get` | AI 回答与来源 | $0.02292/次 |

## 雅虎 API

1 个接口 · $0.0036 起

### 搜索结果 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [雅虎搜索结果](https://dataxapi.com/zh/apis/yahoo/results/search.md) | 关键词 · `GET /v1/yahoo/results/search` | 搜索结果页 | $0.0036/次 |

## AI 提问量 API

1 个接口 · $0.0180 起

### 关键词 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [AI 提问量估算](https://dataxapi.com/zh/apis/ai_search/keywords/volume/get.md) | 一次查多个词 · `POST /v1/ai_search/keywords/volume/get` | 关键词月度数据列表 | $0.0180/次 + $0.00018/词 |

## GPT Image API

1 个接口 · $0.00474 起

### 图片 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [GPT Image 图片生成](https://dataxapi.com/zh/apis/gpt_image/images/generate.md) | 模型版本 + 提示词 · `POST /v1/gpt_image/images/generate` | 生成的文件 | $0.00474/张起 |

## Nano Banana API

1 个接口 · $0.0336 起

### 图片 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Nano Banana 图片生成](https://dataxapi.com/zh/apis/nano_banana/images/generate.md) | 提示词 · `POST /v1/nano_banana/images/generate` | 生成的文件 | $0.0336/张起 |

## Upwork API

1 个接口 · $0.0030 起

### 职位 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Upwork 外包项目搜索](https://dataxapi.com/zh/apis/upwork/jobs/search.md) | 关键词 · `GET /v1/upwork/jobs/search` | 外包项目列表 | $0.0030/次 |

## [拼多多 API](https://dataxapi.com/zh/apis/pinduoduo.md)

2 个接口 · $0.0120 起

### 商品 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [拼多多商品搜索](https://dataxapi.com/zh/apis/pinduoduo/products/search.md) | 关键词 · `GET /v1/pinduoduo/products/search` | 拼单商品列表 | $0.0120/次 |
| [拼多多百亿补贴批量查询](https://dataxapi.com/zh/apis/pinduoduo/products/subsidy/list.md) | 商品编号列表 · `POST /v1/pinduoduo/products/subsidy/list` | 百亿补贴标记列表 | $0.0120/次 |

## 即梦图片 API

1 个接口 · $0.0180 起

### 图片 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [即梦 Seedream 图片生成](https://dataxapi.com/zh/apis/seedream/images/generate.md) | 模型版本 + 提示词 · `POST /v1/seedream/images/generate` | 生成的文件 | $0.0180/张起 |

## 即梦视频 API

1 个接口 · $0.03402 起

### 视频 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [即梦 Seedance 视频生成](https://dataxapi.com/zh/apis/seedance/videos/generate.md) | 模型版本 + 提示词 · `POST /v1/seedance/videos/generate` | 生成的文件 | $0.03402/秒起 |

## 万相 API

1 个接口 · $0.0500 起

### 视频 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [通义万相视频生成](https://dataxapi.com/zh/apis/wan/videos/generate.md) | 模型版本 + 提示词 · `POST /v1/wan/videos/generate` | 生成的文件 | $0.0500/秒起 |

## 海螺 API

1 个接口 · $0.0800 起

### 视频 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [海螺视频生成](https://dataxapi.com/zh/apis/hailuo/videos/generate.md) | 提示词 · `POST /v1/hailuo/videos/generate` | 生成的文件 | $0.0800/秒起 |

## MAGI API

1 个接口 · $0.0800 起

### 视频 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [MAGI-2 视频生成](https://dataxapi.com/zh/apis/magi/videos/generate.md) | 提示词 · `POST /v1/magi/videos/generate` | 生成的文件 | $0.0800/秒起 |

## PixVerse API

1 个接口 · $0.035556 起

### 视频 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [PixVerse 视频生成](https://dataxapi.com/zh/apis/pixverse/videos/generate.md) | 提示词 · `POST /v1/pixverse/videos/generate` | 生成的文件 | $0.035556/秒起 |

## 可灵 API

1 个接口 · $0.0840 起

### 视频 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [可灵视频生成](https://dataxapi.com/zh/apis/kling/videos/generate.md) | 模型版本 + 提示词 · `POST /v1/kling/videos/generate` | 生成的文件 | $0.0840/秒起 |

## [Semrush API](https://dataxapi.com/zh/apis/semrush.md)

2 个接口 · $0.0080 起

### 关键词 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Semrush 关键词数据](https://dataxapi.com/zh/apis/semrush/keywords/metrics.md) | 要查的关键词 · `GET /v1/semrush/keywords/metrics` | 关键词数据 | $0.0080/次 |

### 域名 (1)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Semrush 网站总览](https://dataxapi.com/zh/apis/semrush/domains/metrics.md) | 网站的域名，如 example.com · `GET /v1/semrush/domains/metrics` | 网站 SEO 总览 | $0.0080/次 |

## G2 API

2 个接口 · $0.0020 起

### 商品 (2)

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [G2 同类替代软件](https://dataxapi.com/zh/apis/g2/products/alternatives/list.md) | 商品编号 或 链接 · `GET /v1/g2/products/alternatives/list` | 替代软件列表 | $0.0020/次 |
| [G2 软件评价](https://dataxapi.com/zh/apis/g2/products/reviews/list.md) | 商品编号 或 链接 · `GET /v1/g2/products/reviews/list` | 软件评价列表 | $0.0030/次 |

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/apis/)
