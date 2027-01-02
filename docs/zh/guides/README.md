# 按任务找教程

抖音、小红书、公众号、热榜、达人报价、Instagram，还有电商、AI 回答、搜索和应用评价：按你要做的事找。每篇第一段先说能不能做、大概多少钱，再给能直接复制的脚本、命令或配置。教程在这个文件夹，问答在 [`../answers/`](../answers/)。

| 你想做什么 | 看这里 | 大约花多少 |
|---|---|---|
| **社交媒体** | | |
| 每天盯同行的小红书、抖音、公众号，日报推到飞书、企业微信、钉钉 | [一份名单盯三个平台](watch-competitors-on-xiaohongshu-douyin-wechat.md) | 3 个关键词加 15 个账号，一个月约 $8 到 $12 |
| 把一批小红书、B 站、抖音、快手视频转成文字，或转一个博主最近几十条 | [贴链接，批量转文字](video-to-text-xiaohongshu-bilibili-douyin.md) | 3 分钟一条：抖音 $0.0134，B 站 $0.0154，小红书最多 $0.0314 |
| 订阅一批公众号，转成 RSS，更新推到飞书 | [wewe-rss 失效后怎么换](wechat-to-rss-and-feishu.md) | 每个号查一次 $0.02；20 个号每天一次，一个月约 $12 |
| 把抖音、微博、知乎、B 站、快手的热榜存成一张表 | [热榜存成一张表](hot-lists-to-one-table.md) | 5 张榜一次 $0.01 |
| 查以前某一天的微博热搜，或一个话题哪天上过榜 | [热搜历史，直接下载](../answers/weibo-hot-search-history.md) | 免费，2026-10-17 起 |
| 小团队监测一个品牌，合并微博和小红书的搜索结果 | [两边放进一张 CSV](../answers/social-listening-api-china.md) | 一个词各一页 $0.022 |
| 微信搜一搜分开导出公众号和文章 | [账号和文章各一张表](wechat-search-posts.md) | 各一页共 $0.04 |
| 导出一个 Instagram 账号的帖子和评论 | [导出 Instagram 账号](export-instagram-posts-and-comments.md) | 100 篇帖子、每篇 3 页评论约 $0.62 |
| 弄清官方开放平台够不够用 | [抖音、小红书、微信官方能拿到什么](../answers/official-open-platforms.md) | 数据接口一页 $0.002~$0.02 |
| 比较各平台官方 API 的价格和门槛 | [12 家官方 API 一张表](../answers/official-api-pricing.md) | 官方：X 每千条帖子 $5，知乎超出免费额度 20 元／千次 |
| 下载无水印视频，把视频里说的话转成文字 | [一条命令下载、转文字](https://github.com/data-x-api/dataxapi#download-a-video-or-get-what-is-said-in-it-下载无水印视频视频转文字) | 抖音下载一条 $0.002 |
| MediaCrawler 停更了，继续按关键词取小红书、抖音、B 站、微博的内容和评论 | [一条命令搜内容带评论](../answers/mediacrawler-discontinued-what-to-use.md) | 小红书 20 篇加 161 条评论 $0.42；B 站 20 个视频加评论 $0.04 |
| 一条命令按关键词导出 15 个平台的内容和评论，不下载代码 | [uvx social-media-export](https://github.com/data-x-api/social-media-export) | B 站、TikTok 一页 $0.002，小红书 $0.02 |
| 导出一条微博的评论，带 IP 属地 | [导出微博评论](export-weibo-comments.md) | 200 条 $0.02 |
| 把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian | [公众号文章存成 Markdown](save-wechat-articles-to-markdown.md) | 列一页 $0.02（实测 64 篇），每篇正文 $0.02 |
| 知乎文章转 Markdown | [贴链接，批量存成文件](zhihu-article-to-markdown.md) | 一篇 $0.002 |
| 下载一个 YouTube 频道的字幕，存成 txt 和 srt | [批量下载 YouTube 字幕](youtube-transcripts-bulk.md) | 一个视频 $0.002；列频道加 31 个 $0.064 |
| youtube-transcript-api 在服务器上报 RequestBlocked、IpBlocked | [改一行代码](../answers/youtube-transcript-api-blocked.md) | 直接取到的免费；被拦的一条 $0.002 |
| 导出 B 站视频的弹幕 | [给 BV 号，存成 CSV](export-bilibili-danmaku.md) | 一个视频 $0.004，不管几千条 |
| 看一个视频号开过哪些直播，哪场转发多 | [视频号直播回放列成表](wechat-channels-live-replays.md) | 第一次 $0.08，以后 $0.02 |
| **达人投放** | | |
| 批量查星图、蒲公英达人的报价和数据 | [一次查一批博主](creator-rates-xingtu-pgy.md) | 已有 200 个编号：星图 $0.016，蒲公英 $8；按词搜 10 页（最多 200 位）：$0.04 / $0.40 |
| 蝉妈妈、千瓜、新榜、飞瓜、灰豚的数据想用程序取 | [五家有没有 API，换什么取](../answers/chanmama-qiangua-newrank-feigua-huitun-api.md) | 四个来源各取一页 $0.085 |
| **接进工具和 AI** | | |
| 在 Dify、扣子、n8n 里用小红书、抖音、公众号数据 | [三个工具各怎么接](social-data-in-dify-coze-n8n.md) | 每天取三页，一个月 $1.80 |
| 让 WorkBuddy、Claude Code、Cursor、DeepSeek Harness 自己取数 | [一段话四处用](data-for-ai-assistants.md) | 一份竞品日报 $0.06，模型费另算 |
| 让 Claude Code、Cursor、Codex 读小红书，不用登录 | [小红书 MCP](https://github.com/data-x-api/xiaohongshu-mcp-no-login) | 一次 $0.02 |
| 让 Claude Code、Cursor、Codex 读公众号文章、阅读数和评论，不用扫码 | [公众号 MCP](https://github.com/data-x-api/wechat-mcp-no-login) | 一次 $0.02 |
| **电商** | | |
| 每天盯淘宝、京东、1688、闲鱼的竞品价格 | [一个词查四个平台，再固定几件看涨跌](price-monitoring-taobao-jd-1688-xianyu.md) | 一个词四个平台 $0.072；盯 30 件一个月 $7.50 |
| 比较同款商品在亚马逊和 eBay 的标价 | [示例脚本](https://github.com/data-x-api/dataxapi/tree/main/examples/marketplace-prices/) | 两站各一页 $0.0006 |
| 查 eBay 最近卖出的价格 | [网页工具](https://dataxapi.com/zh/tools/ebay-sold-prices/?ref=gh-dataxapi) | 每天免费查 3 个词 |
| 盯亚马逊竞品的价格、跟卖和搜索排名 | [官网教程](https://dataxapi.com/zh/guides/track-amazon-competitor-prices/?ref=gh-dataxapi) | 示例 41 次调用 $0.11 |
| 一个 Key 查亚马逊、沃尔玛、eBay、Temu、Shopee | [官网问答](https://dataxapi.com/zh/answers/one-api-for-amazon-walmart-ebay-temu-shopee/?ref=gh-dataxapi) | 七家各搜一次 $0.031 |
| 查抖音商城商品的销量，导出差评 | [按词看谁卖得多](douyin-product-sales-and-reviews.md) | 一个词一页 $0.25；差评一页 $0.025 |
| 批量导出亚马逊商品页上的评论 | [一批 ASIN 一条命令](export-amazon-reviews.md) | 一件 $0.003，最多约 10 条 |
| **AI 回答** | | |
| 查品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了谁 | [一条命令问三家](is-my-brand-recommended-by-ai.md) | 20 个问题问三家 $0.65 |
| 看 ChatGPT 回答一个问题时引用了哪些网页 | [示例脚本](https://github.com/data-x-api/dataxapi/tree/main/examples/ai-answers/) | 一个问题 $0.00216 |
| 查 AI 的回答里有没有引用我的网站 | [网页工具](https://dataxapi.com/zh/tools/ai-citation-checker/?ref=gh-dataxapi) | 每天免费问 3 次 |
| 每周测一次豆包、元宝、ChatGPT 提没提到我的品牌 | [官网教程](https://dataxapi.com/zh/guides/check-brand-in-ai-answers-weekly/?ref=gh-dataxapi) | 30 道题问三家 $1.44 |
| **搜索和网页** | | |
| 给 AI Agent 加联网搜索 | [官网问答](https://dataxapi.com/zh/answers/web-search-api-for-ai-agents/?ref=gh-dataxapi) | 每千次 $0.90 起 |
| 必应搜索 API 停了，换一个 | [20 行代码换掉旧接口](../answers/bing-search-api-alternative.md) | 每千次：Google 结果 $0.90，Brave $1.30，必应结果 $4.50 |
| 给一个网址，截整页长图 | [官网问答](https://dataxapi.com/zh/answers/website-screenshot-api/?ref=gh-dataxapi) | 一张 $0.00234 |
| 比较最多 100 个竞品网站的月访问量估算和来自 AI 助手的流量占比 | [seo-research-skills](https://github.com/data-x-api/seo-research-skills) | 每站 $0.002，100 站 $0.20 |
| **应用评价** | | |
| 批量导出 App Store、Google Play 评价，按版本看差评 | [一条命令存成 CSV](export-app-store-google-play-reviews.md) | Google Play 200 条 $0.015；App Store 500 条 $0.051 |
| 导出一个应用最近 100 条评价 | [网页工具](https://dataxapi.com/zh/tools/app-review-export/?ref=gh-dataxapi) | 每天免费 3 次 |
| 从一二星评价里找竞品的短板 | [官网教程](https://dataxapi.com/zh/guides/find-complaints-in-app-reviews/?ref=gh-dataxapi) | 示例 60 次调用 $0.18 |

第一次用：在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-dataxapi)建一把 Key，新账户免费试用最多 333 次、共 $0.10，不用绑卡。每个接口的参数和返回字段见[接口目录](../README.md)。

## 一个接口一篇，带 Python 脚本

- [B站有 API 吗？用 Python 拉取视频和评论](bilibili-api-python.md)
- [怎么每周测一次：豆包、元宝、ChatGPT 有没有提到我的品牌](check-brand-in-ai-answers-weekly.md)
- [抖音有 API 吗？用 Python 拉取视频和评论](douyin-api-python.md)
- [如何批量获取抖音关键词热度趋势](douyin-keyword-trends.md)
- [如何批量导出抖音视频评论](douyin-video-comments.md)
- [如何查询抖音星图达人报价](douyin-xingtu-creator-rates.md)
- [怎么从应用商店评价里找出竞品的短板](find-complaints-in-app-reviews.md)
- [快手有 API 吗？用 Python 拉取视频和评论](kuaishou-api-python.md)
- [怎么把商品链接做成上架图和 9:16 展示短片](product-link-to-vertical-video.md)
- [怎么找出 AI 引用了哪些网页，再把原文读下来分析](read-the-pages-ai-assistants-cite.md)
- [怎么让 AI 搭一个自媒体数据工作台？抖音、小红书、公众号一起更新](social-media-workbench.md)
- [怎么从 1688 找货，再算亚马逊上能不能卖](source-on-1688-and-check-amazon-prices.md)
- [如何用 Python 批量获取 TikTok 评论](tiktok-comments-python.md)
- [如何搜索 TikTok Shop 商品并获取评价](tiktok-shop-product-reviews.md)
- [如何把 TikTok 视频转成文字](tiktok-video-transcript.md)
- [怎么监控亚马逊竞品：价格、跟卖和搜索排名一起看](track-amazon-competitor-prices.md)
- [怎么从爆款口播逐字稿写出原创脚本，再做成竖版视频](viral-transcript-to-your-own-video.md)
- [如何获取公众号文章阅读数和点赞数](wechat-article-reads-and-likes.md)
- [视频号有 API 吗？用 Python 取账号作品和评论](wechat-channels-api-python.md)
- [如何获取视频号账号的全部作品](wechat-channels-user-videos.md)
- [如何获取视频号视频评论](wechat-channels-video-comments.md)
- [公众号文章有 API 吗？用 Python 批量取历史文章和阅读数](wechat-official-account-api-python.md)
- [如何获取公众号历史文章列表](wechat-official-account-articles.md)
- [微博有 API 吗？用 Python 搜微博、取评论](weibo-api-python.md)
- [如何批量获取一条推文的回复](x-post-replies.md)
- [如何按关键词搜索 X（推特）帖子](x-search-posts-by-keyword.md)
- [如何获取 X（推特）各国热门话题](x-trends-by-country.md)
- [小红书有 API 吗？用 Python 拉取笔记和评论](xiaohongshu-api-python.md)
- [如何批量获取小红书笔记评论](xiaohongshu-note-comments.md)
- [如何查小红书蒲公英博主报价和粉丝画像](xiaohongshu-pgy-creator-rates.md)
- [如何查小红书蒲公英关键词的搜索指数和关联词](xiaohongshu-pgy-keywords.md)
- [如何按关键词搜索并导出小红书笔记](xiaohongshu-search-export-notes.md)
- [知乎有 API 吗？用 Python 取问题和回答](zhihu-api-python.md)
