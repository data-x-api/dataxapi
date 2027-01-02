# Guides by task

Find the job you want done. Each guide says in its first paragraph whether it can be done and what it costs, then gives commands and scripts to copy, with the output of a real run.

| What you want to do | Where | What it costs |
|---|---|---|
| **E-commerce** | | |
| Track prices on Amazon, eBay, Walmart, Temu, Etsy, AliExpress and Shopee | [One script, seven marketplaces](track-prices-amazon-ebay-walmart-temu.md) | One keyword on four sites $0.01224; 100 Amazon products daily, $9 a month |
| Look up Taobao, 1688, JD.com and Xianyu prices, with 1688 minimum orders | [Chinese marketplaces, no seller account](taobao-1688-jd-prices-without-a-seller-account.md) | One keyword on four sites $0.072; a 1688 offer in full $0.005 |
| Get eBay sold listings and the median sold price of a model | [One call, split by title](ebay-sold-listings-api.md) | $0.006 for up to 60 sales |
| Look up one eBay sold price without code | [Web tool](https://dataxapi.com/tools/ebay-sold-prices/?ref=gh-dataxapi) | 3 searches a day free |
| **Social media** | | |
| Watch competitors on TikTok, Instagram, YouTube and X every day, with the report in Slack or Discord | [A text file and one command a day](monitor-competitors-tiktok-instagram-youtube-x.md) | 5 accounts on each of the four about $1.80 a month |
| Get the transcripts of a YouTube channel, a TikTok account or a list of video links | [One command, a transcript per video](bulk-youtube-tiktok-transcripts.md) | 20 latest videos of a channel $0.042 |
| Fix RequestBlocked or IpBlocked from youtube-transcript-api on a server | [Change one import](../answers/youtube-transcript-api-requestblocked.md) | Free where YouTube answers; $0.002 for each one it blocks |
| Search 15 platforms by keyword and export the posts with their comments to CSV | [uvx social-media-export](https://github.com/data-x-api/social-media-export) | TikTok, YouTube and X from $0.001 a page |
| Let Claude Code, Cursor or Codex read Xiaohongshu (RedNote) without a login | [MCP server](https://github.com/data-x-api/xiaohongshu-mcp-no-login) | $0.02 a call |
| Look up what trended on Weibo, Douyin, Zhihu, Bilibili or Kuaishou on a past day | [Free CSV archive](https://github.com/data-x-api/hot-search-archive) | Free, since 2026-10-17 |
| **AI answers** | | |
| Check whether ChatGPT, Perplexity and Gemini recommend a brand, and whom they cite | [One command, three assistants](is-my-brand-recommended-by-chatgpt.md) | 20 questions to all three $0.174 |
| Save the sources ChatGPT cites for one question | [Example script](https://github.com/data-x-api/dataxapi/tree/main/examples/ai-answers/) | $0.00216 a question |
| Check one question for your own site | [Web tool](https://dataxapi.com/tools/ai-citation-checker/?ref=gh-dataxapi) | 3 questions a day free |
| Compare estimated monthly visits and the share of traffic from AI assistants across up to 100 sites | [seo-research-skills](https://github.com/data-x-api/seo-research-skills) | $0.002 per site, $0.20 for 100 |
| **App reviews** | | |
| Export App Store and Google Play reviews to CSV | [One command, both stores](export-app-store-google-play-reviews.md) | 200 from Google Play $0.015; 500 from the App Store $0.051 |
| Export the latest 100 reviews of an app | [Web tool](https://dataxapi.com/tools/app-review-export/?ref=gh-dataxapi) | 3 exports a day free |

First time here: create a key in the [console](https://dataxapi.com/console/keys/?ref=gh-dataxapi). A new account has a free trial of up to 333 calls, $0.10 in all, no card needed. Every endpoint's parameters and fields are in the [endpoint list](../README.md). 中文教程：[`docs/zh/guides/`](../zh/guides/README.md)。

## One endpoint at a time, with a Python script

- [Bilibili API in Python: videos and comments](bilibili-api-python.md)
- [How to check weekly if AI assistants mention your brand](check-brand-in-ai-answers-weekly.md)
- [Does Douyin have an API? Get videos and comments with Python](douyin-api-python.md)
- [How to get Douyin keyword trends in bulk](douyin-keyword-trends.md)
- [How to export Douyin video comments in bulk](douyin-video-comments.md)
- [How to look up a Douyin creator's Xingtu rate card](douyin-xingtu-creator-rates.md)
- [How to find a rival app's weak spots in its store reviews](find-complaints-in-app-reviews.md)
- [Kuaishou API in Python: videos and comments](kuaishou-api-python.md)
- [How to find the pages AI cites and read them in full](read-the-pages-ai-assistants-cite.md)
- [How to have AI build a social media dashboard for Douyin, Xiaohongshu and WeChat](social-media-workbench.md)
- [How to get TikTok comments with Python](tiktok-comments-python.md)
- [How to search TikTok Shop products and read their reviews](tiktok-shop-product-reviews.md)
- [How to get a TikTok video transcript](tiktok-video-transcript.md)
- [How to track Amazon competitors: price, sellers and rank](track-amazon-competitor-prices.md)
- [Turn a viral transcript into your own script and vertical video](viral-transcript-to-your-own-video.md)
- [How to get WeChat Official Account article reads and likes](wechat-article-reads-and-likes.md)
- [WeChat Channels API in Python: account videos and comments](wechat-channels-api-python.md)
- [How to list a WeChat Channels account's videos](wechat-channels-user-videos.md)
- [How to get WeChat Channels video comments](wechat-channels-video-comments.md)
- [WeChat Official Account articles API in Python: history and reads (third-party)](wechat-official-account-api-python.md)
- [How to list a WeChat Official Account's past articles](wechat-official-account-articles.md)
- [How to get WeChat Search results by keyword](wechat-search-posts.md)
- [Weibo API in Python: search posts and get comments](weibo-api-python.md)
- [How to get replies to an X (Twitter) post](x-post-replies.md)
- [How to search X (Twitter) posts by keyword](x-search-posts-by-keyword.md)
- [How to get X (Twitter) trending topics by country](x-trends-by-country.md)
- [Does Xiaohongshu (RedNote) have an API? Get notes and comments with Python](xiaohongshu-api-python.md)
- [How to get Xiaohongshu (RedNote) note comments in bulk](xiaohongshu-note-comments.md)
- [How to look up Xiaohongshu (RedNote) PGY creator rates and audience](xiaohongshu-pgy-creator-rates.md)
- [How to get a keyword's search index and related keywords on Xiaohongshu PGY](xiaohongshu-pgy-keywords.md)
- [How to search and export Xiaohongshu (RedNote) notes by keyword](xiaohongshu-search-export-notes.md)
- [Zhihu API in Python: questions and answers](zhihu-api-python.md)
