# TikTok API

39 个接口读 TikTok：视频、话题、用户、评论、广告库、创意中心、TikTok Shop。一次 $0.0010 起。不用登录 TikTok，不用 Cookie；失败不收费。

## 常用起步

| 接口 | 输入与请求 | 返回 | 价格 |
| --- | --- | --- | --- |
| [TikTok 广告库搜索](https://dataxapi.com/zh/apis/tiktok/ads/search.md) | 关键词 · `GET /v1/tiktok/ads/search` | 广告列表 | $0.0020/次 |
| [TikTok 用户搜索](https://dataxapi.com/zh/apis/tiktok/users/search.md) | 关键词 · `GET /v1/tiktok/users/search` | 账号列表 | $0.0020/次 |
| [TikTok 视频搜索](https://dataxapi.com/zh/apis/tiktok/videos/search.md) | 关键词 · `GET /v1/tiktok/videos/search` | 内容列表 | $0.0020/次 |
| [TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search.md) | 关键词 · `GET /v1/tiktok/shop/products/search` | 商品列表 | $0.0020/次 |

也叫：抖音国际版、抖音海外版

## TikTok 的 39 个接口，各取什么

- [TikTok 广告库搜索](https://dataxapi.com/zh/apis/tiktok/ads/search.md)：按关键词或广告主名字搜 TikTok 公开广告库（欧洲地区投放的广告）：广告主、标题、视频和图片素材、首次和最近一次展示的时间、触达人数档位；最新的在前，一页 12 条。这是广告透明度记录，和创意中心的热门广告是两份数据。
- [TikTok 广告库按国家搜索](https://dataxapi.com/zh/apis/tiktok/ads/region/search.md)：按关键词或广告主名称搜索指定国家的 TikTok 广告库。覆盖欧盟和欧洲经济区各国、英国、巴西和土耳其，返回广告标题、广告主、展示日期和触达人数档位。
- [TikTok 广告库广告详情](https://dataxapi.com/zh/apis/tiktok/ads/get.md)：按编号或链接取 TikTok 公开广告库里的一条广告：广告主、标题、视频和图片素材、落地页、首次和最近一次展示的时间、投放的国家、投放目标。
- [TikTok 评论回复](https://dataxapi.com/zh/apis/tiktok/comments/replies/list.md)：按评论编号和它所在的视频编号取一页回复，每页 20 条：正文、回复者、点赞数、发布时间、回复的是哪一条。
- [TikTok 创意中心热门广告详情](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/get.md)：按编号取 TikTok 创意中心的一条热门广告（Top Ads）：广告视频、文案、品牌名、落地页、点赞数、评论数、分享数、时长、投放目标、行业代号、投放的国家。
- [TikTok 创意中心热门广告逐秒表现](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/metrics.md)：按编号取 TikTok 创意中心一条热门广告的逐秒表现（素材页上的“互动时间分析”）：视频每一秒的点击率、转化率、点击数、转化数或观众留存（五选一），创意中心标出的高光秒数，以及这条素材在同行业里的百分位。
- [TikTok 创意中心热门广告素材详情](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/get.md)：按素材编号查 TikTok 创意中心热门广告详情，包括实际投放国家、落地页、预算档、点击率排名、投放目标和互动数。返回创意中心提供的关键词、创意模式标签和配音标记。
- [TikTok 创意中心按国家查热门广告](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/list.md)：查指定国家或地区的 TikTok 创意中心热门广告，返回视频、文案、点赞数、点击率排名、预算档、投放目标，以及落地页和落地页域名、实际投放的国家。可按行业、目标和语言筛选。一次要 10–25 秒。
- [TikTok 热门广告搜索（关键词与投放国家）](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/search.md)：按关键词查在指定国家或地区投放过的 TikTok 创意中心热门广告，每次最多返回 20 条；加 view=full 才带视频地址、点赞评论分享数和素材记录里的投放国家或地区（有值时）。
- [TikTok 创意中心热门广告搜索](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/search.md)：按关键词搜 TikTok 创意中心的热门广告（Top Ads）：广告视频、文案、品牌名、点赞数、时长、投放目标；一次看一个国家，可选统计周期，按推荐或点赞数排序。一页 20 条。这是表现好的广告素材展示，不是广告库：没有投放时间。
- [TikTok 话题作品](https://dataxapi.com/zh/apis/tiktok/hashtags/videos/list.md)：按话题名取一页带这个话题的 TikTok 视频，每页约 20 条：文案、作者、互动数、封面和播放地址。
- [TikTok 用户资料](https://dataxapi.com/zh/apis/tiktok/users/get.md)：按账号名或编号取 TikTok 用户资料：显示名、简介、粉丝数、关注数、作品数、获赞数、是否认证。
- [TikTok 用户搜索](https://dataxapi.com/zh/apis/tiktok/users/search.md)：按关键词搜索 TikTok 账号，每页 30 个：账号名、显示名、粉丝数、关注数、作品数、获赞数。
- [TikTok 用户作品](https://dataxapi.com/zh/apis/tiktok/users/videos/list.md)：按账号名取一页 TikTok 用户发布的视频，每页 10 条：文案、互动数、发布时间、封面和播放地址，可按最新或最热排。
- [TikTok 视频评论](https://dataxapi.com/zh/apis/tiktok/videos/comments/list.md)：按视频编号或链接取一页 TikTok 评论，每页 50 条：正文、评论者和评论者账号的国家或地区、点赞数、回复数、发布时间。
- [TikTok 视频详情](https://dataxapi.com/zh/apis/tiktok/videos/get.md)：按视频编号或链接取一条 TikTok 视频：文案、作者、点赞评论分享收藏播放数、封面和播放地址。
- [TikTok 视频搜索](https://dataxapi.com/zh/apis/tiktok/videos/search.md)：按关键词搜索 TikTok 视频，每页 30 条，可按相关度、点赞数或发布时间排，可限定发布时间。
- [TikTok 视频字幕](https://dataxapi.com/zh/apis/tiktok/videos/transcript/get.md)：按视频编号或链接取 TikTok 视频里说的话：全文和带时间的分段，可用 lang 指定字幕语言。
- [TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get.md)：按商品编号取 TikTok Shop 美国站的一件商品：标题、文字说明、图片、评分、评价数、已售件数，店铺和它的评分、粉丝数、在售商品数，商品页上显示的价格和运费。页面价比店铺列表和搜索里的价格高约一个运费，列表价用商品搜索取。
- [TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list.md)：按商品编号取 TikTok Shop 美国站这件商品排在最前的 10 条买家评价：正文、评分、时间、买的规格、晒图。
- [TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search.md)：按搜索词取 TikTok Shop 美国站的商品：标题、现价和原价、评分、已售件数、店铺。
- [TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list.md)：按店铺编号取一页这家 TikTok Shop 美国站店铺在售的商品：标题、现价和原价、评分、评价数、已售件数。
- [TikTok 用户粉丝列表](https://dataxapi.com/zh/apis/tiktok/users/followers/list.md)：按账号名取一页关注该 TikTok 用户的账号，每页 50 个，从最新关注的开始：账号名、显示名、简介、粉丝数、关注数、作品数、获赞数，以及账号的国家或地区和语言，可看粉丝分布。
- [TikTok 热门话题标签](https://dataxapi.com/zh/apis/tiktok/trends/list.md)：取 TikTok 某个国家最近 7 天或 30 天的热门话题标签前 20 名：名次、标签名、编号、播放数、发布的视频数。
- [TikTok 用户关注列表](https://dataxapi.com/zh/apis/tiktok/users/following/list.md)：按账号名取一页这个 TikTok 用户关注的账号，每页 20 个，可往后翻：账号名、显示名、头像、注册时间、粉丝数、关注数、作品数、获赞数、账号的国家或地区。
- [TikTok 推荐流视频](https://dataxapi.com/zh/apis/tiktok/videos/trending.md)：按国家或地区取一批 TikTok“推荐”（For You）页上推给这个国家用户的视频，约 16 条，不翻页：文案、作者、播放点赞评论分享收藏数、发布时间、时长、话题标签、封面和视频地址。是推荐流的一次抽样，每次不同，不是排行榜。
- [TikTok 音乐详情](https://dataxapi.com/zh/apis/tiktok/music/get.md)：按声音（音乐）编号或音乐页链接取一首 TikTok 声音：名字、作者、时长、专辑、封面，以及 TikTok 计的用它发布的视频数。可以是曲库里的歌，也可以是某条视频的原声。
- [TikTok 音乐下的视频](https://dataxapi.com/zh/apis/tiktok/music/videos/list.md)：按声音（音乐）编号或音乐页链接取一页用这个声音发布的 TikTok 视频，即音乐页上列的视频，一页约 12 条，可往后翻：文案、作者、播放点赞评论分享收藏数、发布时间、时长、话题标签、封面和视频地址。
- [TikTok 无水印视频下载地址](https://dataxapi.com/zh/apis/tiktok/videos/media/get.md)：给一条 TikTok 视频或图文的编号或链接，返回它的全部文件地址：无水印视频的各档清晰度（带宽高、编码、码率、大小和过期时间）、封面、背景音乐，图文另给每张图片。签名里写了过期时间的都给出 expires_at，过期了再调一次即可。
- [TikTok Shop 类目列表](https://dataxapi.com/zh/apis/tiktok/shop/categories/list.md)：一次取某个站点的整棵 TikTok Shop 类目树：类目编号、名称和上级类目。
- [TikTok Shop 类目商品](https://dataxapi.com/zh/apis/tiktok/shop/categories/products/list.md)：按站点和类目编号列出 TikTok Shop 商品：销量、价格、店铺和图片。
- [TikTok Shop 达人带货数据](https://dataxapi.com/zh/apis/tiktok/shop/creators/get.md)：用账号名查一个 TikTok 达人的橱窗：粉丝数、带货商品数和累计售出件数。
- [TikTok Shop 达人橱窗商品](https://dataxapi.com/zh/apis/tiktok/shop/creators/products/list.md)：用账号名列出一个 TikTok 达人橱窗里的商品：标题、价格、图片和店铺编号。
- [TikTok Shop 搜索联想词](https://dataxapi.com/zh/apis/tiktok/shop/keywords/related.md)：输入一个词，取 TikTok Shop 美国站搜索框给出的联想词和顺序。
- [TikTok Shop 商品规格价格](https://dataxapi.com/zh/apis/tiktok/shop/products/skus/list.md)：用商品号列出 TikTok Shop 美国站商品的每个规格的编号、单价和币种。
- [TikTok Shop 热销榜](https://dataxapi.com/zh/apis/tiktok/shop/products/trending.md)：按站点取 TikTok Shop 热销商品：销量、价格、店铺和图片，支持马来西亚、泰国、菲律宾、新加坡、越南。
- [TikTok 达人粉丝国家分布](https://dataxapi.com/zh/apis/tiktok/users/audience/metrics.md)：用账号名查一个 TikTok 达人的受众分布在哪些国家、各占多少。
- [TikTok 账号所属地区](https://dataxapi.com/zh/apis/tiktok/users/region/get.md)：用账号名查 TikTok 上登记的账号地区代码。
- [TikTok 话题榜历史快照](https://dataxapi.com/zh/apis/tiktok/trends/history/list.md)：按国家和行业查每日话题榜，每份最多三个话题，名次可能不连续。存档始于 2026-12-03，部分日期或行业缺失。7、30、90 天是每份榜的统计周期。每页最多 50 份，空页不收费。

## 接口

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

## 调用前要知道的

- **每页条数**：列表每页 3 到 1000 条，各接口不同。26 个列表里有 14 个能翻页：把 `page.next_cursor` 作为 `cursor` 传回，每一页是一次单独的调用。其余只有一页。
- **给不了的字段**：39 个接口里有 29 个填不满它返回的对象。每个接口的页面列出了给不了哪些，每次返回也在 `meta.unavailable` 里再写一遍：缺的字段不会被悄悄写成 0。
- **对象不存在时读起来像空结果**：TikTok 评论回复、TikTok 视频评论、TikTok Shop 商品评价：对象不存在和对象下面没有东西分不出来，所以返回空结果而不是 404。
- **预览结构**：有 23 个接口返回的是预览结构，字段还可能调整；其余返回统一的结构，所有平台都一样。

## 调用结果不对时先看这里

- **账号用账号名**：用户作品和粉丝用不带 @ 的账号名；话题作品用不带 # 的话题名。
- **只收长链接**：视频相关的接口用视频编号或长链接（tiktok.com/@账号名/video/编号），短链不收。
- **广告库和热门广告是两回事**：广告库是在欧洲投放过的广告的公开记录；热门广告是表现好的广告榜单，一次看一个国家（不写是美国），没有投放日期。
- **商城：美国站，只有第一页**：商城接口只覆盖美国站。商品详情不带价格，价格看商品搜索。商品搜索和商品评价都只给第一页，评价是前 10 条。
- **不是每条视频都有字幕**：没有字幕的视频按不存在返回，不扣费；不存在的视频编号也是同样的结果。

## 常见问题

### 通过 API 能拿到 TikTok 的哪些数据？

39 个接口：视频、话题、用户、评论、广告库、创意中心、TikTok Shop。每个接口的页面写明参数、返回字段，并附一份录制的真实返回。

### 怎么调用 TikTok API？

注册拿一把 Key，放进请求头 `Authorization: Bearer <key>`，按接口的地址发请求，比如 `GET https://api.dataxapi.com/v1/tiktok/ads/search`。也可以把 DataXAPI 接进 Claude、Cursor 或 ChatGPT（MCP），用一句话让 AI 去调。注册可免费试用，不用绑卡。

### TikTok 接口的返回给 AI 用，占多少 token？

TikTok 的 18 个接口各取一份录制的真实返回，平台原始 JSON 合计 228.6 万 token，AI 通过 DataXAPI 的 MCP 读到的只有 3.5 万 token，少 98%；直接调接口拿到的 JSON 也少 97%（2026-11-06 统计）。所有平台同一套字段名，用 fields 还能只取你要的字段。

### TikTok API 怎么收费？

按次收费，没有订阅。一次 $0.0010 起，每个接口的页面写明自己的价格。拿到数据才扣费，失败不收。

### 需要 TikTok 账号或 Cookie 吗？

不需要。你只拿一把 DataXAPI 的 Key：不用登录 TikTok，不用 Cookie，也不用养设备。接口只返回公开可见的数据。

### 数据是实时的吗？

每次调用都当场去 TikTok 取，`meta.fetched_at` 写明取到的时间。结果保留 24 小时，带同一个 `Idempotency-Key` 重试不会再扣一次。

### TikTok 改版了怎么办？

调用失败不管什么原因都不扣费。被暂停的接口返回 `capability_paused`，同样不扣费；`GET /v1/catalog/status` 写着现在哪些能用。

## 怎么做和常见问题

- [如何用 Python 批量获取 TikTok 评论](https://dataxapi.com/zh/guides/tiktok-comments-python.md)
- [如何把 TikTok 视频转成文字](https://dataxapi.com/zh/guides/tiktok-video-transcript.md)
- [如何搜索 TikTok Shop 商品并获取评价](https://dataxapi.com/zh/guides/tiktok-shop-product-reviews.md)
- [ChatGPT 能读 TikTok 吗？](https://dataxapi.com/zh/answers/can-chatgpt-read-tiktok.md)
- [TikTok 评论怎么导出 CSV（2026）](https://dataxapi.com/zh/answers/export-tiktok-comments-csv.md)
- [TikTok 广告资料库怎么批量查（2026）](https://dataxapi.com/zh/answers/tiktok-ad-library-bulk-search.md)
- [社媒接口返回太长，AI 上下文被塞满、token 烧得快怎么办？](https://dataxapi.com/zh/answers/api-response-too-many-tokens.md)
- [社媒数据接口给 AI 用要多少 token？每个接口逐个实测（2026）](https://dataxapi.com/zh/answers/social-media-api-token-benchmark.md)
- [给 AI 和 agent 用的TikTok数据接口：返回省 token、Claude 和 Cursor 直接调（2026）](https://dataxapi.com/zh/answers/tiktok-api-for-ai-agents.md)
- [TikTok 账号的粉丝来自哪些国家？粉丝国家和语言分布怎么查（2026）](https://dataxapi.com/zh/answers/tiktok-follower-countries.md)
- [不要卖家授权，怎么用 API 取 TikTok Shop 的商品数据？（2026）](https://dataxapi.com/zh/answers/tiktok-shop-product-data-api.md)

## 开源工具（GitHub）

- [接口示例代码](https://github.com/data-x-api/tiktok-api)
- [按关键词批量导出帖子和评论](https://github.com/data-x-api/social-media-export)
- [同行早报：每天盯账号和关键词](https://github.com/data-x-api/social-media-monitor)
- [批量视频转文字](https://github.com/data-x-api/bulk-video-transcripts)
- [找低粉爆款](https://github.com/data-x-api/viral-video-finder)
- [查竞品在投什么广告](https://github.com/data-x-api/competitor-ads-finder)

---

怎么调用、怎么计费、怎么处理报错，所有接口都一样：https://dataxapi.com/zh/llms.txt

最后核对于 2026-12-28 15:23 UTC。目录修订号 1de0c4eb5998179e。 [网页版](https://dataxapi.com/zh/apis/tiktok/)
