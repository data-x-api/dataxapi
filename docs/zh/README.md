# DataXAPI 中文接口文档目录

每个接口一页：参数、返回字段、价格和一段录下来的真实返回。点下面的接口名打开这个仓库里的那一页；同样的内容也在 [dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-dataxapi)。

这里还有：[`apis.md`](apis.md)（全部接口一页看完）、[`llms.txt`](llms.txt)（给模型读的索引）、[`agents.md`](agents.md)（AI 怎么自己接上）、[`mcp.md`](mcp.md)（MCP 服务器）、[`docs/objects/`](docs/objects/)（各平台相同的返回结构）。English: [`../`](../README.md).

<!-- tasks:start -->
## 按任务找教程

每篇都有能直接复制的脚本、命令或配置，还有总价。电商、AI 回答、搜索、应用评价的入口也在[全部任务](guides/README.md)里。

- [每天盯同行的小红书、抖音、公众号：谁发了新的，哪条在涨，推到飞书、企业微信、钉钉](guides/watch-competitors-on-xiaohongshu-douyin-wechat.md)
- [小红书、B 站、抖音、快手视频批量转文字：贴一批链接，或给一个博主，一次拿到全部文案](guides/video-to-text-xiaohongshu-bilibili-douyin.md)
- [wewe-rss 失效了，公众号还能怎么订阅：转成 RSS，更新推到飞书](guides/wechat-to-rss-and-feishu.md)
- [一次拿到抖音、微博、知乎、B 站、小红书、快手的热榜，存成一张表](guides/hot-lists-to-one-table.md)
- [怎么查以前某一天的微博热搜？历史榜单免费下载，也能查一个话题哪天上过榜](answers/weibo-hot-search-history.md)
- [导出一个 Instagram 账号的帖子，连评论一起](guides/export-instagram-posts-and-comments.md)
- [抖音、小红书、微信的官方开放平台各能拿到什么、拿不到什么、要什么资质](answers/official-open-platforms.md)
- [各平台官方 API 要多少钱？X、YouTube、Reddit、TikTok、Instagram、知乎、微博、公众号、小红书一张表](answers/official-api-pricing.md)
- [MediaCrawler 停更删库了，用什么代替？小红书、抖音、B 站、微博一条命令搜内容带评论](answers/mediacrawler-discontinued-what-to-use.md)
- [批量导出一条微博的评论：正文、点赞、时间、IP 属地存成 CSV](guides/export-weibo-comments.md)
- [把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian 或知识库](guides/save-wechat-articles-to-markdown.md)
- [知乎文章转 Markdown：贴链接批量存成文件，不用登录](guides/zhihu-article-to-markdown.md)
- [批量下载 YouTube 字幕：按频道或链接导出 txt 和 srt，不怕 IP 被封](guides/youtube-transcripts-bulk.md)
- [youtube-transcript-api 报 RequestBlocked、IpBlocked 怎么办？本地能跑、服务器上取不到字幕](answers/youtube-transcript-api-blocked.md)
- [导出 B 站视频弹幕：给 BV 号，存成 CSV](guides/export-bilibili-danmaku.md)
- [查一个视频号的直播回放：标题、时长、点赞和转发，导出成表](guides/wechat-channels-live-replays.md)
- [批量查达人报价和数据：星图、蒲公英一次查一批博主](guides/creator-rates-xingtu-pgy.md)
- [蝉妈妈、千瓜、新榜、飞瓜、灰豚有没有 API？没有的话怎么拿到同类数据](answers/chanmama-qiangua-newrank-feigua-huitun-api.md)
- [Dify、扣子、n8n 里怎么接小红书、抖音、公众号数据](guides/social-data-in-dify-coze-n8n.md)
- [给 AI 助手接数据：同一个任务，WorkBuddy、Claude Code、Cursor、DeepSeek Harness 里怎么说、花多少](guides/data-for-ai-assistants.md)
- [怎么批量查淘宝、京东、1688、闲鱼的商品价格，每天盯竞品涨跌](guides/price-monitoring-taobao-jd-1688-xianyu.md)
- [查抖音商城商品的销量和价格，导出差评](guides/douyin-product-sales-and-reviews.md)
- [批量导出亚马逊评论：能取多少条，怎么取](guides/export-amazon-reviews.md)
- [怎么知道品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了哪些网页](guides/is-my-brand-recommended-by-ai.md)
- [必应搜索 API 停了用什么替代？Google 搜索结果接口怎么选](answers/bing-search-api-alternative.md)
- [App Store 和 Google Play 的用户评价怎么批量导出，按版本看差评](guides/export-app-store-google-play-reviews.md)
<!-- tasks:end -->

<!-- answers:start -->
## 按问题、数据类型和客户端找

- [常见问题](answers/README.md)：257 篇，小红书、抖音、公众号、视频号等平台能取什么、怎么取、多少钱
- [数据类型](data-types/README.md)：[评论接口](data-types/comments.md)、[达人报价和数据接口](data-types/creators.md)、[热榜和关键词指数接口](data-types/trends.md)、[视频转文字接口](data-types/transcripts.md)、[按关键词搜内容的接口](data-types/search.md)、[一个账号发过什么](data-types/account-posts.md)、[竞品广告查询接口](data-types/ads.md)、[商品、价格和评价接口](data-types/products.md)、[AI 回答接口](data-types/ai-answers.md)
- [对比和选型](compare/README.md)：20 篇，官方接口、爬虫、订阅工具和按次接口怎么选
- [技能](skills/README.md)：[账号体检](skills/account-audit.md)、[广告素材拆解](skills/ads.md)、[评论与口碑](skills/comments.md)、[竞品账号监测](skills/competitors.md)、[博主视频转文字](skills/creator-transcripts.md)、[找号与达人筛选](skills/creators.md)、[关键词搜索与提及](skills/mentions.md)、[商品与评价](skills/products.md)、[视频转文字](skills/transcripts.md)、[热点与选题](skills/trends.md)、[爆款拆解](skills/viral.md)
- [接进 AI 和工作流](integrations/README.md)：[Antigravity](integrations/antigravity.md)、[ChatGPT](integrations/chatgpt.md)、[Cherry Studio](integrations/cherry-studio.md)、[Claude Code](integrations/claude-code.md)、[Claude](integrations/claude.md)、[Codex](integrations/codex.md)、[扣子 Coze](integrations/coze.md)、[Cursor](integrations/cursor.md)、[DeepSeek Harness](integrations/deepseek-harness.md)、[Dify](integrations/dify.md)、[豆包](integrations/doubao.md)、[飞书](integrations/feishu.md)、[n8n](integrations/n8n.md)、[千问办公](integrations/qwenwork.md)、[Trae](integrations/trae.md)、[WorkBuddy](integrations/workbuddy.md)
<!-- answers:end -->

## 平台

| 平台 | 接口数 | 平台页 |
|---|---:|---|
| [微信公众号 API](#微信公众号-api) | 11 | [`apis/wechat_mp.md`](apis/wechat_mp.md) |
| [微信视频号 API](#微信视频号-api) | 17 | [`apis/wechat_channels.md`](apis/wechat_channels.md) |
| [微信搜一搜 API](#微信搜一搜-api) | 7 | [`apis/wechat.md`](apis/wechat.md) |
| [小红书 API](#小红书-api) | 42 | [`apis/xiaohongshu.md`](apis/xiaohongshu.md) |
| [抖音 API](#抖音-api) | 56 | [`apis/douyin.md`](apis/douyin.md) |
| [TikTok API](#tiktok-api) | 39 | [`apis/tiktok.md`](apis/tiktok.md) |
| [Google 搜索 API](#google-搜索-api) | 27 | [`apis/google_search.md`](apis/google_search.md) |
| [Instagram API](#instagram-api) | 21 | [`apis/instagram.md`](apis/instagram.md) |
| [X（推特）API](#x推特api) | 21 | [`apis/x.md`](apis/x.md) |
| [微博 API](#微博-api) | 19 | [`apis/weibo.md`](apis/weibo.md) |
| [知乎 API](#知乎-api) | 19 | [`apis/zhihu.md`](apis/zhihu.md) |
| [B站 API](#b站-api) | 14 | [`apis/bilibili.md`](apis/bilibili.md) |
| [LinkedIn API](#linkedin-api) | 13 | [`apis/linkedin.md`](apis/linkedin.md) |
| [Reddit API](#reddit-api) | 13 | [`apis/reddit.md`](apis/reddit.md) |
| [YouTube API](#youtube-api) | 13 | [`apis/youtube.md`](apis/youtube.md) |
| [Facebook API](#facebook-api) | 12 | [`apis/facebook.md`](apis/facebook.md) |
| [快手 API](#快手-api) | 11 | [`apis/kuaishou.md`](apis/kuaishou.md) |
| [网页抓取 API](#网页抓取-api) | 10 | [`apis/web.md`](apis/web.md) |
| [SEO 数据 API](#seo-数据-api) | 9 | [`apis/seo.md`](apis/seo.md) |
| [亚马逊 API](#亚马逊-api) | 8 | [`apis/amazon.md`](apis/amazon.md) |
| [1688 API](#1688-api) | 7 | [`apis/alibaba_1688.md`](apis/alibaba_1688.md) |
| [Meta 广告库 API](#meta-广告库-api) | 7 | [`apis/meta.md`](apis/meta.md) |
| [今日头条](#今日头条) | 7 | — |
| [Google 广告 API](#google-广告-api) | 5 | [`apis/google.md`](apis/google.md) |
| [Google 地图](#google-地图) | 5 | — |
| [Naver](#naver) | 5 | — |
| [Threads API](#threads-api) | 5 | [`apis/threads.md`](apis/threads.md) |
| [Ahrefs API](#ahrefs-api) | 4 | [`apis/ahrefs.md`](apis/ahrefs.md) |
| [必应](#必应) | 4 | — |
| [文心回答 API](#文心回答-api) | 4 | [`apis/ernie.md`](apis/ernie.md) |
| [京东 API](#京东-api) | 4 | [`apis/jd.md`](apis/jd.md) |
| [千问回答 API](#千问回答-api) | 4 | [`apis/qwen.md`](apis/qwen.md) |
| [闲鱼 API](#闲鱼-api) | 4 | [`apis/xianyu.md`](apis/xianyu.md) |
| [速卖通 API](#速卖通-api) | 3 | [`apis/aliexpress.md`](apis/aliexpress.md) |
| [App Store API](#app-store-api) | 3 | [`apis/app_store.md`](apis/app_store.md) |
| [百度搜索和 AI 回答 API](#百度搜索和-ai-回答-api) | 3 | [`apis/baidu.md`](apis/baidu.md) |
| [DeepSeek 回答 API](#deepseek-回答-api) | 3 | [`apis/deepseek.md`](apis/deepseek.md) |
| [豆包回答 API](#豆包回答-api) | 3 | [`apis/doubao.md`](apis/doubao.md) |
| [Google Play API](#google-play-api) | 3 | [`apis/google_play.md`](apis/google_play.md) |
| [Similarweb API](#similarweb-api) | 3 | [`apis/similarweb.md`](apis/similarweb.md) |
| [Telegram API](#telegram-api) | 3 | [`apis/telegram.md`](apis/telegram.md) |
| [Airbnb API](#airbnb-api) | 2 | [`apis/airbnb.md`](apis/airbnb.md) |
| [阿里巴巴国际站](#阿里巴巴国际站) | 2 | — |
| [ChatGPT 网页版回答 API](#chatgpt-网页版回答-api) | 2 | [`apis/chatgpt.md`](apis/chatgpt.md) |
| [Claude](#claude) | 2 | — |
| [企业数据](#企业数据) | 2 | — |
| [豆瓣](#豆瓣) | 2 | — |
| [eBay API](#ebay-api) | 2 | [`apis/ebay.md`](apis/ebay.md) |
| [Etsy API](#etsy-api) | 2 | [`apis/etsy.md`](apis/etsy.md) |
| [G2](#g2) | 2 | — |
| [Grok](#grok) | 2 | — |
| [Indeed API](#indeed-api) | 2 | [`apis/indeed.md`](apis/indeed.md) |
| [Meta AI](#meta-ai) | 2 | — |
| [Perplexity 回答 API](#perplexity-回答-api) | 2 | [`apis/perplexity.md`](apis/perplexity.md) |
| [拼多多 API](#拼多多-api) | 2 | [`apis/pinduoduo.md`](apis/pinduoduo.md) |
| [Pinterest API](#pinterest-api) | 2 | [`apis/pinterest.md`](apis/pinterest.md) |
| [夸克](#夸克) | 2 | — |
| [Semrush API](#semrush-api) | 2 | [`apis/semrush.md`](apis/semrush.md) |
| [Shopee API](#shopee-api) | 2 | [`apis/shopee.md`](apis/shopee.md) |
| [淘宝 API](#淘宝-api) | 2 | [`apis/taobao.md`](apis/taobao.md) |
| [Temu API](#temu-api) | 2 | [`apis/temu.md`](apis/temu.md) |
| [腾讯元宝回答 API](#腾讯元宝回答-api) | 2 | [`apis/yuanbao.md`](apis/yuanbao.md) |
| [Zillow API](#zillow-api) | 2 | [`apis/zillow.md`](apis/zillow.md) |
| [蚂蚁阿福](#蚂蚁阿福) | 1 | — |
| [AI 提问量](#ai-提问量) | 1 | — |
| [必应国内版](#必应国内版) | 1 | — |
| [Brave](#brave) | 1 | — |
| [Copilot 回答 API](#copilot-回答-api) | 1 | [`apis/copilot.md`](apis/copilot.md) |
| [得物](#得物) | 1 | — |
| [DuckDuckGo](#duckduckgo) | 1 | — |
| [Gemini 回答 API](#gemini-回答-api) | 1 | [`apis/gemini.md`](apis/gemini.md) |
| [Glassdoor](#glassdoor) | 1 | — |
| [GPT Image](#gpt-image) | 1 | — |
| [海螺](#海螺) | 1 | — |
| [红果短剧](#红果短剧) | 1 | — |
| [Kimi](#kimi) | 1 | — |
| [可灵](#可灵) | 1 | — |
| [MAGI](#magi) | 1 | — |
| [秘塔](#秘塔) | 1 | — |
| [Nano Banana](#nano-banana) | 1 | — |
| [PixVerse](#pixverse) | 1 | — |
| [即梦视频](#即梦视频) | 1 | — |
| [即梦图片](#即梦图片) | 1 | — |
| [Shopify](#shopify) | 1 | — |
| [讯飞星火](#讯飞星火) | 1 | — |
| [百度贴吧 API](#百度贴吧-api) | 1 | [`apis/tieba.md`](apis/tieba.md) |
| [Tripadvisor](#tripadvisor) | 1 | — |
| [Trustpilot](#trustpilot) | 1 | — |
| [Upwork](#upwork) | 1 | — |
| [沃尔玛](#沃尔玛) | 1 | — |
| [万相](#万相) | 1 | — |
| [雅虎](#雅虎) | 1 | — |
| [Yelp](#yelp) | 1 | — |
| [智谱](#智谱) | 1 | — |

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
| [微信公众号十万加爆款文章榜 API](apis/wechat_mp/articles/top_reads/list.md) | `wechat_mp.articles.top_reads.list` | $0.0120 / 次 |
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
| [微信搜一搜 AI 回答（测试中）API](apis/wechat/ai_search/get.md) | `wechat.ai_search.get` | $0.25356 / 次 |
| [微信搜一搜综合搜索（备用版）API](apis/wechat/backup/posts/search.md) | `wechat.backup.posts.search` | $0.1 / 次 |
| [微信指数 API](apis/wechat/index/keywords/history.md) | `wechat.index.keywords.history` | $0.1 / 次 |
| [微信搜一搜推荐词 API](apis/wechat/keywords/related.md) | `wechat.keywords.related` | $0.1 / 次 |
| [微信小程序搜索 API](apis/wechat/miniprograms/search.md) | `wechat.miniprograms.search` | $0.1 / 次 |
| [微信搜一搜综合搜索 API](apis/wechat/posts/search.md) | `wechat.posts.search` | $0.0200 / 次 |

## 小红书 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [小红书点点 App 回答 API](apis/xiaohongshu/app/diandian/get.md) | `xiaohongshu.app.diandian.get` | $0.25356 / 次 |
| [小红书评论回复 API](apis/xiaohongshu/comments/replies/list.md) | `xiaohongshu.comments.replies.list` | $0.0200 / 次 |
| [小红书点点网页版回答 API](apis/xiaohongshu/diandian/get.md) | `xiaohongshu.diandian.get` | $0.12684 / 次 |
| [小红书图片搜索 API](apis/xiaohongshu/images/search.md) | `xiaohongshu.images.search` | $0.0200 / 次 |
| [小红书搜索框联想词 API](apis/xiaohongshu/keywords/related.md) | `xiaohongshu.keywords.related` | $0.0200 / 次 |
| [小红书低粉黑马爆文榜 API](apis/xiaohongshu/notes/breakout/list.md) | `xiaohongshu.notes.breakout.list` | $0.0150 / 次 |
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
| [小红书蒲公英关键词大盘 API](apis/xiaohongshu/pgy/keywords/metrics.md) | `xiaohongshu.pgy.keywords.metrics` | $0.0450 / 次 |
| [小红书蒲公英关联词 API](apis/xiaohongshu/pgy/keywords/related.md) | `xiaohongshu.pgy.keywords.related` | $0.0400 / 次 |
| [小红书蒲公英直播买手搜索 API](apis/xiaohongshu/pgy/live_creators/search.md) | `xiaohongshu.pgy.live_creators.search` | $0.0450 / 次 |
| [小红书蒲公英笔记数据 API](apis/xiaohongshu/pgy/notes/get.md) | `xiaohongshu.pgy.notes.get` | $0.0400 / 次 |
| [小红书蒲公英内容广场热门笔记 API](apis/xiaohongshu/pgy/notes/trending.md) | `xiaohongshu.pgy.notes.trending` | $0.0400 / 次 |
| [小红书蒲公英内容广场搜索 API](apis/xiaohongshu/pgy/posts/search.md) | `xiaohongshu.pgy.posts.search` | $0.0350 / 次 |
| [小红书商品详情 API](apis/xiaohongshu/shop/products/get.md) | `xiaohongshu.shop.products.get` | $0.0200 / 次 |
| [小红书商品评价 API](apis/xiaohongshu/shop/products/reviews/list.md) | `xiaohongshu.shop.products.reviews.list` | $0.0200 / 次 |
| [小红书商品搜索 API](apis/xiaohongshu/shop/products/search.md) | `xiaohongshu.shop.products.search` | $0.0200 / 次 |
| [小红书店铺详情 API](apis/xiaohongshu/shop/sellers/get.md) | `xiaohongshu.shop.sellers.get` | $0.0450 / 次 |
| [小红书店铺在售商品 API](apis/xiaohongshu/shop/sellers/products/list.md) | `xiaohongshu.shop.sellers.products.list` | $0.0450 / 次 |
| [小红书话题详情 API](apis/xiaohongshu/topics/get.md) | `xiaohongshu.topics.get` | $0.0200 / 次 |
| [小红书话题笔记 API](apis/xiaohongshu/topics/notes/list.md) | `xiaohongshu.topics.notes.list` | $0.0200 / 次 |
| [小红书热点 API](apis/xiaohongshu/trends/list.md) | `xiaohongshu.trends.list` | $0.0200 / 次 |
| [小红书用户资料 API](apis/xiaohongshu/users/get.md) | `xiaohongshu.users.get` | $0.0200 / 次 |
| [小红书用户笔记 API](apis/xiaohongshu/users/notes/list.md) | `xiaohongshu.users.notes.list` | $0.0200 / 次 |
| [小红书用户搜索 API](apis/xiaohongshu/users/search.md) | `xiaohongshu.users.search` | $0.0200 / 次 |
| [小红书视频笔记详情（视频地址和字幕）API](apis/xiaohongshu/videos/get.md) | `xiaohongshu.videos.get` | $0.0200 / 次 |
| [小红书无水印视频下载地址（各档清晰度和字幕）API](apis/xiaohongshu/videos/media/get.md) | `xiaohongshu.videos.media.get` | $0.0200 / 次 |
| [小红书视频转文字（文案提取、逐字稿）API](apis/xiaohongshu/videos/transcript/get.md) | `xiaohongshu.videos.transcript.get` | $0.0200 / 次，识别另按分钟 |
| [小红书点点网页版回答与截图 API](apis/xiaohongshu/web/diandian/get.md) | `xiaohongshu.web.diandian.get` | $0.25356 / 次 |

## 抖音 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [抖音 AI 搜索回答 API](apis/douyin/ai_search/get.md) | `douyin.ai_search.get` | $0.03036 / 次 |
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
| [抖音巨量算数实时热点 API](apis/douyin/index/trends/list.md) | `douyin.index.trends.list` | $0.0020 / 次 |
| [抖音巨量算数关键词热门视频 API](apis/douyin/index/videos/search.md) | `douyin.index.videos.search` | $0.0020 / 次 |
| [抖音搜索框联想词 API](apis/douyin/keywords/related.md) | `douyin.keywords.related` | $0.0200 / 次 |
| [抖音直播间状态 API](apis/douyin/live/rooms/get.md) | `douyin.live.rooms.get` | $0.0020 / 次 |
| [抖音直播搜索 API](apis/douyin/lives/search.md) | `douyin.lives.search` | $0.0200 / 次 |
| [抖音音乐详情（背景音乐 MP3 和使用人数）API](apis/douyin/music/get.md) | `douyin.music.get` | $0.0020 / 次 |
| [抖音音乐搜索 API](apis/douyin/music/search.md) | `douyin.music.search` | $0.0200 / 次 |
| [抖音商品详情 API](apis/douyin/shop/products/get.md) | `douyin.shop.products.get` | $0.0250 / 次 |
| [抖音商品评价 API](apis/douyin/shop/products/reviews/list.md) | `douyin.shop.products.reviews.list` | $0.0250 / 次 |
| [抖音商品搜索 API](apis/douyin/shop/products/search.md) | `douyin.shop.products.search` | $0.0250 / 次 |
| [抖音同款音乐作品 API](apis/douyin/tracks/videos/list.md) | `douyin.tracks.videos.list` | $0.0020 / 次 |
| [抖音热词上榜历史 API](apis/douyin/trends/history/list.md) | `douyin.trends.history.list` | $0.0020 / 次 |
| [抖音热榜 API](apis/douyin/trends/list.md) | `douyin.trends.list` | $0.0020 / 次 |
| [抖音批量作者资料 API](apis/douyin/users/batch/get.md) | `douyin.users.batch.get` | $0.00115 / 条 |
| [抖音用户资料 API](apis/douyin/users/get.md) | `douyin.users.get` | $0.0020 / 次 |
| [抖音达人互动与粉丝趋势 API](apis/douyin/users/history.md) | `douyin.users.history` | $0.0020 / 次 |
| [抖音用户搜索 API](apis/douyin/users/search.md) | `douyin.users.search` | $0.0020 / 次 |
| [抖音用户视频 API](apis/douyin/users/videos/list.md) | `douyin.users.videos.list` | $0.0020 / 次 |
| [抖音批量作品详情 API](apis/douyin/videos/batch/get.md) | `douyin.videos.batch.get` | $0.00115 / 条 |
| [抖音热门视频评论关键词 API](apis/douyin/videos/comment_keywords/list.md) | `douyin.videos.comment_keywords.list` | $0.0025 / 次 |
| [抖音视频评论 API](apis/douyin/videos/comments/list.md) | `douyin.videos.comments.list` | $0.0020 / 次 |
| [抖音视频详情 API](apis/douyin/videos/get.md) | `douyin.videos.get` | $0.0020 / 次 |
| [抖音热门视频点赞者省份分布 API](apis/douyin/videos/like_provinces/list.md) | `douyin.videos.like_provinces.list` | $0.0030 / 次 |
| [抖音无水印视频和图片下载地址 API](apis/douyin/videos/media/get.md) | `douyin.videos.media.get` | $0.0020 / 次 |
| [抖音视频播放量 API](apis/douyin/videos/metrics.md) | `douyin.videos.metrics` | $0.0020 / 次 |
| [抖音相关视频 API](apis/douyin/videos/related.md) | `douyin.videos.related` | $0.0020 / 次 |
| [抖音视频搜索 API](apis/douyin/videos/search.md) | `douyin.videos.search` | $0.0200 / 次 |
| [抖音视频转文字（文案提取、逐字稿）API](apis/douyin/videos/transcript/get.md) | `douyin.videos.transcript.get` | $0.0020 / 次，识别另按分钟 |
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
| [TikTok Shop 类目列表 API](apis/tiktok/shop/categories/list.md) | `tiktok.shop.categories.list` | $0.0020 / 次 |
| [TikTok Shop 类目商品 API](apis/tiktok/shop/categories/products/list.md) | `tiktok.shop.categories.products.list` | $0.0020 / 次 |
| [TikTok Shop 达人带货数据 API](apis/tiktok/shop/creators/get.md) | `tiktok.shop.creators.get` | $0.0015 / 次 |
| [TikTok Shop 达人橱窗商品 API](apis/tiktok/shop/creators/products/list.md) | `tiktok.shop.creators.products.list` | $0.0025 / 次 |
| [TikTok Shop 搜索联想词 API](apis/tiktok/shop/keywords/related.md) | `tiktok.shop.keywords.related` | $0.0020 / 次 |
| [TikTok Shop 商品详情 API](apis/tiktok/shop/products/get.md) | `tiktok.shop.products.get` | $0.0020 / 次 |
| [TikTok Shop 商品评价 API](apis/tiktok/shop/products/reviews/list.md) | `tiktok.shop.products.reviews.list` | $0.0020 / 次 |
| [TikTok Shop 商品搜索 API](apis/tiktok/shop/products/search.md) | `tiktok.shop.products.search` | $0.0020 / 次 |
| [TikTok Shop 商品规格价格 API](apis/tiktok/shop/products/skus/list.md) | `tiktok.shop.products.skus.list` | $0.0020 / 次 |
| [TikTok Shop 热销榜 API](apis/tiktok/shop/products/trending.md) | `tiktok.shop.products.trending` | $0.0020 / 次 |
| [TikTok Shop 店铺商品 API](apis/tiktok/shop/sellers/products/list.md) | `tiktok.shop.sellers.products.list` | $0.0020 / 次 |
| [TikTok 话题榜历史快照 API](apis/tiktok/trends/history/list.md) | `tiktok.trends.history.list` | $0.0020 / 次 |
| [TikTok 热门话题标签 API](apis/tiktok/trends/list.md) | `tiktok.trends.list` | $0.0020 / 次 |
| [TikTok 达人粉丝国家分布 API](apis/tiktok/users/audience/metrics.md) | `tiktok.users.audience.metrics` | $0.0350 / 次 |
| [TikTok 用户粉丝列表 API](apis/tiktok/users/followers/list.md) | `tiktok.users.followers.list` | $0.0020 / 次 |
| [TikTok 用户关注列表 API](apis/tiktok/users/following/list.md) | `tiktok.users.following.list` | $0.0020 / 次 |
| [TikTok 用户资料 API](apis/tiktok/users/get.md) | `tiktok.users.get` | $0.0020 / 次 |
| [TikTok 账号所属地区 API](apis/tiktok/users/region/get.md) | `tiktok.users.region.get` | $0.0025 / 次 |
| [TikTok 用户搜索 API](apis/tiktok/users/search.md) | `tiktok.users.search` | $0.0020 / 次 |
| [TikTok 用户作品 API](apis/tiktok/users/videos/list.md) | `tiktok.users.videos.list` | $0.0020 / 次 |
| [TikTok 视频评论 API](apis/tiktok/videos/comments/list.md) | `tiktok.videos.comments.list` | $0.0020 / 次 |
| [TikTok 视频详情 API](apis/tiktok/videos/get.md) | `tiktok.videos.get` | $0.0020 / 次 |
| [TikTok 无水印视频下载地址 API](apis/tiktok/videos/media/get.md) | `tiktok.videos.media.get` | $0.0020 / 次 |
| [TikTok 视频搜索 API](apis/tiktok/videos/search.md) | `tiktok.videos.search` | $0.0020 / 次 |
| [TikTok 视频字幕 API](apis/tiktok/videos/transcript/get.md) | `tiktok.videos.transcript.get` | $0.0020 / 次 |
| [TikTok 推荐流视频 API](apis/tiktok/videos/trending.md) | `tiktok.videos.trending` | $0.0015 / 次 |

## Google 搜索 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Google AI 模式回答（AI Mode）API](apis/google_search/ai_mode/get.md) | `google_search.ai_mode.get` | $0.00372 / 次 |
| [Google AI 概览（AI Overviews）API](apis/google_search/ai_overviews/get.md) | `google_search.ai_overviews.get` | $0.00192 / 次 |
| [Google 航班价格日历 API](apis/google_search/flights/calendar/list.md) | `google_search.flights.calendar.list` | $0.0030 / 次 |
| [Google 航班搜索 API](apis/google_search/flights/search.md) | `google_search.flights.search` | $0.0030 / 次 |
| [Google AI 概览（完整档）API](apis/google_search/full/ai_overviews/get.md) | `google_search.full.ai_overviews.get` | $0.00564 / 次 |
| [Google 搜索结果整页（SERP）API](apis/google_search/full/results/search.md) | `google_search.full.results.search` | $0.00138 / 次 |
| [Google 酒店详情与报价 API](apis/google_search/hotels/get.md) | `google_search.hotels.get` | $0.0030 / 次 |
| [Google 酒店搜索 API](apis/google_search/hotels/search.md) | `google_search.hotels.search` | $0.0030 / 次 |
| [Google 图片搜索 API](apis/google_search/images/search.md) | `google_search.images.search` | $0.0009 / 次 |
| [Google 职位搜索 API](apis/google_search/jobs/search.md) | `google_search.jobs.search` | $0.0020 / 次 |
| [Google 搜索热度对比 API](apis/google_search/keywords/comparison/list.md) | `google_search.keywords.comparison.list` | $0.0040 / 次 |
| [Google 搜索热度趋势 API](apis/google_search/keywords/history.md) | `google_search.keywords.history` | $0.0040 / 次 |
| [Google 搜索热度的地区分布 API](apis/google_search/keywords/regions/list.md) | `google_search.keywords.regions.list` | $0.0040 / 次 |
| [Google 搜索联想词 API](apis/google_search/keywords/related.md) | `google_search.keywords.related` | $0.0009 / 次 |
| [Google 趋势飙升关联词 API](apis/google_search/keywords/rising/list.md) | `google_search.keywords.rising.list` | $0.0040 / 次 |
| [Google 实时突发热词 API](apis/google_search/keywords/trending/list.md) | `google_search.keywords.trending.list` | $0.0040 / 次 |
| [Google 关键词月搜索量 API](apis/google_search/keywords/volume/get.md) | `google_search.keywords.volume.get` | $0.162 / 次 |
| [Google 以图搜图 API](apis/google_search/lens/search.md) | `google_search.lens.search` | $0.0015 / 次 |
| [Google 跳转链接还原 API](apis/google_search/links/list.md) | `google_search.links.list` | $0.00018 / 次 |
| [Google 本地商户结果 API](apis/google_search/local_results/search.md) | `google_search.local_results.search` | $0.0003 / 次 |
| [Google 新闻搜索 API](apis/google_search/news/search.md) | `google_search.news.search` | $0.0007 / 次 |
| [Google 专利搜索 API](apis/google_search/patents/search.md) | `google_search.patents.search` | $0.0009 / 次 |
| [Google 购物搜索 API](apis/google_search/products/search.md) | `google_search.products.search` | $0.0010 / 次 |
| [Google 搜索结果 API](apis/google_search/results/search.md) | `google_search.results.search` | $0.0009 / 次 |
| [Google 学术搜索 API](apis/google_search/scholar/search.md) | `google_search.scholar.search` | $0.0020 / 次 |
| [Google 搜索并读取网页正文 API](apis/google_search/sources/search.md) | `google_search.sources.search` | $0.0075 / 次 |
| [Google 视频搜索 API](apis/google_search/videos/search.md) | `google_search.videos.search` | $0.0015 / 次 |

## Instagram API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Instagram 评论回复 API](apis/instagram/comments/replies/list.md) | `instagram.comments.replies.list` | $0.0020 / 次 |
| [Instagram 话题帖子 API](apis/instagram/hashtags/posts/list.md) | `instagram.hashtags.posts.list` | $0.0020 / 次 |
| [Instagram 话题帖子搜索（按时间）API](apis/instagram/hashtags/search.md) | `instagram.hashtags.search` | $0.0025 / 次 |
| [Instagram 地点详情 API](apis/instagram/locations/get.md) | `instagram.locations.get` | $0.0020 / 次 |
| [Instagram 地点下的帖子 API](apis/instagram/locations/posts/list.md) | `instagram.locations.posts.list` | $0.0020 / 次 |
| [Instagram 帖子评论 API](apis/instagram/posts/comments/list.md) | `instagram.posts.comments.list` | $0.0020 / 次 |
| [Instagram 帖子详情 API](apis/instagram/posts/get.md) | `instagram.posts.get` | $0.0020 / 次 |
| [Instagram 帖子点赞用户 API](apis/instagram/posts/likers/list.md) | `instagram.posts.likers.list` | $0.0020 / 次 |
| [Instagram 视频和图片下载地址 API](apis/instagram/posts/media/get.md) | `instagram.posts.media.get` | $0.0020 / 次 |
| [Instagram 视频字幕 API](apis/instagram/posts/transcript/get.md) | `instagram.posts.transcript.get` | $0.0020 / 次 |
| [Instagram Reels 搜索 API](apis/instagram/reels/search.md) | `instagram.reels.search` | $0.0020 / 次 |
| [Instagram 批量账号资料 API](apis/instagram/users/batch/get.md) | `instagram.users.batch.get` | $0.00115 / 条 |
| [Instagram 粉丝列表 API](apis/instagram/users/followers/list.md) | `instagram.users.followers.list` | $0.0030 / 次 |
| [Instagram 关注列表 API](apis/instagram/users/following/list.md) | `instagram.users.following.list` | $0.0030 / 次 |
| [Instagram 用户资料 API](apis/instagram/users/get.md) | `instagram.users.get` | $0.0011 / 次 |
| [Instagram 账号注册时间和改名次数 API](apis/instagram/users/history/get.md) | `instagram.users.history.get` | $0.0015 / 次 |
| [Instagram 用户帖子 API](apis/instagram/users/posts/list.md) | `instagram.users.posts.list` | $0.0020 / 次 |
| [Instagram 相似账号 API](apis/instagram/users/related.md) | `instagram.users.related` | $0.0030 / 次 |
| [Instagram 用户搜索 API](apis/instagram/users/search.md) | `instagram.users.search` | $0.0040 / 次 |
| [Instagram 用户快拍 API](apis/instagram/users/stories/list.md) | `instagram.users.stories.list` | $0.0040 / 次 |
| [Instagram 用户被标记的帖子 API](apis/instagram/users/tagged_posts/list.md) | `instagram.users.tagged_posts.list` | $0.0030 / 次 |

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
| [X（推特）用户帖子列表 API](apis/x/users/posts/list.md) | `x.users.posts.list` | $0.0020 / 次 |
| [X（推特）用户搜索 API](apis/x/users/search.md) | `x.users.search` | $0.0004 / 条 |

## 微博 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [微博智搜回答与视频 API](apis/weibo/ai_search/get.md) | `weibo.ai_search.get` | $0.02292 / 次 |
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
| [微博每日热搜明细 API](apis/weibo/trends/daily/list.md) | `weibo.trends.daily.list` | $0.0040 / 次 |
| [微博热搜榜 API](apis/weibo/trends/list.md) | `weibo.trends.list` | $0.0020 / 次 |
| [微博热搜历史快照 API](apis/weibo/trends/snapshot/list.md) | `weibo.trends.snapshot.list` | $0.0030 / 次 |
| [微博用户粉丝列表 API](apis/weibo/users/followers/list.md) | `weibo.users.followers.list` | $0.0020 / 次 |
| [微博用户资料 API](apis/weibo/users/get.md) | `weibo.users.get` | $0.0020 / 次 |
| [微博用户微博 API](apis/weibo/users/posts/list.md) | `weibo.users.posts.list` | $0.0020 / 次 |
| [微博用户搜索 API](apis/weibo/users/search.md) | `weibo.users.search` | $0.0020 / 次 |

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
| [知乎直答回答与引文 API](apis/zhihu/zhida/get.md) | `zhihu.zhida.get` | $0.00918 / 次 |

## B站 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [B站用户投稿（备用版）API](apis/bilibili/backup/users/videos/list.md) | `bilibili.backup.users.videos.list` | $0.0300 / 次 |
| [B站评论回复 API](apis/bilibili/comments/replies/list.md) | `bilibili.comments.replies.list` | $0.0020 / 次 |
| [B站热搜榜 API](apis/bilibili/trends/list.md) | `bilibili.trends.list` | $0.0020 / 次 |
| [B站用户资料 API](apis/bilibili/users/get.md) | `bilibili.users.get` | $0.0020 / 次 |
| [B站用户动态 API](apis/bilibili/users/posts/list.md) | `bilibili.users.posts.list` | $0.0020 / 次 |
| [B站UP主搜索 API](apis/bilibili/users/search.md) | `bilibili.users.search` | $0.0020 / 次 |
| [B站用户投稿 API](apis/bilibili/users/videos/list.md) | `bilibili.users.videos.list` | $0.0020 / 次 |
| [B站视频评论 API](apis/bilibili/videos/comments/list.md) | `bilibili.videos.comments.list` | $0.0020 / 次 |
| [B站视频弹幕 API](apis/bilibili/videos/danmaku/list.md) | `bilibili.videos.danmaku.list` | $0.0020 / 次 |
| [B站视频详情 API](apis/bilibili/videos/get.md) | `bilibili.videos.get` | $0.0020 / 次 |
| [B 站视频和音频下载地址 API](apis/bilibili/videos/media/get.md) | `bilibili.videos.media.get` | $0.0020 / 次 |
| [B站视频搜索 API](apis/bilibili/videos/search.md) | `bilibili.videos.search` | $0.0020 / 次 |
| [B站视频转文字（文案提取、逐字稿）API](apis/bilibili/videos/transcript/get.md) | `bilibili.videos.transcript.get` | $0.0040 / 次，识别另按分钟 |
| [B站综合热门 API](apis/bilibili/videos/trending.md) | `bilibili.videos.trending` | $0.0020 / 次 |

## LinkedIn API

| 接口 | 编号 | 价格 |
|---|---|---|
| [LinkedIn 广告详情 API](apis/linkedin/ads/get.md) | `linkedin.ads.get` | $0.0020 / 次 |
| [LinkedIn 广告库搜索 API](apis/linkedin/ads/search.md) | `linkedin.ads.search` | $0.0020 / 次 |
| [LinkedIn 公司主页 API](apis/linkedin/companies/get.md) | `linkedin.companies.get` | $0.0020 / 次 |
| [LinkedIn 公司帖子 API](apis/linkedin/companies/posts/list.md) | `linkedin.companies.posts.list` | $0.0020 / 次 |
| [LinkedIn 公司搜索 API](apis/linkedin/companies/search.md) | `linkedin.companies.search` | $0.0080 / 次 |
| [领英职位详情 API](apis/linkedin/jobs/get.md) | `linkedin.jobs.get` | $0.0030 / 次 |
| [LinkedIn 职位搜索 API](apis/linkedin/jobs/search.md) | `linkedin.jobs.search` | $0.0008 / 次 |
| [LinkedIn 帖子评论 API](apis/linkedin/posts/comments/list.md) | `linkedin.posts.comments.list` | $0.0050 / 次 |
| [LinkedIn 帖子详情 API](apis/linkedin/posts/get.md) | `linkedin.posts.get` | $0.0020 / 次 |
| [LinkedIn 帖子搜索 API](apis/linkedin/posts/search.md) | `linkedin.posts.search` | $0.0020 / 次 |
| [LinkedIn 视频字幕 API](apis/linkedin/posts/transcript/get.md) | `linkedin.posts.transcript.get` | $0.0020 / 次 |
| [LinkedIn 个人主页 API](apis/linkedin/users/get.md) | `linkedin.users.get` | $0.0040 / 次 |
| [LinkedIn 个人帖子 API](apis/linkedin/users/posts/list.md) | `linkedin.users.posts.list` | $0.0080 / 次 |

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

## YouTube API

| 接口 | 编号 | 价格 |
|---|---|---|
| [YouTube 频道资料 API](apis/youtube/channels/get.md) | `youtube.channels.get` | $0.0010 / 次 |
| [YouTube 频道帖子 API](apis/youtube/channels/posts/list.md) | `youtube.channels.posts.list` | $0.0020 / 次 |
| [YouTube 频道搜索 API](apis/youtube/channels/search.md) | `youtube.channels.search` | $0.0020 / 次 |
| [YouTube 频道视频 API](apis/youtube/channels/videos/list.md) | `youtube.channels.videos.list` | $0.0020 / 次 |
| [YouTube 评论回复 API](apis/youtube/comments/replies/list.md) | `youtube.comments.replies.list` | $0.0020 / 次 |
| [YouTube 帖子详情 API](apis/youtube/posts/get.md) | `youtube.posts.get` | $0.0020 / 次 |
| [YouTube Shorts 搜索 API](apis/youtube/shorts/search.md) | `youtube.shorts.search` | $0.0020 / 次 |
| [YouTube 视频评论 API](apis/youtube/videos/comments/list.md) | `youtube.videos.comments.list` | $0.0020 / 次 |
| [YouTube 视频详情 API](apis/youtube/videos/get.md) | `youtube.videos.get` | $0.0010 / 次 |
| [YouTube 视频音频文件地址 API](apis/youtube/videos/media/get.md) | `youtube.videos.media.get` | $0.0015 / 次 |
| [YouTube 视频回看热度曲线 API](apis/youtube/videos/replays/list.md) | `youtube.videos.replays.list` | $0.0030 / 次 |
| [YouTube 视频搜索 API](apis/youtube/videos/search.md) | `youtube.videos.search` | $0.0010 / 次 |
| [YouTube 视频字幕 API](apis/youtube/videos/transcript/get.md) | `youtube.videos.transcript.get` | $0.0020 / 次 |

## Facebook API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Facebook 活动详情 API](apis/facebook/events/get.md) | `facebook.events.get` | $0.0007 / 次 |
| [Facebook 活动搜索 API](apis/facebook/events/search.md) | `facebook.events.search` | $0.0020 / 次 |
| [Facebook 群组帖子 API](apis/facebook/groups/posts/list.md) | `facebook.groups.posts.list` | $0.0020 / 次 |
| [Facebook 市集商品详情 API](apis/facebook/marketplace/products/get.md) | `facebook.marketplace.products.get` | $0.0020 / 次 |
| [Facebook 主页资料 API](apis/facebook/pages/get.md) | `facebook.pages.get` | $0.0020 / 次 |
| [Facebook 主页帖子 API](apis/facebook/pages/posts/list.md) | `facebook.pages.posts.list` | $0.0020 / 次 |
| [Facebook 主页 Reels API](apis/facebook/pages/reels/list.md) | `facebook.pages.reels.list` | $0.0020 / 次 |
| [Facebook 主页搜索 API](apis/facebook/pages/search.md) | `facebook.pages.search` | $0.0035 / 次 |
| [Facebook 帖子评论 API](apis/facebook/posts/comments/list.md) | `facebook.posts.comments.list` | $0.0020 / 次 |
| [Facebook 帖子详情 API](apis/facebook/posts/get.md) | `facebook.posts.get` | $0.0020 / 次 |
| [Facebook 帖子搜索 API](apis/facebook/posts/search.md) | `facebook.posts.search` | $0.0250 / 次 |
| [Facebook 视频字幕 API](apis/facebook/posts/transcript/get.md) | `facebook.posts.transcript.get` | $0.0020 / 次 |

## 快手 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [快手评论回复 API](apis/kuaishou/comments/replies/list.md) | `kuaishou.comments.replies.list` | $0.0020 / 次 |
| [快手小店热销榜 API](apis/kuaishou/shop/products/trending.md) | `kuaishou.shop.products.trending` | $0.0020 / 次 |
| [快手热榜 API](apis/kuaishou/trends/list.md) | `kuaishou.trends.list` | $0.0020 / 次 |
| [快手用户资料 API](apis/kuaishou/users/get.md) | `kuaishou.users.get` | $0.0200 / 次 |
| [快手用户搜索 API](apis/kuaishou/users/search.md) | `kuaishou.users.search` | $0.0200 / 次 |
| [快手用户作品 API](apis/kuaishou/users/videos/list.md) | `kuaishou.users.videos.list` | $0.0200 / 次 |
| [快手作品评论 API](apis/kuaishou/videos/comments/list.md) | `kuaishou.videos.comments.list` | $0.0020 / 次 |
| [快手作品详情 API](apis/kuaishou/videos/get.md) | `kuaishou.videos.get` | $0.0020 / 次 |
| [快手视频和图集下载地址 API](apis/kuaishou/videos/media/get.md) | `kuaishou.videos.media.get` | $0.0020 / 次 |
| [快手视频搜索 API](apis/kuaishou/videos/search.md) | `kuaishou.videos.search` | $0.0200 / 次 |
| [快手视频转文字（文案提取、逐字稿）API](apis/kuaishou/videos/transcript/get.md) | `kuaishou.videos.transcript.get` | $0.0020 / 次，识别另按分钟 |

## 网页抓取 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [网页 HTML 抓取 API](apis/web/html/get.md) | `web.html.get` | $0.0015 / 次 |
| [网页 SEO 体检 API](apis/web/pages/audit/get.md) | `web.pages.audit.get` | $0.0010 / 次 |
| [网页转 Markdown API](apis/web/pages/get.md) | `web.pages.get` | $0.0010 / 次 |
| [整站网页正文抓取 API](apis/web/pages/list.md) | `web.pages.list` | $0.0015 / 次 |
| [批量读网页并只取相关段落 API](apis/web/pages/passages/list.md) | `web.pages.passages.list` | $0.0015 / 条 |
| [按字段抽取网页数据 API](apis/web/pages/records/list.md) | `web.pages.records.list` | $0.0020 / 次 |
| [网页速度与 Lighthouse 体检 API](apis/web/pages/speed/get.md) | `web.pages.speed.get` | $0.0100 / 次 |
| [全网搜索 API](apis/web/results/search.md) | `web.results.search` | $0.0015 / 次 |
| [网页整页长截图 API](apis/web/screenshots/get.md) | `web.screenshots.get` | $0.00234 / 次 |
| [网站链接发现 API](apis/web/urls/list.md) | `web.urls.list` | $0.0015 / 次 |

## SEO 数据 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [网站或网址的外链明细 API](apis/seo/backlinks/list.md) | `seo.backlinks.list` | $0.0500 / 次 |
| [网站的外链锚文本 API](apis/seo/domains/anchors/list.md) | `seo.domains.anchors.list` | $0.0400 / 次 |
| [网站的搜索竞争对手 API](apis/seo/domains/competitors/list.md) | `seo.domains.competitors.list` | $0.0300 / 次 |
| [两个网站的关键词对比 API](apis/seo/domains/keyword_gap/list.md) | `seo.domains.keyword_gap.list` | $0.0350 / 次 |
| [网站有搜索流量的页面 API](apis/seo/domains/pages/list.md) | `seo.domains.pages.list` | $0.0450 / 次 |
| [网站排名关键词 API](apis/seo/domains/ranked_keywords/list.md) | `seo.domains.ranked_keywords.list` | $0.0650 / 次 |
| [网站的引用域名 API](apis/seo/domains/referring_domains/list.md) | `seo.domains.referring_domains.list` | $0.0400 / 次 |
| [批量关键词搜索量与难度 API](apis/seo/keywords/metrics/list.md) | `seo.keywords.metrics.list` | $0.0450 / 次 |
| [长尾关键词拓展 API](apis/seo/keywords/suggestions/list.md) | `seo.keywords.suggestions.list` | $0.0450 / 次 |

## 亚马逊 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [亚马逊 AI 购物助手回答 API](apis/amazon/assistant/get.md) | `amazon.assistant.get` | $0.01356 / 次 |
| [亚马逊搜索结果（含广告位和排名）API](apis/amazon/enhanced/products/search.md) | `amazon.enhanced.products.search` | $0.00594 / 次 |
| [亚马逊商品详情 API](apis/amazon/products/get.md) | `amazon.products.get` | $0.0030 / 次 |
| [亚马逊跟卖报价 API](apis/amazon/products/offers/list.md) | `amazon.products.offers.list` | $0.0020 / 次 |
| [亚马逊商品评价 API](apis/amazon/products/reviews/list.md) | `amazon.products.reviews.list` | $0.0030 / 次 |
| [亚马逊商品搜索 API](apis/amazon/products/search.md) | `amazon.products.search` | $0.0003 / 次 |
| [亚马逊库存查询 API](apis/amazon/products/stock/get.md) | `amazon.products.stock.get` | $0.0150 / 次 |
| [亚马逊热销榜（Best Sellers）API](apis/amazon/products/trending.md) | `amazon.products.trending` | $0.0030 / 次 |

## 1688 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [1688 工厂资质档案 API](apis/alibaba_1688/factories/get.md) | `alibaba_1688.factories.get` | $0.0030 / 次 |
| [1688 工厂在售商品 API](apis/alibaba_1688/factories/products/list.md) | `alibaba_1688.factories.products.list` | $0.0150 / 次 |
| [1688 源头工厂搜索 API](apis/alibaba_1688/factories/search.md) | `alibaba_1688.factories.search` | $0.0200 / 次 |
| [1688 商品详情 API](apis/alibaba_1688/products/get.md) | `alibaba_1688.products.get` | $0.0050 / 次 |
| [1688 以图搜货 API](apis/alibaba_1688/products/image/search.md) | `alibaba_1688.products.image.search` | $0.0150 / 次 |
| [1688 商品评价 API](apis/alibaba_1688/products/reviews/list.md) | `alibaba_1688.products.reviews.list` | $0.0150 / 次 |
| [1688 货源搜索 API](apis/alibaba_1688/products/search.md) | `alibaba_1688.products.search` | $0.0020 / 次 |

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

## 今日头条

| 接口 | 编号 | 价格 |
|---|---|---|
| [今日头条评论回复 API](apis/toutiao/comments/replies/list.md) | `toutiao.comments.replies.list` | $0.0300 / 次 |
| [今日头条评论 API](apis/toutiao/posts/comments/list.md) | `toutiao.posts.comments.list` | $0.0020 / 次 |
| [今日头条内容详情 API](apis/toutiao/posts/get.md) | `toutiao.posts.get` | $0.0300 / 次 |
| [今日头条内容搜索 API](apis/toutiao/posts/search.md) | `toutiao.posts.search` | $0.0300 / 次 |
| [今日头条热榜 API](apis/toutiao/trends/list.md) | `toutiao.trends.list` | $0.0300 / 次 |
| [今日头条账号资料 API](apis/toutiao/users/get.md) | `toutiao.users.get` | $0.0300 / 次 |
| [今日头条账号作品 API](apis/toutiao/users/posts/list.md) | `toutiao.users.posts.list` | $0.0300 / 次 |

## Google 广告 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Google 广告详情 API](apis/google/ads/get.md) | `google.ads.get` | $0.0020 / 次 |
| [Google 广告透明度中心视频原片链接 API](apis/google/ads/media/get.md) | `google.ads.media.get` | $0.0030 / 次 |
| [Google 广告主的广告 API](apis/google/advertisers/ads/list.md) | `google.advertisers.ads.list` | $0.0020 / 次 |
| [Google 广告主搜索 API](apis/google/advertisers/search.md) | `google.advertisers.search` | $0.0020 / 次 |
| [Google 官网域名广告查询 API](apis/google/domains/ads/list.md) | `google.domains.ads.list` | $0.0020 / 次 |

## Google 地图

| 接口 | 编号 | 价格 |
|---|---|---|
| [Google 地图商家联系方式 API](apis/google_maps/contacts/search.md) | `google_maps.contacts.search` | $0.0050 / 次 |
| [Google 地图地点详情 API](apis/google_maps/places/get.md) | `google_maps.places.get` | $0.0020 / 次 |
| [Google 地图周边搜索 API](apis/google_maps/places/nearby/search.md) | `google_maps.places.nearby.search` | $0.0020 / 次 |
| [Google 地图地点评价 API](apis/google_maps/places/reviews/list.md) | `google_maps.places.reviews.list` | $0.0012 / 次 |
| [Google 地图地点搜索 API](apis/google_maps/places/search.md) | `google_maps.places.search` | $0.0020 / 次 |

## Naver

| 接口 | 编号 | 价格 |
|---|---|---|
| [Naver AI 简报 API](apis/naver/ai_briefing/get.md) | `naver.ai_briefing.get` | $0.00252 / 次 |
| [Naver AI Tab 回答 API](apis/naver/ai_tab/get.md) | `naver.ai_tab.get` | $0.00252 / 次 |
| [Naver AI 简报（完整档）API](apis/naver/full/ai_briefing/get.md) | `naver.full.ai_briefing.get` | $0.00564 / 次 |
| [Naver AI Tab 回答（完整档）API](apis/naver/full/ai_tab/get.md) | `naver.full.ai_tab.get` | $0.00564 / 次 |
| [Naver 搜索结果 API](apis/naver/results/search.md) | `naver.results.search` | $0.00108 / 次 |

## Threads API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Threads 帖子详情 API](apis/threads/posts/get.md) | `threads.posts.get` | $0.0020 / 次 |
| [Threads 帖子搜索 API](apis/threads/posts/search.md) | `threads.posts.search` | $0.0020 / 次 |
| [Threads 用户资料 API](apis/threads/users/get.md) | `threads.users.get` | $0.0020 / 次 |
| [Threads 用户帖子 API](apis/threads/users/posts/list.md) | `threads.users.posts.list` | $0.0020 / 次 |
| [Threads 账号搜索 API](apis/threads/users/search.md) | `threads.users.search` | $0.0020 / 次 |

## Ahrefs API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Ahrefs 域名外链列表 API](apis/ahrefs/domains/backlinks/list.md) | `ahrefs.domains.backlinks.list` | $0.0150 / 次 |
| [Ahrefs 域名权重与自然流量 API](apis/ahrefs/domains/metrics.md) | `ahrefs.domains.metrics` | $0.0075 / 次 |
| [Ahrefs 关键词难度与搜索量 API](apis/ahrefs/keywords/metrics.md) | `ahrefs.keywords.metrics` | $0.0080 / 次 |
| [Ahrefs 关键词拓展与难度档次 API](apis/ahrefs/keywords/related.md) | `ahrefs.keywords.related` | $0.0055 / 次 |

## 必应

| 接口 | 编号 | 价格 |
|---|---|---|
| [必应 Copilot 搜索回答 API](apis/bing/copilot_search/get.md) | `bing.copilot_search.get` | $0.00156 / 次 |
| [必应 Copilot 搜索回答（完整档）API](apis/bing/full/copilot_search/get.md) | `bing.full.copilot_search.get` | $0.00564 / 次 |
| [必应搜索结果整页（SERP）API](apis/bing/full/results/search.md) | `bing.full.results.search` | $0.0045 / 次 |
| [必应网页搜索结果 API](apis/bing/results/search.md) | `bing.results.search` | $0.0013 / 次 |

## 文心回答 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [文心网页版回答与引用 API](apis/ernie/answers/get.md) | `ernie.answers.get` | $0.00252 / 次 |
| [文心 App 回答与引用 API](apis/ernie/app/answers/get.md) | `ernie.app.answers.get` | $0.02652 / 次 |
| [文心网页版回答（完整档）API](apis/ernie/full/answers/get.md) | `ernie.full.answers.get` | $0.0075 / 次 |
| [文心网页版回答与截图 API](apis/ernie/web/answers/get.md) | `ernie.web.answers.get` | $0.02292 / 次 |

## 京东 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [京东商品详情 API](apis/jd/products/get.md) | `jd.products.get` | $0.0050 / 次 |
| [京东商品评价 API](apis/jd/products/reviews/list.md) | `jd.products.reviews.list` | $0.0200 / 次 |
| [京东商品搜索 API](apis/jd/products/search.md) | `jd.products.search` | $0.0200 / 次 |
| [京东商品规格价格与库存 API](apis/jd/products/skus/list.md) | `jd.products.skus.list` | $0.0250 / 次 |

## 千问回答 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [千问网页版回答与引用 API](apis/qwen/answers/get.md) | `qwen.answers.get` | $0.0075 / 次 |
| [千问 App 回答与引用 API](apis/qwen/app/answers/get.md) | `qwen.app.answers.get` | $0.02292 / 次 |
| [千问购物问答与商品卡 API](apis/qwen/shopping/get.md) | `qwen.shopping.get` | $0.0600 / 次 |
| [千问网页版回答与截图 API](apis/qwen/web/answers/get.md) | `qwen.web.answers.get` | $0.02292 / 次 |

## 闲鱼 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [闲鱼热搜词 API](apis/xianyu/keywords/trending.md) | `xianyu.keywords.trending` | $0.0020 / 次 |
| [闲鱼商品详情 API](apis/xianyu/products/get.md) | `xianyu.products.get` | $0.0150 / 次 |
| [闲鱼商品搜索 API](apis/xianyu/products/search.md) | `xianyu.products.search` | $0.0200 / 次 |
| [闲鱼卖家在售商品 API](apis/xianyu/sellers/products/list.md) | `xianyu.sellers.products.list` | $0.0040 / 次 |

## 速卖通 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [速卖通商品详情 API](apis/aliexpress/products/get.md) | `aliexpress.products.get` | $0.0030 / 次 |
| [速卖通商品评价 API](apis/aliexpress/products/reviews/list.md) | `aliexpress.products.reviews.list` | $0.0030 / 次 |
| [速卖通商品搜索 API](apis/aliexpress/products/search.md) | `aliexpress.products.search` | $0.0020 / 次 |

## App Store API

| 接口 | 编号 | 价格 |
|---|---|---|
| [App Store 应用详情 API](apis/app_store/apps/get.md) | `app_store.apps.get` | $0.0009 / 次 |
| [App Store 应用评价 API](apis/app_store/apps/reviews/list.md) | `app_store.apps.reviews.list` | $0.0030 / 次 |
| [App Store 应用搜索 API](apis/app_store/apps/search.md) | `app_store.apps.search` | $0.0009 / 次 |

## 百度搜索和 AI 回答 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [百度 AI 搜索回答 API](apis/baidu/answers/get.md) | `baidu.answers.get` | $0.0075 / 次 |
| [百度指数（一个词一天）API](apis/baidu/keywords/index/get.md) | `baidu.keywords.index.get` | $0.0650 / 次 |
| [百度搜索结果 API](apis/baidu/results/search.md) | `baidu.results.search` | $0.0050 / 次 |

## DeepSeek 回答 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [DeepSeek 联网回答（官方接口）API](apis/deepseek/answers/get.md) | `deepseek.answers.get` | $0.00768 / 次 |
| [DeepSeek App 回答与引用 API](apis/deepseek/app/answers/get.md) | `deepseek.app.answers.get` | $0.02652 / 次 |
| [DeepSeek 网页版回答与引用 API](apis/deepseek/web/answers/get.md) | `deepseek.web.answers.get` | $0.02292 / 次 |

## 豆包回答 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [豆包网页版回答（未登录）API](apis/doubao/answers/get.md) | `doubao.answers.get` | $0.0075 / 次 |
| [豆包 App 回答与引用 API](apis/doubao/app/answers/get.md) | `doubao.app.answers.get` | $0.02292 / 次 |
| [豆包网页版回答与引用 API](apis/doubao/web/answers/get.md) | `doubao.web.answers.get` | $0.02292 / 次 |

## Google Play API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Google Play 应用详情 API](apis/google_play/apps/get.md) | `google_play.apps.get` | $0.0009 / 次 |
| [Google Play 应用评价 API](apis/google_play/apps/reviews/list.md) | `google_play.apps.reviews.list` | $0.0030 / 次 |
| [Google Play 应用搜索 API](apis/google_play/apps/search.md) | `google_play.apps.search` | $0.0009 / 次 |

## Similarweb API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Similarweb 网站访客画像 API](apis/similarweb/sites/audience/get.md) | `similarweb.sites.audience.get` | $0.0020 / 次 |
| [Similarweb 网站流量估算 API](apis/similarweb/sites/metrics.md) | `similarweb.sites.metrics` | $0.0020 / 次 |
| [Similarweb 相似网站 API](apis/similarweb/sites/related.md) | `similarweb.sites.related` | $0.0020 / 次 |

## Telegram API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Telegram 频道资料 API](apis/telegram/channels/get.md) | `telegram.channels.get` | $0.0020 / 次 |
| [Telegram 频道消息 API](apis/telegram/channels/messages/list.md) | `telegram.channels.messages.list` | $0.0020 / 次 |
| [Telegram 单条消息 API](apis/telegram/messages/get.md) | `telegram.messages.get` | $0.0020 / 次 |

## Airbnb API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Airbnb 房源评价 API](apis/airbnb/listings/reviews/list.md) | `airbnb.listings.reviews.list` | $0.0030 / 次 |
| [Airbnb 房源搜索 API](apis/airbnb/listings/search.md) | `airbnb.listings.search` | $0.0030 / 次 |

## 阿里巴巴国际站

| 接口 | 编号 | 价格 |
|---|---|---|
| [阿里巴巴国际站商品详情 API](apis/alibaba/products/get.md) | `alibaba.products.get` | $0.0020 / 次 |
| [阿里巴巴国际站商品搜索 API](apis/alibaba/products/search.md) | `alibaba.products.search` | $0.0020 / 次 |

## ChatGPT 网页版回答 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [ChatGPT 网页版回答与引用 API](apis/chatgpt/answers/get.md) | `chatgpt.answers.get` | $0.00216 / 次 |
| [ChatGPT 手机网页版回答（完整档）API](apis/chatgpt/full/answers/get.md) | `chatgpt.full.answers.get` | $0.0027 / 次 |

## Claude

| 接口 | 编号 | 价格 |
|---|---|---|
| [Claude 联网回答 API](apis/claude/answers/get.md) | `claude.answers.get` | $0.02268 / 次 |
| [Claude 网页版回答与来源 API](apis/claude/web/answers/get.md) | `claude.web.answers.get` | $0.00936 / 次 |

## 企业数据

| 接口 | 编号 | 价格 |
|---|---|---|
| [企业信息查询 API](apis/company/profiles/get.md) | `company.profiles.get` | $0.0250 / 次 |
| [企业搜索 API](apis/company/profiles/search.md) | `company.profiles.search` | $0.0065 / 次 |

## 豆瓣

| 接口 | 编号 | 价格 |
|---|---|---|
| [豆瓣图书和音乐短评 API](apis/douban/subjects/comments/list.md) | `douban.subjects.comments.list` | $0.0030 / 次 |
| [豆瓣小组话题回复 API](apis/douban/topics/comments/list.md) | `douban.topics.comments.list` | $0.0030 / 次 |

## eBay API

| 接口 | 编号 | 价格 |
|---|---|---|
| [eBay 在售商品搜索 API](apis/ebay/products/search.md) | `ebay.products.search` | $0.0003 / 次 |
| [eBay 已售商品记录 API](apis/ebay/sold/list.md) | `ebay.sold.list` | $0.0060 / 次 |

## Etsy API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Etsy 商品详情 API](apis/etsy/products/get.md) | `etsy.products.get` | $0.0003 / 次 |
| [Etsy 商品搜索 API](apis/etsy/products/search.md) | `etsy.products.search` | $0.0020 / 次 |

## G2

| 接口 | 编号 | 价格 |
|---|---|---|
| [G2 同类替代软件 API](apis/g2/products/alternatives/list.md) | `g2.products.alternatives.list` | $0.0020 / 次 |
| [G2 软件评价 API](apis/g2/products/reviews/list.md) | `g2.products.reviews.list` | $0.0030 / 次 |

## Grok

| 接口 | 编号 | 价格 |
|---|---|---|
| [Grok 网页版回答与来源 API](apis/grok/answers/get.md) | `grok.answers.get` | $0.00522 / 次 |
| [Grok Video 1.5 Lite 视频生成 API](apis/grok/videos/generate.md) | `grok.videos.generate` | $0.0300 / 秒 |

## Indeed API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Indeed 职位详情 API](apis/indeed/jobs/get.md) | `indeed.jobs.get` | $0.0020 / 次 |
| [Indeed 职位搜索 API](apis/indeed/jobs/search.md) | `indeed.jobs.search` | $0.0003 / 次 |

## Meta AI

| 接口 | 编号 | 价格 |
|---|---|---|
| [Meta AI 回答与引用 API](apis/meta_ai/answers/get.md) | `meta_ai.answers.get` | $0.0045 / 次 |
| [Meta AI 网页版回答（完整档）API](apis/meta_ai/full/answers/get.md) | `meta_ai.full.answers.get` | $0.0045 / 次 |

## Perplexity 回答 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Perplexity 网页版回答与引用 API](apis/perplexity/answers/get.md) | `perplexity.answers.get` | $0.00384 / 次 |
| [Perplexity Sonar 接口回答 API](apis/perplexity/api/answers/get.md) | `perplexity.api.answers.get` | $0.01104 / 次 |

## 拼多多 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [拼多多商品搜索 API](apis/pinduoduo/products/search.md) | `pinduoduo.products.search` | $0.0120 / 次 |
| [拼多多百亿补贴批量查询 API](apis/pinduoduo/products/subsidy/list.md) | `pinduoduo.products.subsidy.list` | $0.0120 / 次 |

## Pinterest API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Pinterest 图钉详情 API](apis/pinterest/pins/get.md) | `pinterest.pins.get` | $0.0020 / 次 |
| [Pinterest 图钉搜索 API](apis/pinterest/pins/search.md) | `pinterest.pins.search` | $0.0020 / 次 |

## 夸克

| 接口 | 编号 | 价格 |
|---|---|---|
| [夸克对话回答 API](apis/quark/chat/get.md) | `quark.chat.get` | $0.02292 / 次 |
| [夸克 AI 搜索回答 API](apis/quark/search/get.md) | `quark.search.get` | $0.02292 / 次 |

## Semrush API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Semrush 网站总览 API](apis/semrush/domains/metrics.md) | `semrush.domains.metrics` | $0.0080 / 次 |
| [Semrush 关键词数据 API](apis/semrush/keywords/metrics.md) | `semrush.keywords.metrics` | $0.0080 / 次 |

## Shopee API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Shopee 虾皮商品搜索 API](apis/shopee/products/search.md) | `shopee.products.search` | $0.0150 / 次 |
| [Shopee 虾皮商品规格与库存状态 API](apis/shopee/products/skus/list.md) | `shopee.products.skus.list` | $0.0015 / 次 |

## 淘宝 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [淘宝商品搜索 API](apis/taobao/products/search.md) | `taobao.products.search` | $0.0300 / 次 |
| [淘宝店铺商品 API](apis/taobao/sellers/products/list.md) | `taobao.sellers.products.list` | $0.0150 / 次 |

## Temu API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Temu 商品详情 API](apis/temu/products/get.md) | `temu.products.get` | $0.0050 / 次 |
| [Temu 商品搜索 API](apis/temu/products/search.md) | `temu.products.search` | $0.0030 / 次 |

## 腾讯元宝回答 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [元宝网页版回答与引用 API](apis/yuanbao/answers/get.md) | `yuanbao.answers.get` | $0.02292 / 次 |
| [元宝 App 回答与引用 API](apis/yuanbao/app/answers/get.md) | `yuanbao.app.answers.get` | $0.02292 / 次 |

## Zillow API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Zillow 房源详情与估价 API](apis/zillow/listings/get.md) | `zillow.listings.get` | $0.0020 / 次 |
| [Zillow 房源搜索 API](apis/zillow/listings/search.md) | `zillow.listings.search` | $0.0030 / 次 |

## 蚂蚁阿福

| 接口 | 编号 | 价格 |
|---|---|---|
| [蚂蚁阿福回答与引用 API](apis/afu/answers/get.md) | `afu.answers.get` | $0.02652 / 次 |

## AI 提问量

| 接口 | 编号 | 价格 |
|---|---|---|
| [AI 提问量估算 API](apis/ai_search/keywords/volume/get.md) | `ai_search.keywords.volume.get` | $0.0180 / 次 + $0.00018/词 |

## 必应国内版

| 接口 | 编号 | 价格 |
|---|---|---|
| [必应国内版 AI 搜索回答 API](apis/bing_cn/ai_search/get.md) | `bing_cn.ai_search.get` | $0.02292 / 次 |

## Brave

| 接口 | 编号 | 价格 |
|---|---|---|
| [Brave 搜索结果 API](apis/brave/results/search.md) | `brave.results.search` | $0.0013 / 次 |

## Copilot 回答 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [微软 Copilot 回答与引用 API](apis/copilot/answers/get.md) | `copilot.answers.get` | $0.00498 / 次 |

## 得物

| 接口 | 编号 | 价格 |
|---|---|---|
| [得物商品价格 API](apis/dewu/products/get.md) | `dewu.products.get` | $0.0150 / 次 |

## DuckDuckGo

| 接口 | 编号 | 价格 |
|---|---|---|
| [DuckDuckGo 搜索结果 API](apis/duckduckgo/results/search.md) | `duckduckgo.results.search` | $0.0015 / 次 |

## Gemini 回答 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [Gemini 网页版回答与引用 API](apis/gemini/answers/get.md) | `gemini.answers.get` | $0.0027 / 次 |

## Glassdoor

| 接口 | 编号 | 价格 |
|---|---|---|
| [Glassdoor 公司在招职位 API](apis/glassdoor/jobs/search.md) | `glassdoor.jobs.search` | $0.0030 / 次 |

## GPT Image

| 接口 | 编号 | 价格 |
|---|---|---|
| [GPT Image 图片生成 API](apis/gpt_image/images/generate.md) | `gpt_image.images.generate` | $0.00474 / 张 |

## 海螺

| 接口 | 编号 | 价格 |
|---|---|---|
| [海螺视频生成 API](apis/hailuo/videos/generate.md) | `hailuo.videos.generate` | $0.0800 / 秒 |

## 红果短剧

| 接口 | 编号 | 价格 |
|---|---|---|
| [红果短剧详情 API](apis/hongguo/series/get.md) | `hongguo.series.get` | $0.0035 / 次 |

## Kimi

| 接口 | 编号 | 价格 |
|---|---|---|
| [Kimi App 回答与引用 API](apis/kimi/app/answers/get.md) | `kimi.app.answers.get` | $0.02292 / 次 |

## 可灵

| 接口 | 编号 | 价格 |
|---|---|---|
| [可灵视频生成 API](apis/kling/videos/generate.md) | `kling.videos.generate` | $0.0840 / 秒 |

## MAGI

| 接口 | 编号 | 价格 |
|---|---|---|
| [MAGI-2 视频生成 API](apis/magi/videos/generate.md) | `magi.videos.generate` | $0.0800 / 秒 |

## 秘塔

| 接口 | 编号 | 价格 |
|---|---|---|
| [秘塔 AI 搜索回答 API](apis/metaso/answers/get.md) | `metaso.answers.get` | $0.07608 / 次 |

## Nano Banana

| 接口 | 编号 | 价格 |
|---|---|---|
| [Nano Banana 图片生成 API](apis/nano_banana/images/generate.md) | `nano_banana.images.generate` | $0.0336 / 张 |

## PixVerse

| 接口 | 编号 | 价格 |
|---|---|---|
| [PixVerse 视频生成 API](apis/pixverse/videos/generate.md) | `pixverse.videos.generate` | $0.035556 / 秒 |

## 即梦视频

| 接口 | 编号 | 价格 |
|---|---|---|
| [即梦 Seedance 视频生成 API](apis/seedance/videos/generate.md) | `seedance.videos.generate` | $0.03402 / 秒 |

## 即梦图片

| 接口 | 编号 | 价格 |
|---|---|---|
| [即梦 Seedream 图片生成 API](apis/seedream/images/generate.md) | `seedream.images.generate` | $0.0180 / 张 |

## Shopify

| 接口 | 编号 | 价格 |
|---|---|---|
| [Shopify 店铺商品 API](apis/shopify/sellers/products/list.md) | `shopify.sellers.products.list` | $0.0020 / 次 |

## 讯飞星火

| 接口 | 编号 | 价格 |
|---|---|---|
| [讯飞星火网页版回答与来源 API](apis/spark/answers/get.md) | `spark.answers.get` | $0.07608 / 次 |

## 百度贴吧 API

| 接口 | 编号 | 价格 |
|---|---|---|
| [百度贴吧帖子搜索 API](apis/tieba/posts/search.md) | `tieba.posts.search` | $0.0210 / 次 |

## Tripadvisor

| 接口 | 编号 | 价格 |
|---|---|---|
| [Tripadvisor 点评 API](apis/tripadvisor/places/reviews/list.md) | `tripadvisor.places.reviews.list` | $0.0009 / 次 |

## Trustpilot

| 接口 | 编号 | 价格 |
|---|---|---|
| [Trustpilot 企业评价 API](apis/trustpilot/companies/reviews/list.md) | `trustpilot.companies.reviews.list` | $0.0020 / 次 |

## Upwork

| 接口 | 编号 | 价格 |
|---|---|---|
| [Upwork 外包项目搜索 API](apis/upwork/jobs/search.md) | `upwork.jobs.search` | $0.0030 / 次 |

## 沃尔玛

| 接口 | 编号 | 价格 |
|---|---|---|
| [沃尔玛商品搜索 API](apis/walmart/products/search.md) | `walmart.products.search` | $0.0030 / 次 |

## 万相

| 接口 | 编号 | 价格 |
|---|---|---|
| [通义万相视频生成 API](apis/wan/videos/generate.md) | `wan.videos.generate` | $0.0500 / 秒 |

## 雅虎

| 接口 | 编号 | 价格 |
|---|---|---|
| [雅虎搜索结果 API](apis/yahoo/results/search.md) | `yahoo.results.search` | $0.0036 / 次 |

## Yelp

| 接口 | 编号 | 价格 |
|---|---|---|
| [Yelp 商户评价 API](apis/yelp/places/reviews/list.md) | `yelp.places.reviews.list` | $0.0003 / 次 |

## 智谱

| 接口 | 编号 | 价格 |
|---|---|---|
| [智谱清言回答与引用 API](apis/zhipu/answers/get.md) | `zhipu.answers.get` | $0.07608 / 次 |
