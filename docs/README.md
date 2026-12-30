# DataXAPI endpoint documentation

One page per endpoint: its parameters, the fields it returns, its price and a recorded real answer. Each name below opens that page in this repository; the same pages are on [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-dataxapi).

Also here: [`apis.md`](apis.md) (every endpoint on one page), [`llms.txt`](llms.txt) (the index for language models), [`agents.md`](agents.md) (how an agent sets itself up), [`mcp.md`](mcp.md) (the MCP server), [`docs/objects/`](docs/objects/) (the shared result fields). 中文文档：[`zh/`](zh/README.md)。

<!-- tasks:start -->
## Guides by task

Each has commands to copy, the output of a real run and the total cost. [All tasks](guides/README.md).

- [How to track prices on Amazon, eBay, Walmart and Temu with one API](guides/track-prices-amazon-ebay-walmart-temu.md)
- [Taobao, 1688 and JD.com price API without a seller account, in English](guides/taobao-1688-jd-prices-without-a-seller-account.md)
- [How to get eBay sold listings data with an API](guides/ebay-sold-listings-api.md)
- [How to monitor competitors on TikTok, Instagram, YouTube and X every day](guides/monitor-competitors-tiktok-instagram-youtube-x.md)
- [How to get YouTube and TikTok transcripts in bulk: a list of links, or a whole channel](guides/bulk-youtube-tiktok-transcripts.md)
- [youtube-transcript-api raises RequestBlocked or IpBlocked on a server: three ways to fix it](answers/youtube-transcript-api-requestblocked.md)
- [Is my brand recommended by ChatGPT? Check ChatGPT, Perplexity and Gemini with one command](guides/is-my-brand-recommended-by-chatgpt.md)
- [How to export App Store and Google Play reviews to CSV, for any app](guides/export-app-store-google-play-reviews.md)
<!-- tasks:end -->

<!-- answers:start -->
## By question, type of data and client

- [Questions](answers/README.md): 252 pages on what each platform gives, how to get it and what it costs
- [Data types](data-types/README.md): [Comments APIs](data-types/comments.md), [Creator rate and audience APIs](data-types/creators.md), [Trending topics and keyword index APIs](data-types/trends.md), [Video transcript APIs](data-types/transcripts.md), [Social media search APIs](data-types/search.md), [Everything an account posted](data-types/account-posts.md), [Ad library APIs](data-types/ads.md), [Product, price and review APIs](data-types/products.md), [AI answer APIs](data-types/ai-answers.md)
- [Comparisons](compare/README.md): 18 pages on official APIs, scrapers, subscription tools and pay-per-call APIs
- [Skills](skills/README.md): [Account check-up](skills/account-audit.md), [Ad creatives](skills/ads.md), [Comments and word of mouth](skills/comments.md), [Competitor account monitoring](skills/competitors.md), [A creator's videos to text](skills/creator-transcripts.md), [Finding accounts and creators](skills/creators.md), [Keyword search and mentions](skills/mentions.md), [Products and reviews](skills/products.md), [Videos to text](skills/transcripts.md), [Trends and topics](skills/trends.md), [Breaking down a hit](skills/viral.md)
- [Set-up for each client](integrations/README.md): [Antigravity](integrations/antigravity.md), [ChatGPT](integrations/chatgpt.md), [Cherry Studio](integrations/cherry-studio.md), [Claude Code](integrations/claude-code.md), [Claude](integrations/claude.md), [Codex](integrations/codex.md), [扣子 Coze](integrations/coze.md), [Cursor](integrations/cursor.md), [DeepSeek Harness](integrations/deepseek-harness.md), [Dify](integrations/dify.md), [Doubao](integrations/doubao.md), [Feishu (Lark)](integrations/feishu.md), [n8n](integrations/n8n.md), [QwenWork](integrations/qwenwork.md), [Trae](integrations/trae.md), [WorkBuddy](integrations/workbuddy.md)
<!-- answers:end -->

## Platforms

| Platform | Endpoints | Platform page |
|---|---:|---|
| [WeChat Official Accounts API](#wechat-official-accounts-api) | 11 | [`apis/wechat_mp.md`](apis/wechat_mp.md) |
| [WeChat Channels API](#wechat-channels-api) | 17 | [`apis/wechat_channels.md`](apis/wechat_channels.md) |
| [WeChat Search API](#wechat-search-api) | 7 | [`apis/wechat.md`](apis/wechat.md) |
| [Xiaohongshu (RedNote) API](#xiaohongshu-rednote-api) | 42 | [`apis/xiaohongshu.md`](apis/xiaohongshu.md) |
| [Douyin API](#douyin-api) | 56 | [`apis/douyin.md`](apis/douyin.md) |
| [TikTok API](#tiktok-api) | 39 | [`apis/tiktok.md`](apis/tiktok.md) |
| [Google Search API](#google-search-api) | 27 | [`apis/google_search.md`](apis/google_search.md) |
| [Instagram API](#instagram-api) | 21 | [`apis/instagram.md`](apis/instagram.md) |
| [X (Twitter) API](#x-twitter-api) | 21 | [`apis/x.md`](apis/x.md) |
| [Weibo API](#weibo-api) | 19 | [`apis/weibo.md`](apis/weibo.md) |
| [Zhihu API](#zhihu-api) | 19 | [`apis/zhihu.md`](apis/zhihu.md) |
| [Bilibili API](#bilibili-api) | 14 | [`apis/bilibili.md`](apis/bilibili.md) |
| [LinkedIn API](#linkedin-api) | 13 | [`apis/linkedin.md`](apis/linkedin.md) |
| [Reddit API](#reddit-api) | 13 | [`apis/reddit.md`](apis/reddit.md) |
| [YouTube API](#youtube-api) | 13 | [`apis/youtube.md`](apis/youtube.md) |
| [Facebook API](#facebook-api) | 12 | [`apis/facebook.md`](apis/facebook.md) |
| [Kuaishou API](#kuaishou-api) | 11 | [`apis/kuaishou.md`](apis/kuaishou.md) |
| [Web scraping API](#web-scraping-api) | 10 | [`apis/web.md`](apis/web.md) |
| [SEO data API](#seo-data-api) | 9 | [`apis/seo.md`](apis/seo.md) |
| [Amazon API](#amazon-api) | 8 | [`apis/amazon.md`](apis/amazon.md) |
| [1688 API](#1688-api) | 7 | [`apis/alibaba_1688.md`](apis/alibaba_1688.md) |
| [Meta Ad Library API](#meta-ad-library-api) | 7 | [`apis/meta.md`](apis/meta.md) |
| [Toutiao](#toutiao) | 7 | — |
| [Google Ads API](#google-ads-api) | 5 | [`apis/google.md`](apis/google.md) |
| [Google Maps](#google-maps) | 5 | — |
| [Naver](#naver) | 5 | — |
| [Threads API](#threads-api) | 5 | [`apis/threads.md`](apis/threads.md) |
| [Ahrefs API](#ahrefs-api) | 4 | [`apis/ahrefs.md`](apis/ahrefs.md) |
| [Bing](#bing) | 4 | — |
| [ERNIE answers API](#ernie-answers-api) | 4 | [`apis/ernie.md`](apis/ernie.md) |
| [JD.com API](#jdcom-api) | 4 | [`apis/jd.md`](apis/jd.md) |
| [Qwen answers API](#qwen-answers-api) | 4 | [`apis/qwen.md`](apis/qwen.md) |
| [Xianyu API](#xianyu-api) | 4 | [`apis/xianyu.md`](apis/xianyu.md) |
| [AliExpress API](#aliexpress-api) | 3 | [`apis/aliexpress.md`](apis/aliexpress.md) |
| [App Store API](#app-store-api) | 3 | [`apis/app_store.md`](apis/app_store.md) |
| [Baidu search and AI answers API](#baidu-search-and-ai-answers-api) | 3 | [`apis/baidu.md`](apis/baidu.md) |
| [DeepSeek answers API](#deepseek-answers-api) | 3 | [`apis/deepseek.md`](apis/deepseek.md) |
| [Doubao answers API](#doubao-answers-api) | 3 | [`apis/doubao.md`](apis/doubao.md) |
| [Google Play API](#google-play-api) | 3 | [`apis/google_play.md`](apis/google_play.md) |
| [Similarweb API](#similarweb-api) | 3 | [`apis/similarweb.md`](apis/similarweb.md) |
| [Telegram API](#telegram-api) | 3 | [`apis/telegram.md`](apis/telegram.md) |
| [Airbnb API](#airbnb-api) | 2 | [`apis/airbnb.md`](apis/airbnb.md) |
| [Alibaba.com](#alibabacom) | 2 | — |
| [ChatGPT answers API](#chatgpt-answers-api) | 2 | [`apis/chatgpt.md`](apis/chatgpt.md) |
| [Claude](#claude) | 2 | — |
| [Company data](#company-data) | 2 | — |
| [Douban](#douban) | 2 | — |
| [eBay API](#ebay-api) | 2 | [`apis/ebay.md`](apis/ebay.md) |
| [Etsy API](#etsy-api) | 2 | [`apis/etsy.md`](apis/etsy.md) |
| [G2](#g2) | 2 | — |
| [Grok](#grok) | 2 | — |
| [Indeed API](#indeed-api) | 2 | [`apis/indeed.md`](apis/indeed.md) |
| [Meta AI](#meta-ai) | 2 | — |
| [Perplexity answers API](#perplexity-answers-api) | 2 | [`apis/perplexity.md`](apis/perplexity.md) |
| [Pinduoduo API](#pinduoduo-api) | 2 | [`apis/pinduoduo.md`](apis/pinduoduo.md) |
| [Pinterest API](#pinterest-api) | 2 | [`apis/pinterest.md`](apis/pinterest.md) |
| [Quark](#quark) | 2 | — |
| [Semrush API](#semrush-api) | 2 | [`apis/semrush.md`](apis/semrush.md) |
| [Shopee API](#shopee-api) | 2 | [`apis/shopee.md`](apis/shopee.md) |
| [Taobao API](#taobao-api) | 2 | [`apis/taobao.md`](apis/taobao.md) |
| [Temu API](#temu-api) | 2 | [`apis/temu.md`](apis/temu.md) |
| [Yuanbao answers API](#yuanbao-answers-api) | 2 | [`apis/yuanbao.md`](apis/yuanbao.md) |
| [Zillow API](#zillow-api) | 2 | [`apis/zillow.md`](apis/zillow.md) |
| [Ant Afu](#ant-afu) | 1 | — |
| [AI prompt volume](#ai-prompt-volume) | 1 | — |
| [Bing China](#bing-china) | 1 | — |
| [Brave](#brave) | 1 | — |
| [Copilot answers API](#copilot-answers-api) | 1 | [`apis/copilot.md`](apis/copilot.md) |
| [Dewu](#dewu) | 1 | — |
| [DuckDuckGo](#duckduckgo) | 1 | — |
| [Gemini answers API](#gemini-answers-api) | 1 | [`apis/gemini.md`](apis/gemini.md) |
| [Glassdoor](#glassdoor) | 1 | — |
| [GPT Image](#gpt-image) | 1 | — |
| [Hailuo](#hailuo) | 1 | — |
| [Hongguo](#hongguo) | 1 | — |
| [Kimi](#kimi) | 1 | — |
| [Kling](#kling) | 1 | — |
| [MAGI](#magi) | 1 | — |
| [Metaso](#metaso) | 1 | — |
| [Nano Banana](#nano-banana) | 1 | — |
| [PixVerse](#pixverse) | 1 | — |
| [Seedance](#seedance) | 1 | — |
| [Seedream](#seedream) | 1 | — |
| [Shopify](#shopify) | 1 | — |
| [iFLYTEK Spark](#iflytek-spark) | 1 | — |
| [Baidu Tieba API](#baidu-tieba-api) | 1 | [`apis/tieba.md`](apis/tieba.md) |
| [Tripadvisor](#tripadvisor) | 1 | — |
| [Trustpilot](#trustpilot) | 1 | — |
| [Upwork](#upwork) | 1 | — |
| [Walmart](#walmart) | 1 | — |
| [Wan](#wan) | 1 | — |
| [Yahoo](#yahoo) | 1 | — |
| [Yelp](#yelp) | 1 | — |
| [Zhipu](#zhipu) | 1 | — |

## WeChat Official Accounts API

| Endpoint | ID | Price |
|---|---|---|
| [WeChat Official Account articles API](apis/wechat_mp/accounts/articles/list.md) | `wechat_mp.accounts.articles.list` | $0.0200 / call |
| [WeChat Official Account profile API](apis/wechat_mp/accounts/get.md) | `wechat_mp.accounts.get` | $0.0200 / call |
| [WeChat Official Account owner API](apis/wechat_mp/accounts/owner/get.md) | `wechat_mp.accounts.owner.get` | $0.1 / call |
| [WeChat Official Account name search API](apis/wechat_mp/accounts/search.md) | `wechat_mp.accounts.search` | $0.05635 / item |
| [WeChat Official Account article comments API](apis/wechat_mp/articles/comments/list.md) | `wechat_mp.articles.comments.list` | $0.0200 / call |
| [WeChat Official Account article with its stats API](apis/wechat_mp/articles/full/get.md) | `wechat_mp.articles.full.get` | $0.0400 / call |
| [WeChat Official Account article detail API](apis/wechat_mp/articles/get.md) | `wechat_mp.articles.get` | $0.0200 / call |
| [WeChat Official Account article stats API](apis/wechat_mp/articles/metrics.md) | `wechat_mp.articles.metrics` | $0.0200 / call |
| [WeChat Official Account 100k+ article ranking API](apis/wechat_mp/articles/top_reads/list.md) | `wechat_mp.articles.top_reads.list` | $0.0120 / call |
| [WeChat Official Account low-follower viral articles API](apis/wechat_mp/articles/trending.md) | `wechat_mp.articles.trending` | $0.0600 / call |
| [WeChat Official Account comment replies API](apis/wechat_mp/comments/replies/list.md) | `wechat_mp.comments.replies.list` | $0.0200 / call |

## WeChat Channels API

| Endpoint | ID | Price |
|---|---|---|
| [WeChat Channels account profile (backup) API](apis/wechat_channels/backup/users/get.md) | `wechat_channels.backup.users.get` | $0.0300 / call |
| [WeChat Channels account videos (backup) API](apis/wechat_channels/backup/users/videos/list.md) | `wechat_channels.backup.users.videos.list` | $0.0600 / call |
| [WeChat Channels video search (backup) API](apis/wechat_channels/backup/videos/search.md) | `wechat_channels.backup.videos.search` | $0.1 / call |
| [WeChat Channels collection videos API](apis/wechat_channels/collections/videos/list.md) | `wechat_channels.collections.videos.list` | $0.0200 / call |
| [WeChat Channels comment replies API](apis/wechat_channels/comments/replies/list.md) | `wechat_channels.comments.replies.list` | $0.0150 / call |
| [WeChat Channels account collections API](apis/wechat_channels/users/collections/list.md) | `wechat_channels.users.collections.list` | $0.0200 / call |
| [WeChat Channels account profile API](apis/wechat_channels/users/get.md) | `wechat_channels.users.get` | $0.0200 / call |
| [WeChat Channels live replays API](apis/wechat_channels/users/live_replays/list.md) | `wechat_channels.users.live_replays.list` | $0.0200 / call |
| [WeChat Channels account search API](apis/wechat_channels/users/search.md) | `wechat_channels.users.search` | $0.0600 / call |
| [WeChat Channels account videos API](apis/wechat_channels/users/videos/list.md) | `wechat_channels.users.videos.list` | $0.0200 / call |
| [WeChat Channels video comments API](apis/wechat_channels/videos/comments/list.md) | `wechat_channels.videos.comments.list` | $0.0200 / call |
| [WeChat Channels video detail API](apis/wechat_channels/videos/get.md) | `wechat_channels.videos.get` | $0.0200 / call |
| [WeChat Channels video download API](apis/wechat_channels/videos/media/get.md) | `wechat_channels.videos.media.get` | $0.0200 / call |
| [WeChat Channels video stats API](apis/wechat_channels/videos/metrics.md) | `wechat_channels.videos.metrics` | $0.0150 / call |
| [WeChat Channels video search API](apis/wechat_channels/videos/search.md) | `wechat_channels.videos.search` | $0.0200 / call |
| [WeChat Channels video share link API](apis/wechat_channels/videos/share_link/get.md) | `wechat_channels.videos.share_link.get` | $0.0200 / call |
| [WeChat Channels video transcript API](apis/wechat_channels/videos/transcript/get.md) | `wechat_channels.videos.transcript.get` | $0.0200 / call, plus each minute recognised |

## WeChat Search API

| Endpoint | ID | Price |
|---|---|---|
| [WeChat Official Account live search API](apis/wechat/accounts/search.md) | `wechat.accounts.search` | $0.0200 / call |
| [WeChat AI Search answers (beta) API](apis/wechat/ai_search/get.md) | `wechat.ai_search.get` | $0.25356 / call |
| [WeChat Search articles and videos (backup) API](apis/wechat/backup/posts/search.md) | `wechat.backup.posts.search` | $0.1 / call |
| [WeChat Index API](apis/wechat/index/keywords/history.md) | `wechat.index.keywords.history` | $0.1 / call |
| [WeChat Search suggestions API](apis/wechat/keywords/related.md) | `wechat.keywords.related` | $0.1 / call |
| [WeChat mini program search API](apis/wechat/miniprograms/search.md) | `wechat.miniprograms.search` | $0.1 / call |
| [WeChat Search articles and videos API](apis/wechat/posts/search.md) | `wechat.posts.search` | $0.0200 / call |

## Xiaohongshu (RedNote) API

| Endpoint | ID | Price |
|---|---|---|
| [Xiaohongshu (RedNote) Diandian app answers API](apis/xiaohongshu/app/diandian/get.md) | `xiaohongshu.app.diandian.get` | $0.25356 / call |
| [Xiaohongshu (RedNote) comment replies API](apis/xiaohongshu/comments/replies/list.md) | `xiaohongshu.comments.replies.list` | $0.0200 / call |
| [Xiaohongshu (RedNote) Diandian answers API](apis/xiaohongshu/diandian/get.md) | `xiaohongshu.diandian.get` | $0.12684 / call |
| [Xiaohongshu (RedNote) image search API](apis/xiaohongshu/images/search.md) | `xiaohongshu.images.search` | $0.0200 / call |
| [Xiaohongshu (RedNote) search suggestions API](apis/xiaohongshu/keywords/related.md) | `xiaohongshu.keywords.related` | $0.0200 / call |
| [Xiaohongshu (RedNote) breakout notes by small creators API](apis/xiaohongshu/notes/breakout/list.md) | `xiaohongshu.notes.breakout.list` | $0.0150 / call |
| [Xiaohongshu (RedNote) note comments API](apis/xiaohongshu/notes/comments/list.md) | `xiaohongshu.notes.comments.list` | $0.0200 / call |
| [Xiaohongshu (RedNote) note detail API](apis/xiaohongshu/notes/get.md) | `xiaohongshu.notes.get` | $0.0200 / call |
| [RedNote (Xiaohongshu) image downloader, originals and live photos API](apis/xiaohongshu/notes/media/get.md) | `xiaohongshu.notes.media.get` | $0.0200 / call |
| [Xiaohongshu (RedNote) note search API](apis/xiaohongshu/notes/search.md) | `xiaohongshu.notes.search` | $0.0200 / call |
| [Xiaohongshu (RedNote) PGY creator audience profile API](apis/xiaohongshu/pgy/creators/audience/get.md) | `xiaohongshu.pgy.creators.audience.get` | $0.0400 / call |
| [Xiaohongshu (RedNote) PGY creator core figures history API](apis/xiaohongshu/pgy/creators/costs/history.md) | `xiaohongshu.pgy.creators.costs.history` | $0.0400 / call |
| [Xiaohongshu (RedNote) PGY creator costs and data summary API](apis/xiaohongshu/pgy/creators/costs/metrics.md) | `xiaohongshu.pgy.creators.costs.metrics` | $0.0400 / call |
| [Xiaohongshu (RedNote) PGY creator follower history API](apis/xiaohongshu/pgy/creators/followers/history.md) | `xiaohongshu.pgy.creators.followers.history` | $0.0400 / call |
| [Xiaohongshu (RedNote) PGY creator follower summary API](apis/xiaohongshu/pgy/creators/followers/metrics.md) | `xiaohongshu.pgy.creators.followers.metrics` | $0.0400 / call |
| [Xiaohongshu (RedNote) PGY creator detail API](apis/xiaohongshu/pgy/creators/get.md) | `xiaohongshu.pgy.creators.get` | $0.0400 / call |
| [Xiaohongshu (RedNote) PGY creator metrics API](apis/xiaohongshu/pgy/creators/metrics.md) | `xiaohongshu.pgy.creators.metrics` | $0.0400 / call |
| [Xiaohongshu (RedNote) PGY creator notes API](apis/xiaohongshu/pgy/creators/notes/list.md) | `xiaohongshu.pgy.creators.notes.list` | $0.0400 / call |
| [Xiaohongshu (RedNote) PGY similar creators API](apis/xiaohongshu/pgy/creators/related.md) | `xiaohongshu.pgy.creators.related` | $0.0400 / call |
| [Xiaohongshu (RedNote) PGY creator search API](apis/xiaohongshu/pgy/creators/search.md) | `xiaohongshu.pgy.creators.search` | $0.0400 / call |
| [Xiaohongshu (RedNote) PGY keyword search index API](apis/xiaohongshu/pgy/keywords/history.md) | `xiaohongshu.pgy.keywords.history` | $0.0400 / call |
| [Xiaohongshu (RedNote) PGY keyword overview API](apis/xiaohongshu/pgy/keywords/metrics.md) | `xiaohongshu.pgy.keywords.metrics` | $0.0450 / call |
| [Xiaohongshu (RedNote) PGY related keywords API](apis/xiaohongshu/pgy/keywords/related.md) | `xiaohongshu.pgy.keywords.related` | $0.0400 / call |
| [Xiaohongshu (RedNote) livestream buyer search API](apis/xiaohongshu/pgy/live_creators/search.md) | `xiaohongshu.pgy.live_creators.search` | $0.0450 / call |
| [Xiaohongshu (RedNote) PGY note metrics API](apis/xiaohongshu/pgy/notes/get.md) | `xiaohongshu.pgy.notes.get` | $0.0400 / call |
| [Xiaohongshu (RedNote) PGY trending notes API](apis/xiaohongshu/pgy/notes/trending.md) | `xiaohongshu.pgy.notes.trending` | $0.0400 / call |
| [Xiaohongshu (RedNote) PGY content search API](apis/xiaohongshu/pgy/posts/search.md) | `xiaohongshu.pgy.posts.search` | $0.0350 / call |
| [Xiaohongshu (RedNote) product detail API](apis/xiaohongshu/shop/products/get.md) | `xiaohongshu.shop.products.get` | $0.0200 / call |
| [Xiaohongshu (RedNote) product reviews API](apis/xiaohongshu/shop/products/reviews/list.md) | `xiaohongshu.shop.products.reviews.list` | $0.0200 / call |
| [Xiaohongshu (RedNote) product search API](apis/xiaohongshu/shop/products/search.md) | `xiaohongshu.shop.products.search` | $0.0200 / call |
| [Xiaohongshu (RedNote) storefront profile API](apis/xiaohongshu/shop/sellers/get.md) | `xiaohongshu.shop.sellers.get` | $0.0450 / call |
| [Xiaohongshu (RedNote) shop inventory API](apis/xiaohongshu/shop/sellers/products/list.md) | `xiaohongshu.shop.sellers.products.list` | $0.0450 / call |
| [Xiaohongshu (RedNote) topic detail API](apis/xiaohongshu/topics/get.md) | `xiaohongshu.topics.get` | $0.0200 / call |
| [Xiaohongshu (RedNote) topic notes API](apis/xiaohongshu/topics/notes/list.md) | `xiaohongshu.topics.notes.list` | $0.0200 / call |
| [Xiaohongshu (RedNote) trends API](apis/xiaohongshu/trends/list.md) | `xiaohongshu.trends.list` | $0.0200 / call |
| [Xiaohongshu (RedNote) user profile API](apis/xiaohongshu/users/get.md) | `xiaohongshu.users.get` | $0.0200 / call |
| [Xiaohongshu (RedNote) user notes API](apis/xiaohongshu/users/notes/list.md) | `xiaohongshu.users.notes.list` | $0.0200 / call |
| [Xiaohongshu (RedNote) user search API](apis/xiaohongshu/users/search.md) | `xiaohongshu.users.search` | $0.0200 / call |
| [Xiaohongshu (RedNote) video note with its video and subtitles API](apis/xiaohongshu/videos/get.md) | `xiaohongshu.videos.get` | $0.0200 / call |
| [RedNote (Xiaohongshu) video downloader API](apis/xiaohongshu/videos/media/get.md) | `xiaohongshu.videos.media.get` | $0.0200 / call |
| [Xiaohongshu (RedNote) video transcript (video to text) API](apis/xiaohongshu/videos/transcript/get.md) | `xiaohongshu.videos.transcript.get` | $0.0200 / call, plus each minute recognised |
| [Xiaohongshu (RedNote) Diandian web answers with screenshots API](apis/xiaohongshu/web/diandian/get.md) | `xiaohongshu.web.diandian.get` | $0.25356 / call |

## Douyin API

| Endpoint | ID | Price |
|---|---|---|
| [Douyin AI Search answers API](apis/douyin/ai_search/get.md) | `douyin.ai_search.get` | $0.03036 / call |
| [Douyin user videos (backup) API](apis/douyin/backup/users/videos/list.md) | `douyin.backup.users.videos.list` | $0.0300 / call |
| [Douyin video search (backup) API](apis/douyin/backup/videos/search.md) | `douyin.backup.videos.search` | $0.0300 / call |
| [Douyin comment replies API](apis/douyin/comments/replies/list.md) | `douyin.comments.replies.list` | $0.0020 / call |
| [Douyin hashtag search API](apis/douyin/hashtags/search.md) | `douyin.hashtags.search` | $0.0200 / call |
| [Douyin hashtag videos API](apis/douyin/hashtags/videos/list.md) | `douyin.hashtags.videos.list` | $0.0020 / call |
| [Douyin trend-index brand trends API](apis/douyin/index/brands/history.md) | `douyin.index.brands.history` | $0.0020 / call |
| [Douyin trend-index brand comparison API](apis/douyin/index/brands/metrics.md) | `douyin.index.brands.metrics` | $0.0020 / call |
| [Douyin trend-index creator follower profile API](apis/douyin/index/creators/audience/get.md) | `douyin.index.creators.audience.get` | $0.0020 / call |
| [Douyin trend-index creator core metrics API](apis/douyin/index/creators/metrics.md) | `douyin.index.creators.metrics` | $0.0020 / call |
| [Douyin trend-index creator top videos API](apis/douyin/index/creators/videos/list.md) | `douyin.index.creators.videos.list` | $0.0020 / call |
| [Douyin trend-index keyword audience API](apis/douyin/index/keywords/audience/get.md) | `douyin.index.keywords.audience.get` | $0.0020 / call |
| [Douyin trend-index keyword trends API](apis/douyin/index/keywords/history.md) | `douyin.index.keywords.history` | $0.0060 / call |
| [Douyin trend-index related keywords API](apis/douyin/index/keywords/related.md) | `douyin.index.keywords.related` | $0.0020 / call |
| [Douyin trend-index live hot topics API](apis/douyin/index/trends/list.md) | `douyin.index.trends.list` | $0.0020 / call |
| [Douyin trend-index keyword hot videos API](apis/douyin/index/videos/search.md) | `douyin.index.videos.search` | $0.0020 / call |
| [Douyin search suggestions API](apis/douyin/keywords/related.md) | `douyin.keywords.related` | $0.0200 / call |
| [Douyin live room status API](apis/douyin/live/rooms/get.md) | `douyin.live.rooms.get` | $0.0020 / call |
| [Douyin live search API](apis/douyin/lives/search.md) | `douyin.lives.search` | $0.0200 / call |
| [Douyin music detail API](apis/douyin/music/get.md) | `douyin.music.get` | $0.0020 / call |
| [Douyin music search API](apis/douyin/music/search.md) | `douyin.music.search` | $0.0200 / call |
| [Douyin product detail API](apis/douyin/shop/products/get.md) | `douyin.shop.products.get` | $0.0250 / call |
| [Douyin product reviews API](apis/douyin/shop/products/reviews/list.md) | `douyin.shop.products.reviews.list` | $0.0250 / call |
| [Douyin product search API](apis/douyin/shop/products/search.md) | `douyin.shop.products.search` | $0.0250 / call |
| [Douyin videos using a sound API](apis/douyin/tracks/videos/list.md) | `douyin.tracks.videos.list` | $0.0020 / call |
| [Douyin trending keyword history API](apis/douyin/trends/history/list.md) | `douyin.trends.history.list` | $0.0020 / call |
| [Douyin hot search board API](apis/douyin/trends/list.md) | `douyin.trends.list` | $0.0020 / call |
| [Douyin creator profiles in bulk API](apis/douyin/users/batch/get.md) | `douyin.users.batch.get` | $0.00115 / item |
| [Douyin user profile API](apis/douyin/users/get.md) | `douyin.users.get` | $0.0020 / call |
| [Douyin creator engagement and follower trends API](apis/douyin/users/history.md) | `douyin.users.history` | $0.0020 / call |
| [Douyin user search API](apis/douyin/users/search.md) | `douyin.users.search` | $0.0020 / call |
| [Douyin user videos API](apis/douyin/users/videos/list.md) | `douyin.users.videos.list` | $0.0020 / call |
| [Douyin posts in bulk API](apis/douyin/videos/batch/get.md) | `douyin.videos.batch.get` | $0.00115 / item |
| [Douyin hot video comment keywords API](apis/douyin/videos/comment_keywords/list.md) | `douyin.videos.comment_keywords.list` | $0.0025 / call |
| [Douyin video comments API](apis/douyin/videos/comments/list.md) | `douyin.videos.comments.list` | $0.0020 / call |
| [Douyin video detail API](apis/douyin/videos/get.md) | `douyin.videos.get` | $0.0020 / call |
| [Douyin hot video likes by province API](apis/douyin/videos/like_provinces/list.md) | `douyin.videos.like_provinces.list` | $0.0030 / call |
| [Douyin video downloader, no watermark API](apis/douyin/videos/media/get.md) | `douyin.videos.media.get` | $0.0020 / call |
| [Douyin video play count API](apis/douyin/videos/metrics.md) | `douyin.videos.metrics` | $0.0020 / call |
| [Douyin related videos API](apis/douyin/videos/related.md) | `douyin.videos.related` | $0.0020 / call |
| [Douyin video search API](apis/douyin/videos/search.md) | `douyin.videos.search` | $0.0200 / call |
| [Douyin video transcript (video to text) API](apis/douyin/videos/transcript/get.md) | `douyin.videos.transcript.get` | $0.0020 / call, plus each minute recognised |
| [Douyin trending videos API](apis/douyin/videos/trending.md) | `douyin.videos.trending` | $0.0020 / call |
| [Douyin Xingtu creator audience (backup) API](apis/douyin/xingtu/backup/creators/audience/get.md) | `douyin.xingtu.backup.creators.audience.get` | $0.0400 / call |
| [Douyin Xingtu marketing calendar API](apis/douyin/xingtu/campaigns/list.md) | `douyin.xingtu.campaigns.list` | $0.0040 / call |
| [Douyin Xingtu creator audience API](apis/douyin/xingtu/creators/audience/get.md) | `douyin.xingtu.creators.audience.get` | $0.0040 / call |
| [Douyin Xingtu creator content mix API](apis/douyin/xingtu/creators/content_mix/get.md) | `douyin.xingtu.creators.content_mix.get` | $0.0040 / call |
| [Douyin Xingtu creator conversion API](apis/douyin/xingtu/creators/conversion/get.md) | `douyin.xingtu.creators.conversion.get` | $0.0040 / call |
| [Douyin Xingtu creator profile API](apis/douyin/xingtu/creators/get.md) | `douyin.xingtu.creators.get` | $0.0040 / call |
| [Douyin Xingtu creator content keywords API](apis/douyin/xingtu/creators/keywords/get.md) | `douyin.xingtu.creators.keywords.get` | $0.0020 / call |
| [Douyin Xingtu creator metrics API](apis/douyin/xingtu/creators/metrics.md) | `douyin.xingtu.creators.metrics` | $0.0040 / call |
| [Douyin Xingtu creator rate card API](apis/douyin/xingtu/creators/rates/get.md) | `douyin.xingtu.creators.rates.get` | $0.0400 / call |
| [Douyin Xingtu creator index scores API](apis/douyin/xingtu/creators/scores/get.md) | `douyin.xingtu.creators.scores.get` | $0.0080 / call |
| [Douyin Xingtu creator search API](apis/douyin/xingtu/creators/search.md) | `douyin.xingtu.creators.search` | $0.0040 / call |
| [Douyin Xingtu creator video performance API](apis/douyin/xingtu/creators/videos/list.md) | `douyin.xingtu.creators.videos.list` | $0.0040 / call |
| [Douyin Xingtu video report: plays and completion rate API](apis/douyin/xingtu/videos/get.md) | `douyin.xingtu.videos.get` | $0.0040 / call |

## TikTok API

| Endpoint | ID | Price |
|---|---|---|
| [TikTok Ads Library ad detail API](apis/tiktok/ads/get.md) | `tiktok.ads.get` | $0.0020 / call |
| [TikTok Ads Library search by country API](apis/tiktok/ads/region/search.md) | `tiktok.ads.region.search` | $0.0020 / call |
| [TikTok Ads Library search API](apis/tiktok/ads/search.md) | `tiktok.ads.search` | $0.0020 / call |
| [TikTok comment replies API](apis/tiktok/comments/replies/list.md) | `tiktok.comments.replies.list` | $0.0020 / call |
| [TikTok Creative Center Top Ad detail API](apis/tiktok/creative_center/ads/get.md) | `tiktok.creative_center.ads.get` | $0.0020 / call |
| [TikTok Creative Center Top Ad second by second API](apis/tiktok/creative_center/ads/metrics.md) | `tiktok.creative_center.ads.metrics` | $0.0020 / call |
| [TikTok Creative Center Top Ads search API](apis/tiktok/creative_center/ads/search.md) | `tiktok.creative_center.ads.search` | $0.0020 / call |
| [TikTok Creative Center Top Ads material detail API](apis/tiktok/creative_center/ads/top/get.md) | `tiktok.creative_center.ads.top.get` | $0.0020 / call |
| [TikTok Creative Center Top Ads by country API](apis/tiktok/creative_center/ads/top/list.md) | `tiktok.creative_center.ads.top.list` | $0.0700 / call |
| [TikTok Top Ads search by keyword and country API](apis/tiktok/creative_center/ads/top/search.md) | `tiktok.creative_center.ads.top.search` | $0.12 / call |
| [TikTok hashtag videos API](apis/tiktok/hashtags/videos/list.md) | `tiktok.hashtags.videos.list` | $0.0020 / call |
| [TikTok sound detail API](apis/tiktok/music/get.md) | `tiktok.music.get` | $0.0010 / call |
| [TikTok sound videos API](apis/tiktok/music/videos/list.md) | `tiktok.music.videos.list` | $0.0010 / call |
| [TikTok Shop categories API](apis/tiktok/shop/categories/list.md) | `tiktok.shop.categories.list` | $0.0020 / call |
| [TikTok Shop category products API](apis/tiktok/shop/categories/products/list.md) | `tiktok.shop.categories.products.list` | $0.0020 / call |
| [TikTok Shop creator sales API](apis/tiktok/shop/creators/get.md) | `tiktok.shop.creators.get` | $0.0015 / call |
| [TikTok Shop creator showcase API](apis/tiktok/shop/creators/products/list.md) | `tiktok.shop.creators.products.list` | $0.0025 / call |
| [TikTok Shop keyword suggestions API](apis/tiktok/shop/keywords/related.md) | `tiktok.shop.keywords.related` | $0.0020 / call |
| [TikTok Shop product detail API](apis/tiktok/shop/products/get.md) | `tiktok.shop.products.get` | $0.0020 / call |
| [TikTok Shop product reviews API](apis/tiktok/shop/products/reviews/list.md) | `tiktok.shop.products.reviews.list` | $0.0020 / call |
| [TikTok Shop product search API](apis/tiktok/shop/products/search.md) | `tiktok.shop.products.search` | $0.0020 / call |
| [TikTok Shop variant prices API](apis/tiktok/shop/products/skus/list.md) | `tiktok.shop.products.skus.list` | $0.0020 / call |
| [TikTok Shop best sellers API](apis/tiktok/shop/products/trending.md) | `tiktok.shop.products.trending` | $0.0020 / call |
| [TikTok Shop seller products API](apis/tiktok/shop/sellers/products/list.md) | `tiktok.shop.sellers.products.list` | $0.0020 / call |
| [TikTok hashtag ranking snapshots API](apis/tiktok/trends/history/list.md) | `tiktok.trends.history.list` | $0.0020 / call |
| [TikTok trending hashtags API](apis/tiktok/trends/list.md) | `tiktok.trends.list` | $0.0020 / call |
| [TikTok audience by country API](apis/tiktok/users/audience/metrics.md) | `tiktok.users.audience.metrics` | $0.0350 / call |
| [TikTok user followers API](apis/tiktok/users/followers/list.md) | `tiktok.users.followers.list` | $0.0020 / call |
| [TikTok user following API](apis/tiktok/users/following/list.md) | `tiktok.users.following.list` | $0.0020 / call |
| [TikTok user profile API](apis/tiktok/users/get.md) | `tiktok.users.get` | $0.0020 / call |
| [TikTok account region API](apis/tiktok/users/region/get.md) | `tiktok.users.region.get` | $0.0025 / call |
| [TikTok user search API](apis/tiktok/users/search.md) | `tiktok.users.search` | $0.0020 / call |
| [TikTok user videos API](apis/tiktok/users/videos/list.md) | `tiktok.users.videos.list` | $0.0020 / call |
| [TikTok video comments API](apis/tiktok/videos/comments/list.md) | `tiktok.videos.comments.list` | $0.0020 / call |
| [TikTok video detail API](apis/tiktok/videos/get.md) | `tiktok.videos.get` | $0.0020 / call |
| [TikTok video downloader, no watermark API](apis/tiktok/videos/media/get.md) | `tiktok.videos.media.get` | $0.0020 / call |
| [TikTok video search API](apis/tiktok/videos/search.md) | `tiktok.videos.search` | $0.0020 / call |
| [TikTok video transcript API](apis/tiktok/videos/transcript/get.md) | `tiktok.videos.transcript.get` | $0.0020 / call |
| [TikTok For You feed sample API](apis/tiktok/videos/trending.md) | `tiktok.videos.trending` | $0.0015 / call |

## Google Search API

| Endpoint | ID | Price |
|---|---|---|
| [Google AI Mode answers API](apis/google_search/ai_mode/get.md) | `google_search.ai_mode.get` | $0.00372 / call |
| [Google AI Overviews API](apis/google_search/ai_overviews/get.md) | `google_search.ai_overviews.get` | $0.00192 / call |
| [Google Flights price calendar API](apis/google_search/flights/calendar/list.md) | `google_search.flights.calendar.list` | $0.0030 / call |
| [Google Flights search API](apis/google_search/flights/search.md) | `google_search.flights.search` | $0.0030 / call |
| [Google AI Overviews (full) API](apis/google_search/full/ai_overviews/get.md) | `google_search.full.ai_overviews.get` | $0.00564 / call |
| [Google SERP API](apis/google_search/full/results/search.md) | `google_search.full.results.search` | $0.00138 / call |
| [Google hotel details and offers API](apis/google_search/hotels/get.md) | `google_search.hotels.get` | $0.0030 / call |
| [Google Hotels search API](apis/google_search/hotels/search.md) | `google_search.hotels.search` | $0.0030 / call |
| [Google Images search API](apis/google_search/images/search.md) | `google_search.images.search` | $0.0009 / call |
| [Google Jobs search API](apis/google_search/jobs/search.md) | `google_search.jobs.search` | $0.0020 / call |
| [Google Trends comparison API](apis/google_search/keywords/comparison/list.md) | `google_search.keywords.comparison.list` | $0.0040 / call |
| [Google search interest over time API](apis/google_search/keywords/history.md) | `google_search.keywords.history` | $0.0040 / call |
| [Google search interest by region API](apis/google_search/keywords/regions/list.md) | `google_search.keywords.regions.list` | $0.0040 / call |
| [Google autocomplete API](apis/google_search/keywords/related.md) | `google_search.keywords.related` | $0.0009 / call |
| [Google Trends top and rising queries API](apis/google_search/keywords/rising/list.md) | `google_search.keywords.rising.list` | $0.0040 / call |
| [Google Trending Now searches API](apis/google_search/keywords/trending/list.md) | `google_search.keywords.trending.list` | $0.0040 / call |
| [Google keyword search volume API](apis/google_search/keywords/volume/get.md) | `google_search.keywords.volume.get` | $0.162 / call |
| [Google Lens image search API](apis/google_search/lens/search.md) | `google_search.lens.search` | $0.0015 / call |
| [Google redirect link resolver API](apis/google_search/links/list.md) | `google_search.links.list` | $0.00018 / call |
| [Google local results API](apis/google_search/local_results/search.md) | `google_search.local_results.search` | $0.0003 / call |
| [Google News search API](apis/google_search/news/search.md) | `google_search.news.search` | $0.0007 / call |
| [Google Patents search API](apis/google_search/patents/search.md) | `google_search.patents.search` | $0.0009 / call |
| [Google Shopping search API](apis/google_search/products/search.md) | `google_search.products.search` | $0.0010 / call |
| [Google search results API](apis/google_search/results/search.md) | `google_search.results.search` | $0.0009 / call |
| [Google Scholar search API](apis/google_search/scholar/search.md) | `google_search.scholar.search` | $0.0020 / call |
| [Google search with page text API](apis/google_search/sources/search.md) | `google_search.sources.search` | $0.0075 / call |
| [Google Videos search API](apis/google_search/videos/search.md) | `google_search.videos.search` | $0.0015 / call |

## Instagram API

| Endpoint | ID | Price |
|---|---|---|
| [Instagram comment replies API](apis/instagram/comments/replies/list.md) | `instagram.comments.replies.list` | $0.0020 / call |
| [Instagram hashtag posts API](apis/instagram/hashtags/posts/list.md) | `instagram.hashtags.posts.list` | $0.0020 / call |
| [Instagram hashtag posts by date API](apis/instagram/hashtags/search.md) | `instagram.hashtags.search` | $0.0025 / call |
| [Instagram location API](apis/instagram/locations/get.md) | `instagram.locations.get` | $0.0020 / call |
| [Instagram location posts API](apis/instagram/locations/posts/list.md) | `instagram.locations.posts.list` | $0.0020 / call |
| [Instagram post comments API](apis/instagram/posts/comments/list.md) | `instagram.posts.comments.list` | $0.0020 / call |
| [Instagram post detail API](apis/instagram/posts/get.md) | `instagram.posts.get` | $0.0020 / call |
| [Instagram post likers API](apis/instagram/posts/likers/list.md) | `instagram.posts.likers.list` | $0.0020 / call |
| [Instagram video and photo downloader API](apis/instagram/posts/media/get.md) | `instagram.posts.media.get` | $0.0020 / call |
| [Instagram video transcript API](apis/instagram/posts/transcript/get.md) | `instagram.posts.transcript.get` | $0.0020 / call |
| [Instagram reels search API](apis/instagram/reels/search.md) | `instagram.reels.search` | $0.0020 / call |
| [Instagram profiles in bulk API](apis/instagram/users/batch/get.md) | `instagram.users.batch.get` | $0.00115 / item |
| [Instagram followers API](apis/instagram/users/followers/list.md) | `instagram.users.followers.list` | $0.0030 / call |
| [Instagram following API](apis/instagram/users/following/list.md) | `instagram.users.following.list` | $0.0030 / call |
| [Instagram user profile API](apis/instagram/users/get.md) | `instagram.users.get` | $0.0011 / call |
| [Instagram account history API](apis/instagram/users/history/get.md) | `instagram.users.history.get` | $0.0015 / call |
| [Instagram user posts API](apis/instagram/users/posts/list.md) | `instagram.users.posts.list` | $0.0020 / call |
| [Instagram similar accounts API](apis/instagram/users/related.md) | `instagram.users.related` | $0.0030 / call |
| [Instagram user search API](apis/instagram/users/search.md) | `instagram.users.search` | $0.0040 / call |
| [Instagram user stories API](apis/instagram/users/stories/list.md) | `instagram.users.stories.list` | $0.0040 / call |
| [Instagram tagged posts API](apis/instagram/users/tagged_posts/list.md) | `instagram.users.tagged_posts.list` | $0.0030 / call |

## X (Twitter) API

| Endpoint | ID | Price |
|---|---|---|
| [X community profile API](apis/x/communities/get.md) | `x.communities.get` | $0.0004 / call |
| [X community members API](apis/x/communities/members/list.md) | `x.communities.members.list` | $0.0004 / item |
| [X community posts API](apis/x/communities/posts/list.md) | `x.communities.posts.list` | $0.0003 / item |
| [X list followers API](apis/x/lists/followers/list.md) | `x.lists.followers.list` | $0.0004 / item |
| [X list members API](apis/x/lists/members/list.md) | `x.lists.members.list` | $0.0004 / item |
| [X list posts API](apis/x/lists/posts/list.md) | `x.lists.posts.list` | $0.0020 / call |
| [X article detail API](apis/x/posts/article/get.md) | `x.posts.article.get` | $0.0020 / call |
| [X post detail API](apis/x/posts/get.md) | `x.posts.get` | $0.0003 / call |
| [X post quotes API](apis/x/posts/quotes/list.md) | `x.posts.quotes.list` | $0.0003 / item |
| [X post replies API](apis/x/posts/replies/list.md) | `x.posts.replies.list` | $0.0020 / call |
| [X post retweeters API](apis/x/posts/retweeters/list.md) | `x.posts.retweeters.list` | $0.0020 / call |
| [X post search API](apis/x/posts/search.md) | `x.posts.search` | $0.0020 / call |
| [X video transcript API](apis/x/posts/transcript/get.md) | `x.posts.transcript.get` | $0.0020 / call |
| [X thread context API](apis/x/threads/posts/list.md) | `x.threads.posts.list` | $0.0003 / item |
| [X trends API](apis/x/trends/list.md) | `x.trends.list` | $0.0090 / call |
| [X user followers API](apis/x/users/followers/list.md) | `x.users.followers.list` | $0.0001 / item |
| [X user following API](apis/x/users/following/list.md) | `x.users.following.list` | $0.0001 / item |
| [X user profile API](apis/x/users/get.md) | `x.users.get` | $0.0004 / item |
| [X user mentions API](apis/x/users/mentions/list.md) | `x.users.mentions.list` | $0.0003 / item |
| [X user posts API](apis/x/users/posts/list.md) | `x.users.posts.list` | $0.0020 / call |
| [X user search API](apis/x/users/search.md) | `x.users.search` | $0.0004 / item |

## Weibo API

| Endpoint | ID | Price |
|---|---|---|
| [Weibo AI Search answers and videos API](apis/weibo/ai_search/get.md) | `weibo.ai_search.get` | $0.02292 / call |
| [Weibo hot search board (backup) API](apis/weibo/backup/trends/list.md) | `weibo.backup.trends.list` | $0.0300 / call |
| [Weibo comment replies API](apis/weibo/comments/replies/list.md) | `weibo.comments.replies.list` | $0.0020 / call |
| [Weibo post comments API](apis/weibo/posts/comments/list.md) | `weibo.posts.comments.list` | $0.0020 / call |
| [Weibo post detail API](apis/weibo/posts/get.md) | `weibo.posts.get` | $0.0020 / call |
| [Weibo post likers API](apis/weibo/posts/likers/list.md) | `weibo.posts.likers.list` | $0.0020 / call |
| [Weibo video and image downloader API](apis/weibo/posts/media/get.md) | `weibo.posts.media.get` | $0.0020 / call |
| [Weibo post reposts API](apis/weibo/posts/reposts/list.md) | `weibo.posts.reposts.list` | $0.0020 / call |
| [Weibo realtime search API](apis/weibo/posts/search.md) | `weibo.posts.search` | $0.0020 / call |
| [Weibo search by date API](apis/weibo/posts/timerange/search.md) | `weibo.posts.timerange.search` | $0.0300 / call |
| [Weibo video transcript (video to text) API](apis/weibo/posts/transcript/get.md) | `weibo.posts.transcript.get` | $0.0020 / call, plus each minute recognised |
| [Weibo topic search API](apis/weibo/topics/search.md) | `weibo.topics.search` | $0.0020 / call |
| [Weibo daily hot search history API](apis/weibo/trends/daily/list.md) | `weibo.trends.daily.list` | $0.0040 / call |
| [Weibo hot search board API](apis/weibo/trends/list.md) | `weibo.trends.list` | $0.0020 / call |
| [Weibo historical hot search snapshot API](apis/weibo/trends/snapshot/list.md) | `weibo.trends.snapshot.list` | $0.0030 / call |
| [Weibo user followers API](apis/weibo/users/followers/list.md) | `weibo.users.followers.list` | $0.0020 / call |
| [Weibo user profile API](apis/weibo/users/get.md) | `weibo.users.get` | $0.0020 / call |
| [Weibo user posts API](apis/weibo/users/posts/list.md) | `weibo.users.posts.list` | $0.0020 / call |
| [Weibo user search API](apis/weibo/users/search.md) | `weibo.users.search` | $0.0020 / call |

## Zhihu API

| Endpoint | ID | Price |
|---|---|---|
| [Zhihu answer comments API](apis/zhihu/answers/comments/list.md) | `zhihu.answers.comments.list` | $0.0020 / call |
| [Zhihu answer detail API](apis/zhihu/answers/get.md) | `zhihu.answers.get` | $0.0020 / call |
| [Zhihu article detail API](apis/zhihu/articles/get.md) | `zhihu.articles.get` | $0.0020 / call |
| [Zhihu column articles API](apis/zhihu/columns/articles/list.md) | `zhihu.columns.articles.list` | $0.0020 / call |
| [Zhihu comment replies API](apis/zhihu/comments/replies/list.md) | `zhihu.comments.replies.list` | $0.0020 / call |
| [Zhihu search suggestions API](apis/zhihu/keywords/related.md) | `zhihu.keywords.related` | $0.0020 / call |
| [Zhihu pin detail API](apis/zhihu/pins/get.md) | `zhihu.pins.get` | $0.0020 / call |
| [Zhihu content search API](apis/zhihu/posts/search.md) | `zhihu.posts.search` | $0.0020 / call |
| [Zhihu question answers API](apis/zhihu/questions/answers/list.md) | `zhihu.questions.answers.list` | $0.0020 / call |
| [Zhihu question detail API](apis/zhihu/questions/get.md) | `zhihu.questions.get` | $0.0020 / call |
| [Zhihu topic search API](apis/zhihu/topics/search.md) | `zhihu.topics.search` | $0.0020 / call |
| [Zhihu hot list API](apis/zhihu/trends/list.md) | `zhihu.trends.list` | $0.0020 / call |
| [Zhihu user answers API](apis/zhihu/users/answers/list.md) | `zhihu.users.answers.list` | $0.0020 / call |
| [Zhihu user articles API](apis/zhihu/users/articles/list.md) | `zhihu.users.articles.list` | $0.0020 / call |
| [Zhihu user followers API](apis/zhihu/users/followers/list.md) | `zhihu.users.followers.list` | $0.0020 / call |
| [Zhihu user profile API](apis/zhihu/users/get.md) | `zhihu.users.get` | $0.0020 / call |
| [Zhihu user pins API](apis/zhihu/users/pins/list.md) | `zhihu.users.pins.list` | $0.0020 / call |
| [Zhihu user search API](apis/zhihu/users/search.md) | `zhihu.users.search` | $0.0020 / call |
| [Zhihu Zhida answers and quotes API](apis/zhihu/zhida/get.md) | `zhihu.zhida.get` | $0.00918 / call |

## Bilibili API

| Endpoint | ID | Price |
|---|---|---|
| [Bilibili user videos (backup) API](apis/bilibili/backup/users/videos/list.md) | `bilibili.backup.users.videos.list` | $0.0300 / call |
| [Bilibili comment replies API](apis/bilibili/comments/replies/list.md) | `bilibili.comments.replies.list` | $0.0020 / call |
| [Bilibili hot searches API](apis/bilibili/trends/list.md) | `bilibili.trends.list` | $0.0020 / call |
| [Bilibili user profile API](apis/bilibili/users/get.md) | `bilibili.users.get` | $0.0020 / call |
| [Bilibili user posts API](apis/bilibili/users/posts/list.md) | `bilibili.users.posts.list` | $0.0020 / call |
| [Bilibili user search API](apis/bilibili/users/search.md) | `bilibili.users.search` | $0.0020 / call |
| [Bilibili user videos API](apis/bilibili/users/videos/list.md) | `bilibili.users.videos.list` | $0.0020 / call |
| [Bilibili video comments API](apis/bilibili/videos/comments/list.md) | `bilibili.videos.comments.list` | $0.0020 / call |
| [Bilibili video danmaku API](apis/bilibili/videos/danmaku/list.md) | `bilibili.videos.danmaku.list` | $0.0020 / call |
| [Bilibili video detail API](apis/bilibili/videos/get.md) | `bilibili.videos.get` | $0.0020 / call |
| [Bilibili video downloader API](apis/bilibili/videos/media/get.md) | `bilibili.videos.media.get` | $0.0020 / call |
| [Bilibili video search API](apis/bilibili/videos/search.md) | `bilibili.videos.search` | $0.0020 / call |
| [Bilibili video transcript (video to text) API](apis/bilibili/videos/transcript/get.md) | `bilibili.videos.transcript.get` | $0.0040 / call, plus each minute recognised |
| [Bilibili popular videos API](apis/bilibili/videos/trending.md) | `bilibili.videos.trending` | $0.0020 / call |

## LinkedIn API

| Endpoint | ID | Price |
|---|---|---|
| [LinkedIn ad detail API](apis/linkedin/ads/get.md) | `linkedin.ads.get` | $0.0020 / call |
| [LinkedIn Ad Library search API](apis/linkedin/ads/search.md) | `linkedin.ads.search` | $0.0020 / call |
| [LinkedIn company page API](apis/linkedin/companies/get.md) | `linkedin.companies.get` | $0.0020 / call |
| [LinkedIn company posts API](apis/linkedin/companies/posts/list.md) | `linkedin.companies.posts.list` | $0.0020 / call |
| [LinkedIn company search API](apis/linkedin/companies/search.md) | `linkedin.companies.search` | $0.0080 / call |
| [LinkedIn job details API](apis/linkedin/jobs/get.md) | `linkedin.jobs.get` | $0.0030 / call |
| [LinkedIn job search API](apis/linkedin/jobs/search.md) | `linkedin.jobs.search` | $0.0008 / call |
| [LinkedIn post comments API](apis/linkedin/posts/comments/list.md) | `linkedin.posts.comments.list` | $0.0050 / call |
| [LinkedIn post detail API](apis/linkedin/posts/get.md) | `linkedin.posts.get` | $0.0020 / call |
| [LinkedIn post search API](apis/linkedin/posts/search.md) | `linkedin.posts.search` | $0.0020 / call |
| [LinkedIn video transcript API](apis/linkedin/posts/transcript/get.md) | `linkedin.posts.transcript.get` | $0.0020 / call |
| [LinkedIn profile API](apis/linkedin/users/get.md) | `linkedin.users.get` | $0.0040 / call |
| [LinkedIn profile posts API](apis/linkedin/users/posts/list.md) | `linkedin.users.posts.list` | $0.0080 / call |

## Reddit API

| Endpoint | ID | Price |
|---|---|---|
| [Reddit post comments API](apis/reddit/posts/comments/list.md) | `reddit.posts.comments.list` | $0.0020 / call |
| [Reddit post detail API](apis/reddit/posts/get.md) | `reddit.posts.get` | $0.0020 / call |
| [Reddit post search API](apis/reddit/posts/search.md) | `reddit.posts.search` | $0.0020 / call |
| [Reddit video transcript API](apis/reddit/posts/transcript/get.md) | `reddit.posts.transcript.get` | $0.0020 / call |
| [Reddit popular posts API](apis/reddit/posts/trending.md) | `reddit.posts.trending` | $0.0020 / call |
| [Reddit community profile API](apis/reddit/subreddits/get.md) | `reddit.subreddits.get` | $0.0020 / call |
| [Reddit community posts API](apis/reddit/subreddits/posts/list.md) | `reddit.subreddits.posts.list` | $0.0020 / call |
| [Reddit community search API](apis/reddit/subreddits/posts/search.md) | `reddit.subreddits.posts.search` | $0.0008 / call |
| [Reddit trending searches API](apis/reddit/trends/list.md) | `reddit.trends.list` | $0.0020 / call |
| [Reddit user comments API](apis/reddit/users/comments/list.md) | `reddit.users.comments.list` | $0.0020 / call |
| [Reddit user profile API](apis/reddit/users/get.md) | `reddit.users.get` | $0.0020 / call |
| [Reddit user posts API](apis/reddit/users/posts/list.md) | `reddit.users.posts.list` | $0.0020 / call |
| [Reddit user active communities API](apis/reddit/users/subreddits/list.md) | `reddit.users.subreddits.list` | $0.0020 / call |

## YouTube API

| Endpoint | ID | Price |
|---|---|---|
| [YouTube channel profile API](apis/youtube/channels/get.md) | `youtube.channels.get` | $0.0010 / call |
| [YouTube channel posts API](apis/youtube/channels/posts/list.md) | `youtube.channels.posts.list` | $0.0020 / call |
| [YouTube channel search API](apis/youtube/channels/search.md) | `youtube.channels.search` | $0.0020 / call |
| [YouTube channel videos API](apis/youtube/channels/videos/list.md) | `youtube.channels.videos.list` | $0.0020 / call |
| [YouTube comment replies API](apis/youtube/comments/replies/list.md) | `youtube.comments.replies.list` | $0.0020 / call |
| [YouTube post detail API](apis/youtube/posts/get.md) | `youtube.posts.get` | $0.0020 / call |
| [YouTube Shorts search API](apis/youtube/shorts/search.md) | `youtube.shorts.search` | $0.0020 / call |
| [YouTube video comments API](apis/youtube/videos/comments/list.md) | `youtube.videos.comments.list` | $0.0020 / call |
| [YouTube video detail API](apis/youtube/videos/get.md) | `youtube.videos.get` | $0.0010 / call |
| [YouTube video and audio files API](apis/youtube/videos/media/get.md) | `youtube.videos.media.get` | $0.0015 / call |
| [YouTube most replayed segments API](apis/youtube/videos/replays/list.md) | `youtube.videos.replays.list` | $0.0030 / call |
| [YouTube video search API](apis/youtube/videos/search.md) | `youtube.videos.search` | $0.0010 / call |
| [YouTube video transcript API](apis/youtube/videos/transcript/get.md) | `youtube.videos.transcript.get` | $0.0020 / call |

## Facebook API

| Endpoint | ID | Price |
|---|---|---|
| [Facebook event detail API](apis/facebook/events/get.md) | `facebook.events.get` | $0.0007 / call |
| [Facebook event search API](apis/facebook/events/search.md) | `facebook.events.search` | $0.0020 / call |
| [Facebook group posts API](apis/facebook/groups/posts/list.md) | `facebook.groups.posts.list` | $0.0020 / call |
| [Facebook Marketplace listing details API](apis/facebook/marketplace/products/get.md) | `facebook.marketplace.products.get` | $0.0020 / call |
| [Facebook page profile API](apis/facebook/pages/get.md) | `facebook.pages.get` | $0.0020 / call |
| [Facebook page posts API](apis/facebook/pages/posts/list.md) | `facebook.pages.posts.list` | $0.0020 / call |
| [Facebook page reels API](apis/facebook/pages/reels/list.md) | `facebook.pages.reels.list` | $0.0020 / call |
| [Facebook page search API](apis/facebook/pages/search.md) | `facebook.pages.search` | $0.0035 / call |
| [Facebook post comments API](apis/facebook/posts/comments/list.md) | `facebook.posts.comments.list` | $0.0020 / call |
| [Facebook post detail API](apis/facebook/posts/get.md) | `facebook.posts.get` | $0.0020 / call |
| [Facebook post search API](apis/facebook/posts/search.md) | `facebook.posts.search` | $0.0250 / call |
| [Facebook video transcript API](apis/facebook/posts/transcript/get.md) | `facebook.posts.transcript.get` | $0.0020 / call |

## Kuaishou API

| Endpoint | ID | Price |
|---|---|---|
| [Kuaishou comment replies API](apis/kuaishou/comments/replies/list.md) | `kuaishou.comments.replies.list` | $0.0020 / call |
| [Kuaishou shop best sellers API](apis/kuaishou/shop/products/trending.md) | `kuaishou.shop.products.trending` | $0.0020 / call |
| [Kuaishou hot list API](apis/kuaishou/trends/list.md) | `kuaishou.trends.list` | $0.0020 / call |
| [Kuaishou user profile API](apis/kuaishou/users/get.md) | `kuaishou.users.get` | $0.0200 / call |
| [Kuaishou user search API](apis/kuaishou/users/search.md) | `kuaishou.users.search` | $0.0200 / call |
| [Kuaishou user videos API](apis/kuaishou/users/videos/list.md) | `kuaishou.users.videos.list` | $0.0200 / call |
| [Kuaishou video comments API](apis/kuaishou/videos/comments/list.md) | `kuaishou.videos.comments.list` | $0.0020 / call |
| [Kuaishou video detail API](apis/kuaishou/videos/get.md) | `kuaishou.videos.get` | $0.0020 / call |
| [Kuaishou video downloader API](apis/kuaishou/videos/media/get.md) | `kuaishou.videos.media.get` | $0.0020 / call |
| [Kuaishou video search API](apis/kuaishou/videos/search.md) | `kuaishou.videos.search` | $0.0200 / call |
| [Kuaishou video transcript (video to text) API](apis/kuaishou/videos/transcript/get.md) | `kuaishou.videos.transcript.get` | $0.0020 / call, plus each minute recognised |

## Web scraping API

| Endpoint | ID | Price |
|---|---|---|
| [Web page HTML API](apis/web/html/get.md) | `web.html.get` | $0.0015 / call |
| [Page SEO audit API](apis/web/pages/audit/get.md) | `web.pages.audit.get` | $0.0010 / call |
| [URL to Markdown API](apis/web/pages/get.md) | `web.pages.get` | $0.0010 / call |
| [Site crawl API](apis/web/pages/list.md) | `web.pages.list` | $0.0015 / call |
| [Relevant passages from many pages API](apis/web/pages/passages/list.md) | `web.pages.passages.list` | $0.0015 / item |
| [Extract fields from a web page API](apis/web/pages/records/list.md) | `web.pages.records.list` | $0.0020 / call |
| [Page speed and Lighthouse audit API](apis/web/pages/speed/get.md) | `web.pages.speed.get` | $0.0100 / call |
| [Web search API](apis/web/results/search.md) | `web.results.search` | $0.0015 / call |
| [Full-page screenshot API](apis/web/screenshots/get.md) | `web.screenshots.get` | $0.00234 / call |
| [Site URL discovery API](apis/web/urls/list.md) | `web.urls.list` | $0.0015 / call |

## SEO data API

| Endpoint | ID | Price |
|---|---|---|
| [Backlinks of a site or page in detail API](apis/seo/backlinks/list.md) | `seo.backlinks.list` | $0.0500 / call |
| [Anchor text of a site's backlinks API](apis/seo/domains/anchors/list.md) | `seo.domains.anchors.list` | $0.0400 / call |
| [Search competitors of a site API](apis/seo/domains/competitors/list.md) | `seo.domains.competitors.list` | $0.0300 / call |
| [Keyword gap between two sites API](apis/seo/domains/keyword_gap/list.md) | `seo.domains.keyword_gap.list` | $0.0350 / call |
| [Pages of a site with Google traffic API](apis/seo/domains/pages/list.md) | `seo.domains.pages.list` | $0.0450 / call |
| [Keywords a site ranks for API](apis/seo/domains/ranked_keywords/list.md) | `seo.domains.ranked_keywords.list` | $0.0650 / call |
| [Referring domains of a site API](apis/seo/domains/referring_domains/list.md) | `seo.domains.referring_domains.list` | $0.0400 / call |
| [Bulk keyword volume and difficulty API](apis/seo/keywords/metrics/list.md) | `seo.keywords.metrics.list` | $0.0450 / call |
| [Long-tail keyword suggestions API](apis/seo/keywords/suggestions/list.md) | `seo.keywords.suggestions.list` | $0.0450 / call |

## Amazon API

| Endpoint | ID | Price |
|---|---|---|
| [Amazon AI shopping assistant answers API](apis/amazon/assistant/get.md) | `amazon.assistant.get` | $0.01356 / call |
| [Amazon search results with sponsored slots API](apis/amazon/enhanced/products/search.md) | `amazon.enhanced.products.search` | $0.00594 / call |
| [Amazon product details API](apis/amazon/products/get.md) | `amazon.products.get` | $0.0030 / call |
| [Amazon seller offers API](apis/amazon/products/offers/list.md) | `amazon.products.offers.list` | $0.0020 / call |
| [Amazon product reviews API](apis/amazon/products/reviews/list.md) | `amazon.products.reviews.list` | $0.0030 / call |
| [Amazon product search API](apis/amazon/products/search.md) | `amazon.products.search` | $0.0003 / call |
| [Amazon stock level API](apis/amazon/products/stock/get.md) | `amazon.products.stock.get` | $0.0150 / call |
| [Amazon Best Sellers API](apis/amazon/products/trending.md) | `amazon.products.trending` | $0.0030 / call |

## 1688 API

| Endpoint | ID | Price |
|---|---|---|
| [1688 factory profile API](apis/alibaba_1688/factories/get.md) | `alibaba_1688.factories.get` | $0.0030 / call |
| [1688 factory product list API](apis/alibaba_1688/factories/products/list.md) | `alibaba_1688.factories.products.list` | $0.0150 / call |
| [1688 source factory search API](apis/alibaba_1688/factories/search.md) | `alibaba_1688.factories.search` | $0.0200 / call |
| [1688 product details API](apis/alibaba_1688/products/get.md) | `alibaba_1688.products.get` | $0.0050 / call |
| [1688 search by image API](apis/alibaba_1688/products/image/search.md) | `alibaba_1688.products.image.search` | $0.0150 / call |
| [1688 product reviews API](apis/alibaba_1688/products/reviews/list.md) | `alibaba_1688.products.reviews.list` | $0.0150 / call |
| [1688 product search API](apis/alibaba_1688/products/search.md) | `alibaba_1688.products.search` | $0.0020 / call |

## Meta Ad Library API

| Endpoint | ID | Price |
|---|---|---|
| [Meta ad detail API](apis/meta/ads/get.md) | `meta.ads.get` | $0.0020 / call |
| [Meta Ad Library history search API](apis/meta/ads/history/search.md) | `meta.ads.history.search` | $0.0020 / call |
| [Meta Ad Library search API](apis/meta/ads/search.md) | `meta.ads.search` | $0.0020 / call |
| [Meta ad video transcript API](apis/meta/ads/transcript/get.md) | `meta.ads.transcript.get` | $0.0020 / call |
| [Meta advertiser ad history API](apis/meta/advertisers/ads/history/list.md) | `meta.advertisers.ads.history.list` | $0.0020 / call |
| [Meta advertiser's ads API](apis/meta/advertisers/ads/list.md) | `meta.advertisers.ads.list` | $0.0020 / call |
| [Meta advertiser search API](apis/meta/advertisers/search.md) | `meta.advertisers.search` | $0.0020 / call |

## Toutiao

| Endpoint | ID | Price |
|---|---|---|
| [Toutiao comment replies API](apis/toutiao/comments/replies/list.md) | `toutiao.comments.replies.list` | $0.0300 / call |
| [Toutiao comments API](apis/toutiao/posts/comments/list.md) | `toutiao.posts.comments.list` | $0.0020 / call |
| [Toutiao post details API](apis/toutiao/posts/get.md) | `toutiao.posts.get` | $0.0300 / call |
| [Toutiao post search API](apis/toutiao/posts/search.md) | `toutiao.posts.search` | $0.0300 / call |
| [Toutiao hot list API](apis/toutiao/trends/list.md) | `toutiao.trends.list` | $0.0300 / call |
| [Toutiao account profile API](apis/toutiao/users/get.md) | `toutiao.users.get` | $0.0300 / call |
| [Toutiao account posts API](apis/toutiao/users/posts/list.md) | `toutiao.users.posts.list` | $0.0300 / call |

## Google Ads API

| Endpoint | ID | Price |
|---|---|---|
| [Google ad detail API](apis/google/ads/get.md) | `google.ads.get` | $0.0020 / call |
| [Google Ads Transparency Center video links API](apis/google/ads/media/get.md) | `google.ads.media.get` | $0.0030 / call |
| [Google advertiser's ads API](apis/google/advertisers/ads/list.md) | `google.advertisers.ads.list` | $0.0020 / call |
| [Google advertiser search API](apis/google/advertisers/search.md) | `google.advertisers.search` | $0.0020 / call |
| [Google ads by website domain API](apis/google/domains/ads/list.md) | `google.domains.ads.list` | $0.0020 / call |

## Google Maps

| Endpoint | ID | Price |
|---|---|---|
| [Google Maps business contacts API](apis/google_maps/contacts/search.md) | `google_maps.contacts.search` | $0.0050 / call |
| [Google Maps place details API](apis/google_maps/places/get.md) | `google_maps.places.get` | $0.0020 / call |
| [Google Maps nearby search API](apis/google_maps/places/nearby/search.md) | `google_maps.places.nearby.search` | $0.0020 / call |
| [Google Maps place reviews API](apis/google_maps/places/reviews/list.md) | `google_maps.places.reviews.list` | $0.0012 / call |
| [Google Maps place search API](apis/google_maps/places/search.md) | `google_maps.places.search` | $0.0020 / call |

## Naver

| Endpoint | ID | Price |
|---|---|---|
| [Naver AI Briefing API](apis/naver/ai_briefing/get.md) | `naver.ai_briefing.get` | $0.00252 / call |
| [Naver AI Tab answers API](apis/naver/ai_tab/get.md) | `naver.ai_tab.get` | $0.00252 / call |
| [Naver AI Briefing (full) API](apis/naver/full/ai_briefing/get.md) | `naver.full.ai_briefing.get` | $0.00564 / call |
| [Naver AI Tab answers (full) API](apis/naver/full/ai_tab/get.md) | `naver.full.ai_tab.get` | $0.00564 / call |
| [Naver search results API](apis/naver/results/search.md) | `naver.results.search` | $0.00108 / call |

## Threads API

| Endpoint | ID | Price |
|---|---|---|
| [Threads post detail API](apis/threads/posts/get.md) | `threads.posts.get` | $0.0020 / call |
| [Threads post search API](apis/threads/posts/search.md) | `threads.posts.search` | $0.0020 / call |
| [Threads user profile API](apis/threads/users/get.md) | `threads.users.get` | $0.0020 / call |
| [Threads user posts API](apis/threads/users/posts/list.md) | `threads.users.posts.list` | $0.0020 / call |
| [Threads user search API](apis/threads/users/search.md) | `threads.users.search` | $0.0020 / call |

## Ahrefs API

| Endpoint | ID | Price |
|---|---|---|
| [Ahrefs backlinks of a domain API](apis/ahrefs/domains/backlinks/list.md) | `ahrefs.domains.backlinks.list` | $0.0150 / call |
| [Ahrefs domain rating and organic traffic API](apis/ahrefs/domains/metrics.md) | `ahrefs.domains.metrics` | $0.0075 / call |
| [Ahrefs keyword difficulty and volume API](apis/ahrefs/keywords/metrics.md) | `ahrefs.keywords.metrics` | $0.0080 / call |
| [Ahrefs keyword ideas and difficulty bands API](apis/ahrefs/keywords/related.md) | `ahrefs.keywords.related` | $0.0055 / call |

## Bing

| Endpoint | ID | Price |
|---|---|---|
| [Bing Copilot Search answers API](apis/bing/copilot_search/get.md) | `bing.copilot_search.get` | $0.00156 / call |
| [Bing Copilot Search answers (full) API](apis/bing/full/copilot_search/get.md) | `bing.full.copilot_search.get` | $0.00564 / call |
| [Bing SERP API](apis/bing/full/results/search.md) | `bing.full.results.search` | $0.0045 / call |
| [Bing web results API](apis/bing/results/search.md) | `bing.results.search` | $0.0013 / call |

## ERNIE answers API

| Endpoint | ID | Price |
|---|---|---|
| [ERNIE web answers API](apis/ernie/answers/get.md) | `ernie.answers.get` | $0.00252 / call |
| [ERNIE app answers API](apis/ernie/app/answers/get.md) | `ernie.app.answers.get` | $0.02652 / call |
| [ERNIE web answers (full) API](apis/ernie/full/answers/get.md) | `ernie.full.answers.get` | $0.0075 / call |
| [ERNIE web answers with optional screenshots API](apis/ernie/web/answers/get.md) | `ernie.web.answers.get` | $0.02292 / call |

## JD.com API

| Endpoint | ID | Price |
|---|---|---|
| [JD.com product details API](apis/jd/products/get.md) | `jd.products.get` | $0.0050 / call |
| [JD.com product reviews API](apis/jd/products/reviews/list.md) | `jd.products.reviews.list` | $0.0200 / call |
| [JD.com product search API](apis/jd/products/search.md) | `jd.products.search` | $0.0200 / call |
| [JD.com variant prices and stock API](apis/jd/products/skus/list.md) | `jd.products.skus.list` | $0.0250 / call |

## Qwen answers API

| Endpoint | ID | Price |
|---|---|---|
| [Qwen web answers API](apis/qwen/answers/get.md) | `qwen.answers.get` | $0.0075 / call |
| [Qwen app answers API](apis/qwen/app/answers/get.md) | `qwen.app.answers.get` | $0.02292 / call |
| [Qwen shopping answers with product cards API](apis/qwen/shopping/get.md) | `qwen.shopping.get` | $0.0600 / call |
| [Qwen web answers with optional screenshots API](apis/qwen/web/answers/get.md) | `qwen.web.answers.get` | $0.02292 / call |

## Xianyu API

| Endpoint | ID | Price |
|---|---|---|
| [Xianyu trending searches API](apis/xianyu/keywords/trending.md) | `xianyu.keywords.trending` | $0.0020 / call |
| [Xianyu listing details API](apis/xianyu/products/get.md) | `xianyu.products.get` | $0.0150 / call |
| [Xianyu product search API](apis/xianyu/products/search.md) | `xianyu.products.search` | $0.0200 / call |
| [Xianyu seller listings API](apis/xianyu/sellers/products/list.md) | `xianyu.sellers.products.list` | $0.0040 / call |

## AliExpress API

| Endpoint | ID | Price |
|---|---|---|
| [AliExpress product details API](apis/aliexpress/products/get.md) | `aliexpress.products.get` | $0.0030 / call |
| [AliExpress product reviews API](apis/aliexpress/products/reviews/list.md) | `aliexpress.products.reviews.list` | $0.0030 / call |
| [AliExpress product search API](apis/aliexpress/products/search.md) | `aliexpress.products.search` | $0.0020 / call |

## App Store API

| Endpoint | ID | Price |
|---|---|---|
| [App Store app details API](apis/app_store/apps/get.md) | `app_store.apps.get` | $0.0009 / call |
| [App Store reviews API](apis/app_store/apps/reviews/list.md) | `app_store.apps.reviews.list` | $0.0030 / call |
| [App Store search API](apis/app_store/apps/search.md) | `app_store.apps.search` | $0.0009 / call |

## Baidu search and AI answers API

| Endpoint | ID | Price |
|---|---|---|
| [Baidu AI Search answers API](apis/baidu/answers/get.md) | `baidu.answers.get` | $0.0075 / call |
| [Baidu Index of a keyword for one day API](apis/baidu/keywords/index/get.md) | `baidu.keywords.index.get` | $0.0650 / call |
| [Baidu search results API](apis/baidu/results/search.md) | `baidu.results.search` | $0.0050 / call |

## DeepSeek answers API

| Endpoint | ID | Price |
|---|---|---|
| [DeepSeek API answers with web search API](apis/deepseek/answers/get.md) | `deepseek.answers.get` | $0.00768 / call |
| [DeepSeek app answers API](apis/deepseek/app/answers/get.md) | `deepseek.app.answers.get` | $0.02652 / call |
| [DeepSeek web answers API](apis/deepseek/web/answers/get.md) | `deepseek.web.answers.get` | $0.02292 / call |

## Doubao answers API

| Endpoint | ID | Price |
|---|---|---|
| [Doubao web answers, signed out API](apis/doubao/answers/get.md) | `doubao.answers.get` | $0.0075 / call |
| [Doubao app answers API](apis/doubao/app/answers/get.md) | `doubao.app.answers.get` | $0.02292 / call |
| [Doubao web answers API](apis/doubao/web/answers/get.md) | `doubao.web.answers.get` | $0.02292 / call |

## Google Play API

| Endpoint | ID | Price |
|---|---|---|
| [Google Play app details API](apis/google_play/apps/get.md) | `google_play.apps.get` | $0.0009 / call |
| [Google Play reviews API](apis/google_play/apps/reviews/list.md) | `google_play.apps.reviews.list` | $0.0030 / call |
| [Google Play search API](apis/google_play/apps/search.md) | `google_play.apps.search` | $0.0009 / call |

## Similarweb API

| Endpoint | ID | Price |
|---|---|---|
| [Similarweb website audience demographics API](apis/similarweb/sites/audience/get.md) | `similarweb.sites.audience.get` | $0.0020 / call |
| [Similarweb website traffic API](apis/similarweb/sites/metrics.md) | `similarweb.sites.metrics` | $0.0020 / call |
| [Similarweb similar sites API](apis/similarweb/sites/related.md) | `similarweb.sites.related` | $0.0020 / call |

## Telegram API

| Endpoint | ID | Price |
|---|---|---|
| [Telegram channel profile API](apis/telegram/channels/get.md) | `telegram.channels.get` | $0.0020 / call |
| [Telegram channel messages API](apis/telegram/channels/messages/list.md) | `telegram.channels.messages.list` | $0.0020 / call |
| [Telegram message detail API](apis/telegram/messages/get.md) | `telegram.messages.get` | $0.0020 / call |

## Airbnb API

| Endpoint | ID | Price |
|---|---|---|
| [Airbnb reviews API](apis/airbnb/listings/reviews/list.md) | `airbnb.listings.reviews.list` | $0.0030 / call |
| [Airbnb listings search API](apis/airbnb/listings/search.md) | `airbnb.listings.search` | $0.0030 / call |

## Alibaba.com

| Endpoint | ID | Price |
|---|---|---|
| [Alibaba.com product details API](apis/alibaba/products/get.md) | `alibaba.products.get` | $0.0020 / call |
| [Alibaba.com product search API](apis/alibaba/products/search.md) | `alibaba.products.search` | $0.0020 / call |

## ChatGPT answers API

| Endpoint | ID | Price |
|---|---|---|
| [ChatGPT answers with citations API](apis/chatgpt/answers/get.md) | `chatgpt.answers.get` | $0.00216 / call |
| [ChatGPT mobile web answers (full) API](apis/chatgpt/full/answers/get.md) | `chatgpt.full.answers.get` | $0.0027 / call |

## Claude

| Endpoint | ID | Price |
|---|---|---|
| [Claude answers with web search API](apis/claude/answers/get.md) | `claude.answers.get` | $0.02268 / call |
| [Claude web answers API](apis/claude/web/answers/get.md) | `claude.web.answers.get` | $0.00936 / call |

## Company data

| Endpoint | ID | Price |
|---|---|---|
| [Company data by domain API](apis/company/profiles/get.md) | `company.profiles.get` | $0.0250 / call |
| [Company search API](apis/company/profiles/search.md) | `company.profiles.search` | $0.0065 / call |

## Douban

| Endpoint | ID | Price |
|---|---|---|
| [Douban book and music reviews API](apis/douban/subjects/comments/list.md) | `douban.subjects.comments.list` | $0.0030 / call |
| [Douban group topic replies API](apis/douban/topics/comments/list.md) | `douban.topics.comments.list` | $0.0030 / call |

## eBay API

| Endpoint | ID | Price |
|---|---|---|
| [eBay product search API](apis/ebay/products/search.md) | `ebay.products.search` | $0.0003 / call |
| [eBay sold listings API](apis/ebay/sold/list.md) | `ebay.sold.list` | $0.0060 / call |

## Etsy API

| Endpoint | ID | Price |
|---|---|---|
| [Etsy listing details API](apis/etsy/products/get.md) | `etsy.products.get` | $0.0003 / call |
| [Etsy product search API](apis/etsy/products/search.md) | `etsy.products.search` | $0.0020 / call |

## G2

| Endpoint | ID | Price |
|---|---|---|
| [G2 software alternatives API](apis/g2/products/alternatives/list.md) | `g2.products.alternatives.list` | $0.0020 / call |
| [G2 software reviews API](apis/g2/products/reviews/list.md) | `g2.products.reviews.list` | $0.0030 / call |

## Grok

| Endpoint | ID | Price |
|---|---|---|
| [Grok web answers API](apis/grok/answers/get.md) | `grok.answers.get` | $0.00522 / call |
| [Grok Video 1.5 Lite API](apis/grok/videos/generate.md) | `grok.videos.generate` | $0.0300 / second |

## Indeed API

| Endpoint | ID | Price |
|---|---|---|
| [Indeed job details API](apis/indeed/jobs/get.md) | `indeed.jobs.get` | $0.0020 / call |
| [Indeed job search API](apis/indeed/jobs/search.md) | `indeed.jobs.search` | $0.0003 / call |

## Meta AI

| Endpoint | ID | Price |
|---|---|---|
| [Meta AI answers API](apis/meta_ai/answers/get.md) | `meta_ai.answers.get` | $0.0045 / call |
| [Meta AI web answers (full) API](apis/meta_ai/full/answers/get.md) | `meta_ai.full.answers.get` | $0.0045 / call |

## Perplexity answers API

| Endpoint | ID | Price |
|---|---|---|
| [Perplexity answers with citations API](apis/perplexity/answers/get.md) | `perplexity.answers.get` | $0.00384 / call |
| [Perplexity Sonar API answers API](apis/perplexity/api/answers/get.md) | `perplexity.api.answers.get` | $0.01104 / call |

## Pinduoduo API

| Endpoint | ID | Price |
|---|---|---|
| [Pinduoduo product search API](apis/pinduoduo/products/search.md) | `pinduoduo.products.search` | $0.0120 / call |
| [Pinduoduo subsidy batch check API](apis/pinduoduo/products/subsidy/list.md) | `pinduoduo.products.subsidy.list` | $0.0120 / call |

## Pinterest API

| Endpoint | ID | Price |
|---|---|---|
| [Pinterest pin detail API](apis/pinterest/pins/get.md) | `pinterest.pins.get` | $0.0020 / call |
| [Pinterest pin search API](apis/pinterest/pins/search.md) | `pinterest.pins.search` | $0.0020 / call |

## Quark

| Endpoint | ID | Price |
|---|---|---|
| [Quark chat answers API](apis/quark/chat/get.md) | `quark.chat.get` | $0.02292 / call |
| [Quark AI search answers API](apis/quark/search/get.md) | `quark.search.get` | $0.02292 / call |

## Semrush API

| Endpoint | ID | Price |
|---|---|---|
| [Semrush domain overview API](apis/semrush/domains/metrics.md) | `semrush.domains.metrics` | $0.0080 / call |
| [Semrush keyword research API](apis/semrush/keywords/metrics.md) | `semrush.keywords.metrics` | $0.0080 / call |

## Shopee API

| Endpoint | ID | Price |
|---|---|---|
| [Shopee product search API](apis/shopee/products/search.md) | `shopee.products.search` | $0.0150 / call |
| [Shopee product variants API](apis/shopee/products/skus/list.md) | `shopee.products.skus.list` | $0.0015 / call |

## Taobao API

| Endpoint | ID | Price |
|---|---|---|
| [Taobao product search API](apis/taobao/products/search.md) | `taobao.products.search` | $0.0300 / call |
| [Taobao shop products API](apis/taobao/sellers/products/list.md) | `taobao.sellers.products.list` | $0.0150 / call |

## Temu API

| Endpoint | ID | Price |
|---|---|---|
| [Temu product details API](apis/temu/products/get.md) | `temu.products.get` | $0.0050 / call |
| [Temu product search API](apis/temu/products/search.md) | `temu.products.search` | $0.0030 / call |

## Yuanbao answers API

| Endpoint | ID | Price |
|---|---|---|
| [Yuanbao web answers API](apis/yuanbao/answers/get.md) | `yuanbao.answers.get` | $0.02292 / call |
| [Yuanbao app answers API](apis/yuanbao/app/answers/get.md) | `yuanbao.app.answers.get` | $0.02292 / call |

## Zillow API

| Endpoint | ID | Price |
|---|---|---|
| [Zillow property details and Zestimate API](apis/zillow/listings/get.md) | `zillow.listings.get` | $0.0020 / call |
| [Zillow property search API](apis/zillow/listings/search.md) | `zillow.listings.search` | $0.0030 / call |

## Ant Afu

| Endpoint | ID | Price |
|---|---|---|
| [Ant Afu answers API](apis/afu/answers/get.md) | `afu.answers.get` | $0.02652 / call |

## AI prompt volume

| Endpoint | ID | Price |
|---|---|---|
| [AI search volume API](apis/ai_search/keywords/volume/get.md) | `ai_search.keywords.volume.get` | $0.0180 / call + $0.00018/keyword |

## Bing China

| Endpoint | ID | Price |
|---|---|---|
| [Bing China AI Search answers API](apis/bing_cn/ai_search/get.md) | `bing_cn.ai_search.get` | $0.02292 / call |

## Brave

| Endpoint | ID | Price |
|---|---|---|
| [Brave search results API](apis/brave/results/search.md) | `brave.results.search` | $0.0013 / call |

## Copilot answers API

| Endpoint | ID | Price |
|---|---|---|
| [Copilot answers with citations API](apis/copilot/answers/get.md) | `copilot.answers.get` | $0.00498 / call |

## Dewu

| Endpoint | ID | Price |
|---|---|---|
| [Dewu (POIZON) product price API](apis/dewu/products/get.md) | `dewu.products.get` | $0.0150 / call |

## DuckDuckGo

| Endpoint | ID | Price |
|---|---|---|
| [DuckDuckGo search results API](apis/duckduckgo/results/search.md) | `duckduckgo.results.search` | $0.0015 / call |

## Gemini answers API

| Endpoint | ID | Price |
|---|---|---|
| [Gemini answers with citations API](apis/gemini/answers/get.md) | `gemini.answers.get` | $0.0027 / call |

## Glassdoor

| Endpoint | ID | Price |
|---|---|---|
| [Glassdoor jobs by company API](apis/glassdoor/jobs/search.md) | `glassdoor.jobs.search` | $0.0030 / call |

## GPT Image

| Endpoint | ID | Price |
|---|---|---|
| [GPT Image API](apis/gpt_image/images/generate.md) | `gpt_image.images.generate` | $0.00474 / image |

## Hailuo

| Endpoint | ID | Price |
|---|---|---|
| [Hailuo video API](apis/hailuo/videos/generate.md) | `hailuo.videos.generate` | $0.0800 / second |

## Hongguo

| Endpoint | ID | Price |
|---|---|---|
| [Hongguo short drama details API](apis/hongguo/series/get.md) | `hongguo.series.get` | $0.0035 / call |

## Kimi

| Endpoint | ID | Price |
|---|---|---|
| [Kimi app answers API](apis/kimi/app/answers/get.md) | `kimi.app.answers.get` | $0.02292 / call |

## Kling

| Endpoint | ID | Price |
|---|---|---|
| [Kling API](apis/kling/videos/generate.md) | `kling.videos.generate` | $0.0840 / second |

## MAGI

| Endpoint | ID | Price |
|---|---|---|
| [MAGI-2 video API](apis/magi/videos/generate.md) | `magi.videos.generate` | $0.0800 / second |

## Metaso

| Endpoint | ID | Price |
|---|---|---|
| [Metaso AI search answers API](apis/metaso/answers/get.md) | `metaso.answers.get` | $0.07608 / call |

## Nano Banana

| Endpoint | ID | Price |
|---|---|---|
| [Nano Banana API](apis/nano_banana/images/generate.md) | `nano_banana.images.generate` | $0.0336 / image |

## PixVerse

| Endpoint | ID | Price |
|---|---|---|
| [PixVerse API](apis/pixverse/videos/generate.md) | `pixverse.videos.generate` | $0.035556 / second |

## Seedance

| Endpoint | ID | Price |
|---|---|---|
| [Seedance API](apis/seedance/videos/generate.md) | `seedance.videos.generate` | $0.03402 / second |

## Seedream

| Endpoint | ID | Price |
|---|---|---|
| [Seedream API](apis/seedream/images/generate.md) | `seedream.images.generate` | $0.0180 / image |

## Shopify

| Endpoint | ID | Price |
|---|---|---|
| [Shopify store products API](apis/shopify/sellers/products/list.md) | `shopify.sellers.products.list` | $0.0020 / call |

## iFLYTEK Spark

| Endpoint | ID | Price |
|---|---|---|
| [iFLYTEK Spark web answers API](apis/spark/answers/get.md) | `spark.answers.get` | $0.07608 / call |

## Baidu Tieba API

| Endpoint | ID | Price |
|---|---|---|
| [Baidu Tieba post search API](apis/tieba/posts/search.md) | `tieba.posts.search` | $0.0210 / call |

## Tripadvisor

| Endpoint | ID | Price |
|---|---|---|
| [Tripadvisor reviews API](apis/tripadvisor/places/reviews/list.md) | `tripadvisor.places.reviews.list` | $0.0009 / call |

## Trustpilot

| Endpoint | ID | Price |
|---|---|---|
| [Trustpilot reviews API](apis/trustpilot/companies/reviews/list.md) | `trustpilot.companies.reviews.list` | $0.0020 / call |

## Upwork

| Endpoint | ID | Price |
|---|---|---|
| [Upwork freelance project search API](apis/upwork/jobs/search.md) | `upwork.jobs.search` | $0.0030 / call |

## Walmart

| Endpoint | ID | Price |
|---|---|---|
| [Walmart product search API](apis/walmart/products/search.md) | `walmart.products.search` | $0.0030 / call |

## Wan

| Endpoint | ID | Price |
|---|---|---|
| [Wan video API](apis/wan/videos/generate.md) | `wan.videos.generate` | $0.0500 / second |

## Yahoo

| Endpoint | ID | Price |
|---|---|---|
| [Yahoo search results API](apis/yahoo/results/search.md) | `yahoo.results.search` | $0.0036 / call |

## Yelp

| Endpoint | ID | Price |
|---|---|---|
| [Yelp reviews API](apis/yelp/places/reviews/list.md) | `yelp.places.reviews.list` | $0.0003 / call |

## Zhipu

| Endpoint | ID | Price |
|---|---|---|
| [Zhipu AI answers API](apis/zhipu/answers/get.md) | `zhipu.answers.get` | $0.07608 / call |
