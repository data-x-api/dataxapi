# DataXAPI：小红书、抖音、公众号数据 API · Market data API for AI agents

**小红书数据接口、抖音数据 API、公众号和视频号接口，以及微博、B站、知乎、快手、TikTok、X、YouTube**：给 AI 和代码用的公开数据接口。一个 Key、一种返回格式，按次付费，出错不收费；新账户免费试用最多 333 次，不用绑卡。每个接口一页中文说明：[docs/zh/apis.md](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis.md)；全部接口和价格：[dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-dataxapi)。

## 你想做什么

先找到你的任务，再看花多少。教程里都有能直接复制的脚本、命令或配置；同一张表也在 [docs/zh/guides](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides)。

<!-- tasks:start -->
| 你想做什么 | 看这里 | 大约花多少 |
|---|---|---|
| **社交媒体** | | |
| 每天盯同行的小红书、抖音、公众号，日报推到飞书、企业微信、钉钉 | [一份名单盯三个平台](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/watch-competitors-on-xiaohongshu-douyin-wechat.md) | 3 个关键词加 15 个账号，一个月约 $8 到 $12 |
| 把一批小红书、B 站、抖音、快手视频转成文字，或转一个博主最近几十条 | [贴链接，批量转文字](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/video-to-text-xiaohongshu-bilibili-douyin.md) | 3 分钟一条：抖音 $0.0134，B 站 $0.0154，小红书最多 $0.0314 |
| 订阅一批公众号，转成 RSS，更新推到飞书 | [wewe-rss 失效后怎么换](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/wechat-to-rss-and-feishu.md) | 每个号查一次 $0.02；20 个号每天一次，一个月约 $12 |
| 把抖音、微博、知乎、B 站、快手的热榜存成一张表 | [热榜存成一张表](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/hot-lists-to-one-table.md) | 5 张榜一次 $0.01 |
| 查以前某一天的微博热搜，或一个话题哪天上过榜 | [热搜历史，直接下载](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/weibo-hot-search-history.md) | 免费，2026-10-17 起 |
| 小团队监测一个品牌，合并微博和小红书的搜索结果 | [两边放进一张 CSV](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/social-listening-api-china.md) | 一个词各一页 $0.022 |
| 微信搜一搜分开导出公众号和文章 | [账号和文章各一张表](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/wechat-search-posts.md) | 各一页共 $0.04 |
| 导出一个 Instagram 账号的帖子和评论 | [导出 Instagram 账号](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/export-instagram-posts-and-comments.md) | 100 篇帖子、每篇 3 页评论约 $0.62 |
| 弄清官方开放平台够不够用 | [抖音、小红书、微信官方能拿到什么](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/official-open-platforms.md) | 数据接口一页 $0.002~$0.02 |
| 比较各平台官方 API 的价格和门槛 | [12 家官方 API 一张表](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/official-api-pricing.md) | 官方：X 每千条帖子 $5，知乎超出免费额度 20 元／千次 |
| 下载无水印视频，把视频里说的话转成文字 | [一条命令下载、转文字](https://github.com/data-x-api/dataxapi#download-a-video-or-get-what-is-said-in-it-下载无水印视频视频转文字) | 抖音下载一条 $0.002 |
| MediaCrawler 停更了，继续按关键词取小红书、抖音、B 站、微博的内容和评论 | [一条命令搜内容带评论](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/mediacrawler-discontinued-what-to-use.md) | 小红书 20 篇加 161 条评论 $0.42；B 站 20 个视频加评论 $0.04 |
| 一条命令按关键词导出 15 个平台的内容和评论，不下载代码 | [uvx social-media-export](https://github.com/data-x-api/social-media-export) | B 站、TikTok 一页 $0.002，小红书 $0.02 |
| 导出一条微博的评论，带 IP 属地 | [导出微博评论](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/export-weibo-comments.md) | 200 条 $0.02 |
| 把一个公众号的文章批量存成 Markdown，放进 ima、Obsidian | [公众号文章存成 Markdown](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/save-wechat-articles-to-markdown.md) | 列一页 $0.02（实测 64 篇），每篇正文 $0.02 |
| 知乎文章转 Markdown | [贴链接，批量存成文件](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/zhihu-article-to-markdown.md) | 一篇 $0.002 |
| 下载一个 YouTube 频道的字幕，存成 txt 和 srt | [批量下载 YouTube 字幕](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/youtube-transcripts-bulk.md) | 一个视频 $0.002；列频道加 31 个 $0.064 |
| youtube-transcript-api 在服务器上报 RequestBlocked、IpBlocked | [改一行代码](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/youtube-transcript-api-blocked.md) | 直接取到的免费；被拦的一条 $0.002 |
| 导出 B 站视频的弹幕 | [给 BV 号，存成 CSV](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/export-bilibili-danmaku.md) | 一个视频 $0.004，不管几千条 |
| 看一个视频号开过哪些直播，哪场转发多 | [视频号直播回放列成表](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/wechat-channels-live-replays.md) | 第一次 $0.08，以后 $0.02 |
| **达人投放** | | |
| 批量查星图、蒲公英达人的报价和数据 | [一次查一批博主](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/creator-rates-xingtu-pgy.md) | 已有 200 个编号：星图 $0.016，蒲公英 $8；按词搜 10 页（最多 200 位）：$0.04 / $0.40 |
| 蝉妈妈、千瓜、新榜、飞瓜、灰豚的数据想用程序取 | [五家有没有 API，换什么取](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/chanmama-qiangua-newrank-feigua-huitun-api.md) | 四个来源各取一页 $0.085 |
| **接进工具和 AI** | | |
| 在 Dify、扣子、n8n 里用小红书、抖音、公众号数据 | [三个工具各怎么接](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/social-data-in-dify-coze-n8n.md) | 每天取三页，一个月 $1.80 |
| 让 WorkBuddy、Claude Code、Cursor、DeepSeek Harness 自己取数 | [一段话四处用](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/data-for-ai-assistants.md) | 一份竞品日报 $0.06，模型费另算 |
| 让 Claude Code、Cursor、Codex 读小红书，不用登录 | [小红书 MCP](https://github.com/data-x-api/xiaohongshu-mcp-no-login) | 一次 $0.02 |
| 让 Claude Code、Cursor、Codex 读公众号文章、阅读数和评论，不用扫码 | [公众号 MCP](https://github.com/data-x-api/wechat-mcp-no-login) | 一次 $0.02 |
| **电商** | | |
| 每天盯淘宝、京东、1688、闲鱼的竞品价格 | [一个词查四个平台，再固定几件看涨跌](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/price-monitoring-taobao-jd-1688-xianyu.md) | 一个词四个平台 $0.072；盯 30 件一个月 $7.50 |
| 比较同款商品在亚马逊和 eBay 的标价 | [示例脚本](https://github.com/data-x-api/dataxapi/tree/main/examples/marketplace-prices/) | 两站各一页 $0.0006 |
| 查 eBay 最近卖出的价格 | [网页工具](https://dataxapi.com/zh/tools/ebay-sold-prices/?ref=gh-dataxapi) | 每天免费查 3 个词 |
| 盯亚马逊竞品的价格、跟卖和搜索排名 | [官网教程](https://dataxapi.com/zh/guides/track-amazon-competitor-prices/?ref=gh-dataxapi) | 示例 41 次调用 $0.11 |
| 一个 Key 查亚马逊、沃尔玛、eBay、Temu、Shopee | [官网问答](https://dataxapi.com/zh/answers/one-api-for-amazon-walmart-ebay-temu-shopee/?ref=gh-dataxapi) | 七家各搜一次 $0.031 |
| 查抖音商城商品的销量，导出差评 | [按词看谁卖得多](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/douyin-product-sales-and-reviews.md) | 一个词一页 $0.25；差评一页 $0.025 |
| 批量导出亚马逊商品页上的评论 | [一批 ASIN 一条命令](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/export-amazon-reviews.md) | 一件 $0.003，最多约 10 条 |
| **AI 回答** | | |
| 查品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了谁 | [一条命令问三家](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/is-my-brand-recommended-by-ai.md) | 20 个问题问三家 $0.65 |
| 看 ChatGPT 回答一个问题时引用了哪些网页 | [示例脚本](https://github.com/data-x-api/dataxapi/tree/main/examples/ai-answers/) | 一个问题 $0.00216 |
| 查 AI 的回答里有没有引用我的网站 | [网页工具](https://dataxapi.com/zh/tools/ai-citation-checker/?ref=gh-dataxapi) | 每天免费问 3 次 |
| 每周测一次豆包、元宝、ChatGPT 提没提到我的品牌 | [官网教程](https://dataxapi.com/zh/guides/check-brand-in-ai-answers-weekly/?ref=gh-dataxapi) | 30 道题问三家 $1.44 |
| **搜索和网页** | | |
| 给 AI Agent 加联网搜索 | [官网问答](https://dataxapi.com/zh/answers/web-search-api-for-ai-agents/?ref=gh-dataxapi) | 每千次 $0.90 起 |
| 必应搜索 API 停了，换一个 | [20 行代码换掉旧接口](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/bing-search-api-alternative.md) | 每千次：Google 结果 $0.90，Brave $1.30，必应结果 $4.50 |
| 给一个网址，截整页长图 | [官网问答](https://dataxapi.com/zh/answers/website-screenshot-api/?ref=gh-dataxapi) | 一张 $0.00234 |
| 比较最多 100 个竞品网站的月访问量估算和来自 AI 助手的流量占比 | [seo-research-skills](https://github.com/data-x-api/seo-research-skills) | 每站 $0.002，100 站 $0.20 |
| **应用评价** | | |
| 批量导出 App Store、Google Play 评价，按版本看差评 | [一条命令存成 CSV](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/export-app-store-google-play-reviews.md) | Google Play 200 条 $0.015；App Store 500 条 $0.051 |
| 导出一个应用最近 100 条评价 | [网页工具](https://dataxapi.com/zh/tools/app-review-export/?ref=gh-dataxapi) | 每天免费 3 次 |
| 从一二星评价里找竞品的短板 | [官网教程](https://dataxapi.com/zh/guides/find-complaints-in-app-reviews/?ref=gh-dataxapi) | 示例 60 次调用 $0.18 |
<!-- tasks:end -->

按别的方式找：[250 多篇常见问题](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/answers)（小红书、抖音、公众号等平台能取什么、多少钱） · [按数据类型](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/data-types)（评论、达人报价、热榜、视频转文字、广告库、商品、AI 回答，各平台一张表） · [对比和选型](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/compare) · [技能](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/skills)（评论分析、达人筛选、竞品监测等，跑一轮多少钱） · [接进 Claude、Cursor、Dify、扣子、n8n](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/integrations)

In English: [250 questions](https://github.com/data-x-api/dataxapi/tree/main/docs/answers) · [by type of data](https://github.com/data-x-api/dataxapi/tree/main/docs/data-types) (comments, transcripts, trends, ad libraries, products, AI answers) · [comparisons and prices](https://github.com/data-x-api/dataxapi/tree/main/docs/compare) · [guides by task](https://github.com/data-x-api/dataxapi/tree/main/docs/guides) · [set-up for Claude, Cursor, ChatGPT, n8n](https://github.com/data-x-api/dataxapi/tree/main/docs/integrations)

**让 WorkBuddy、Claude Code、Codex、Cursor 直接用**：[先注册](https://dataxapi.com/zh/signin/?button=gh-dataxapi)，装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，浏览器里点同意就接好了，不用复制 Key。原来的配置会先备份，末尾加 `--undo` 可以撤销。

自己写代码：在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-dataxapi)建一把 Key，免费试用不用绑卡；正式用 $10 起充，余额不过期，用多少扣多少。

## 分平台起价

<!-- prices:start -->
价格来自线上接口目录，2027-01-02 的价目，单位美元；起价是这个平台最便宜的一个接口调用一次的价格，Google 那行只算自然结果。全部接口和价格见[价格页](https://dataxapi.com/zh/pricing/?ref=gh-dataxapi)。

| 平台 | 起价（一次） | 常用的一次多少钱 |
|---|---:|---|
| **社交媒体** | | |
| 抖音 | $0.0015 | 抖音视频搜索 $0.02；抖音用户视频 $0.002；抖音热榜 $0.002 |
| 小红书 | $0.015 | 小红书笔记搜索 $0.02；小红书用户笔记 $0.02 |
| 微信公众号 | $0.012 | 微信公众号文章列表 $0.02；微信公众号文章详情 $0.02 |
| 微信视频号 | $0.015 | 微信搜一搜视频号视频搜索 $0.02；微信视频号用户作品 $0.02 |
| 快手 | $0.002 | 快手视频搜索 $0.02；快手热榜 $0.002 |
| B 站 | $0.002 | B站视频搜索 $0.002；B站用户投稿 $0.002 |
| 微博 | $0.002 | 微博实时搜索 $0.002；微博热搜榜 $0.002 |
| 知乎 | $0.002 | 知乎内容搜索 $0.002；知乎问题回答 $0.002 |
| TikTok | $0.001 | TikTok 用户作品 $0.002；TikTok 视频评论 $0.002 |
| Instagram | $0.0011 | Instagram 用户帖子 $0.002；Instagram 帖子评论 $0.002 |
| X（推特） | $0.0003 | X 帖子搜索 $0.002；X 用户帖子列表 $0.002 |
| YouTube | $0.001 | YouTube 视频搜索 $0.001；YouTube 视频字幕 $0.002 |
| Reddit | $0.0008 | Reddit 帖子搜索 $0.002；Reddit 帖子评论 $0.002 |
| LinkedIn | $0.0008 | LinkedIn 帖子搜索 $0.002；LinkedIn 公司帖子 $0.002 |
| **达人投放** | | |
| 抖音星图 | $0.002 | 抖音星图达人搜索 $0.004；抖音星图达人传播数据 $0.004 |
| 小红书蒲公英 | $0.035 | 小红书蒲公英博主搜索 $0.04；小红书蒲公英博主详情 $0.04 |
| 巨量算数（抖音指数） | $0.002 | 抖音巨量算数关键词热度趋势 $0.006 |
| **电商** | | |
| 淘宝 | $0.015 | 淘宝商品搜索 $0.03 |
| 京东 | $0.005 | 京东商品搜索 $0.02；京东商品详情 $0.005 |
| 1688 | $0.002 | 1688 货源搜索 $0.002；1688 商品详情 $0.005 |
| 闲鱼 | $0.002 | 闲鱼商品搜索 $0.02；闲鱼商品详情 $0.015 |
| 抖音商城 | $0.025 | 抖音商品搜索 $0.025；抖音商品详情 $0.025 |
| 亚马逊 | $0.0003 | 亚马逊商品搜索 $0.0003；亚马逊商品详情 $0.003 |
| eBay | $0.0003 | eBay 在售商品搜索 $0.0003；eBay 已售商品记录 $0.006 |
| TikTok Shop | $0.0015 | TikTok Shop 商品搜索 $0.002；TikTok Shop 商品详情 $0.002 |
| Shopee | $0.0015 | Shopee 虾皮商品搜索 $0.015 |
| Temu | $0.003 | Temu 商品搜索 $0.003；Temu 商品详情 $0.005 |
| **AI 回答** | | |
| ChatGPT | $0.00216 | ChatGPT 网页版回答与引用 $0.00216 |
| 豆包 | $0.0075 | 豆包网页版回答（未登录） $0.0075；豆包网页版回答与引用 $0.02292 |
| DeepSeek | $0.00768 | DeepSeek 联网回答（官方接口） $0.00768；DeepSeek 网页版回答与引用 $0.02292 |
| 元宝 | $0.02292 | 元宝网页版回答与引用 $0.02292 |
| 千问 | $0.0075 | 千问网页版回答与引用 $0.0075 |
| Perplexity | $0.00384 | Perplexity 网页版回答与引用 $0.00384 |
| **搜索和网页** | | |
| Google 搜索 | $0.0009 | Google 搜索结果 $0.0009；Google 搜索并读取网页正文 $0.0075；Google AI 概览（AI Overviews） $0.00192 |
| 必应 | $0.0045 | 必应搜索结果整页（SERP） $0.0045 |
| 百度 | $0.005 | 百度搜索结果 $0.005 |
| 任意网页 | $0.001 | 网页转 Markdown $0.001；网页整页长截图 $0.00234 |
| **应用评价** | | |
| App Store | $0.0009 | App Store 应用评价 $0.003；App Store 应用详情 $0.0009 |
| Google Play | $0.0009 | Google Play 应用评价 $0.003；Google Play 应用详情 $0.0009 |
| Google 地图 | $0.0012 | Google 地图地点搜索 $0.002；Google 地图地点评价 $0.0012 |
<!-- prices:end -->

## 安装和接入 / Install

[DataXAPI](https://dataxapi.com/?ref=gh-dataxapi) is the market data layer for AI: public data from Douyin, Xiaohongshu (RedNote),
TikTok, WeChat, X, YouTube and more, read live by your AI and your code with one key and one response shape. Paid per
call from $0.0003; failed calls are free. New accounts can try it free: up to 333 calls, no card. Social media is the
largest category; creator rate cards (星图, 蒲公英), keyword indexes (巨量算数), ad libraries and shop products are the
others. The live catalog is at [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-dataxapi).

This repository holds the source of the two SDKs and the documents agents read. It is a mirror: it is overwritten from
our main repository at every release. Questions and bugs: open an issue.

| | Install | Source here |
|---|---|---|
| TypeScript SDK | `npm install @dataxapi/sdk` | `typescript/` |
| Python SDK | `pip install dataxapi` | `python/` |
| Command line | `npx dataxapi --help` | published on npm as one file |
| MCP server | `https://api.dataxapi.com/mcp` | hosted |
| MCP server on stdio | `npx -y @dataxapi/mcp` or `uvx dataxapi-mcp` | [data-x-api/dataxapi-mcp](https://github.com/data-x-api/dataxapi-mcp) |
| Agent Skills | `npx skills add data-x-api/skills` | [data-x-api/skills](https://github.com/data-x-api/skills) |
| Dify plugin | Install from [Dify Marketplace](https://marketplace.dify.ai/plugins/dataxapi/dataxapi), enter your DataXAPI key, then run Xiaohongshu note search for one page. Pass one note ID to Xiaohongshu note comments for one page ($0.02 each, $0.04 total). | [data-x-api/dify-plugin-dataxapi](https://github.com/data-x-api/dify-plugin-dataxapi) |
| n8n node | `n8n-nodes-dataxapi` | [data-x-api/n8n-nodes-dataxapi](https://github.com/data-x-api/n8n-nodes-dataxapi) |
| LangChain tools | `pip install langchain-dataxapi` | [data-x-api/langchain-dataxapi](https://github.com/data-x-api/langchain-dataxapi) |
| Claude Code plugin | `/plugin install dataxapi --marketplace data-x-api/claude-dataxapi` | [data-x-api/claude-dataxapi](https://github.com/data-x-api/claude-dataxapi) |
| Codex plugin | `codex plugin marketplace add data-x-api/codex-dataxapi`, then `codex plugin add dataxapi@dataxapi` | [data-x-api/codex-dataxapi](https://github.com/data-x-api/codex-dataxapi) |
| DeepSeek Harness plugin | `dsh plugin --profile web add @dataxapi/dsh` | [data-x-api/dsh-dataxapi](https://github.com/data-x-api/dsh-dataxapi) |

## Quick start

TypeScript:

```ts
import { DataXAPI } from "@dataxapi/sdk";
const dx = new DataXAPI(); // reads DATAXAPI_API_KEY
const result = await dx.douyin.videos.comments.list({ id: "7694940173372575014" });
```

Python:

```python
from dataxapi import DataXAPI
dx = DataXAPI()  # reads DATAXAPI_API_KEY
result = dx.douyin.videos.comments.list(id="7694940173372575014")
```

HTTP: `GET https://api.dataxapi.com/v1/douyin/videos/comments/list?id=7694940173372575014` with
`Authorization: Bearer $DATAXAPI_API_KEY`. An endpoint's path is its ID with the dots as slashes, under `/v1`.

Make a key in the [console](https://dataxapi.com/console/keys/?ref=gh-dataxapi). Every result carries what the call was charged
(`meta.billing.amount`, in US dollars). One call is one page; a next page is a new call.

## Connect an AI agent

Claude Code, Codex, Cursor and WorkBuddy take one command. [Sign up](https://dataxapi.com/signin/?button=gh-dataxapi) (free trial, no card), install Node.js 20 or later, open the client once and quit it, then run:

```bash
npx -y dataxapi@latest connect
```

Check the code in your browser and approve. There is no key to copy. It backs up your config and adds only the DataXAPI entry; `--undo` removes it.

To set it up by hand, keep the key in the client’s connection settings; see [agents.md](https://dataxapi.com/agents.md?ref=gh-dataxapi). Add the MCP server: `https://api.dataxapi.com/mcp` (streamable HTTP), header `Authorization: Bearer <your key>`;
ChatGPT and Claude connect by OAuth with the address alone. Five tools: `find` and `describe` (free, no key), `call`
(charged), `read_more` and `account` (free). Guides for each client: [dataxapi.com/mcp](https://dataxapi.com/mcp/?ref=gh-dataxapi).

### WorkBuddy 里列出三个账号的作品

第一次用，在「插件 → MCP 服务器 → 配置 MCP」添加远程地址 `https://api.dataxapi.com/mcp`，在配置的请求头里填 `Authorization: Bearer <你的 Key>`。不用安装本地桥。配过就复用现有连接，先用免费的 `describe` 核对参数和最高单价。密钥只填在连接配置里。

把下面的占位符换成三个公开账号的信息，再交给助手。

> 列出抖音 <主页链接>、小红书 <主页链接>、B 站 <数字 mid> 各自第一页作品，按平台、作品编号、标题或文案、发布时间列成表。先报总价上限，等我确认。每个平台最多调用一次，不翻页、不重试，遇到错误保留已有结果。最后列出每次实收。

| 平台 | `call` 接口 | 输入 | 每次 `max_price`（美元） |
|---|---|---|---|
| 抖音 | `douyin.users.videos.list` | `url` | `"0.002"` |
| 小红书 | `xiaohongshu.users.notes.list` | `url` | `"0.02"` |
| B 站 | `bilibili.users.videos.list` | `id` | `"0.002"` |

按表中上限各取一页，一轮最多 $0.024。请把表格一起交给助手，要求每次传入对应的 `max_price`。它只限制单次调用。若报价提高、需要补查或翻页，先停下，重新确认预算。

## Download a video, or get what is said in it (下载无水印视频、视频转文字)

The command line does both from a post's link, or the whole share text the app copies. Node 20 or later; the key is
read from `DATAXAPI_API_KEY`, or `npx dataxapi login` saves one.

```bash
npx dataxapi download "https://www.douyin.com/video/7694940173372575014" --out ./files
npx dataxapi download "<share text copied from the app>" --audio      # only the audio
npx dataxapi transcript "https://www.douyin.com/video/7694940173372575014" --srt subs.srt --txt words.txt
npx dataxapi transcript "<a long video's link>" --wait 0              # prints the job, to fetch its text later
```

What these printed on 2026-12-04:

```text
$ npx dataxapi download "https://www.douyin.com/video/7694940173372575014" --out ./files
Saved 2 files to ./files (douyin.videos.media.get):
  7694940173372575014.mp4         637.0 KB
  7694940173372575014.cover.webp  23.1 KB
Charged $0.002 in all (1 call)

$ npx dataxapi transcript "https://www.douyin.com/video/7694940173372575014" --srt subs.srt
Written to ./subs.srt
Charged $0.0058 in all (1 call)

$ head -3 subs.srt
1
00:00:00,120 --> 00:00:01,880
将与你相逢。
```

| Command | Platforms |
|---|---|
| `download`: the video without watermark, its cover and pictures; `--all` every quality, the audio, subtitles and live photos | Douyin, Xiaohongshu (video and image notes), Bilibili, Kuaishou, Weibo, WeChat Channels, TikTok, Instagram |
| `transcript`: the words with each sentence timed; `--srt`, `--txt` write files; `--speakers` tells speakers apart | Douyin, Xiaohongshu, Bilibili, Kuaishou, Weibo, WeChat Channels, TikTok, YouTube, Instagram, X, LinkedIn, Reddit, Meta ads |

- Files go from the platform's own addresses straight to your disk, written as they arrive. An address that has
  expired is asked for again once.
- A video of up to 5 minutes comes back as text at once. One up to 2 hours is answered with a job and recognised
  meanwhile: `transcript` waits for it (`--wait`, 1800 seconds unless said), or `--wait 0` prints the command that
  fetches it later, within 24 hours.
- A transcript is charged a call plus each minute of speech recognised, a part minute counted as one; asking with the
  job is free until the text is there. A video in which nobody speaks, a post that is gone and a failed call cost
  nothing. Every price: [dataxapi.com/pricing](https://dataxapi.com/pricing/?ref=gh-dataxapi).
- The same from code: `dx.douyin.videos.media.get({ url })` and `dx.douyin.videos.transcript.get({ url })`; each
  platform's are `<platform>.….media.get` and `….transcript.get` in [docs/apis.md](https://github.com/data-x-api/dataxapi/blob/main/docs/apis.md).

中文：命令行一条命令下载无水印视频、封面和图片（`download`），或把视频里说的话转成文字和 SRT 字幕（`transcript`），给作品链接或
App 复制的整段分享文案都行。抖音、小红书、B站、快手、微博、视频号都支持，TikTok、YouTube、Instagram 等也有。5 分钟以内的视频当场出文字；
2 小时以内的长视频先提交，命令会等它识别完（`--wait 0` 只打印凭证，24 小时内再取）。转文字按次收费、识别的语音另按分钟收，不足一分钟按一分钟；
没人说话、作品已删除、调用失败都不收费。文件从平台地址直接下载到你的电脑，不经过我们。

## Platforms and example endpoints

| Platform | Example endpoints |
|---|---|
| Douyin API (抖音) | `douyin.videos.search`, `douyin.videos.comments.list`, `douyin.users.get`; 巨量算数 keyword index `douyin.index.keywords.history`; 星图 rate card `douyin.xingtu.creators.rates.get` |
| Xiaohongshu (RedNote) API (小红书) | `xiaohongshu.notes.search`, `xiaohongshu.notes.comments.list`, `xiaohongshu.users.get`; 蒲公英 creators `xiaohongshu.pgy.creators.get` |
| TikTok API | `tiktok.videos.search`, `tiktok.videos.transcript.get`, `tiktok.shop.products.reviews.list`, `tiktok.creative_center.ads.search` |
| WeChat (微信公众号, 视频号) | `wechat_mp.accounts.articles.list`, `wechat_mp.articles.metrics`, `wechat_channels.videos.comments.list` |
| Kuaishou, Bilibili, Weibo, Zhihu | `kuaishou.videos.search`, `bilibili.videos.get`, `weibo.trends.list`, `zhihu.questions.answers.list` |
| X, YouTube, Instagram, Reddit | `x.posts.search`, `youtube.videos.transcript.get`, `instagram.users.posts.list`, `reddit.posts.comments.list` |
| Facebook, Threads, LinkedIn, Telegram, Pinterest | `facebook.pages.posts.list`, `threads.posts.search`, `linkedin.companies.posts.list`, `telegram.channels.messages.list`, `pinterest.pins.search` |
| Ad libraries | `meta.ads.search`, `google.advertisers.ads.list`, `linkedin.ads.search`, `tiktok.ads.search` |

Every endpoint, with its parameters, fields, price and a recorded example answer: `docs/apis/` here, or
[dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-dataxapi).

## What is in `docs/`

| File | What it is |
|---|---|
| `docs/agents.md` | What an agent reads to set itself up |
| `docs/llms.txt`, `docs/llms-full.txt` | The index for language models; every endpoint on a line |
| `docs/openapi.json` | The interface description |
| `docs/apis.md`, `docs/apis/` | Every platform and every endpoint, one Markdown page each |
| `docs/docs/objects/` | The shared objects: post, comment, account, creator, ad, product… |
| `docs/mcp.md`, `docs/mcp/`, `docs/mcp-tools.json` | The MCP server, per platform, and its tool list |
| `docs/prices.json` | Every endpoint's unit and price |
| `docs/zh/guides/`, `docs/zh/answers/` | 按任务写的中文教程和问答 / Guides by task, in Chinese, each with a script and a real run |
| `docs/zh/` | The same documents in Chinese (中文): `docs/zh/apis.md` and `docs/zh/apis/`, one page per endpoint |

## By platform

| 平台 / Platform | Every endpoint, scripts and recorded answers |
|---|---|
| 抖音（视频、评论、播放量、巨量算数、星图）/ Douyin | [data-x-api/douyin-api](https://github.com/data-x-api/douyin-api) |
| 微信（公众号、视频号、搜一搜、微信指数）/ WeChat | [data-x-api/wechat-api](https://github.com/data-x-api/wechat-api) |
| 视频号（账号搜索、作品、评论、互动数据、直播回放）/ WeChat Channels | [data-x-api/wechat-channels-api](https://github.com/data-x-api/wechat-channels-api) |
| 小红书（笔记、评论、博主、蒲公英）/ Xiaohongshu (RedNote) | [data-x-api/xiaohongshu-api](https://github.com/data-x-api/xiaohongshu-api) |
| 知乎 / Zhihu | [data-x-api/zhihu-api](https://github.com/data-x-api/zhihu-api) |
| 微博 / Weibo | [data-x-api/weibo-api](https://github.com/data-x-api/weibo-api) |
| B站 / Bilibili | [data-x-api/bilibili-api](https://github.com/data-x-api/bilibili-api) |
| 快手 / Kuaishou | [data-x-api/kuaishou-api](https://github.com/data-x-api/kuaishou-api) |
| TikTok | [data-x-api/tiktok-api](https://github.com/data-x-api/tiktok-api) |
| X (Twitter) | [data-x-api/x-twitter-api](https://github.com/data-x-api/x-twitter-api) |
| YouTube | [data-x-api/youtube-api](https://github.com/data-x-api/youtube-api) |
| Reddit | [data-x-api/reddit-api](https://github.com/data-x-api/reddit-api) |
| Instagram | [data-x-api/instagram-api](https://github.com/data-x-api/instagram-api) |
| 广告库 / Ad libraries (Meta, Google, TikTok, LinkedIn) | [data-x-api/ad-library-api](https://github.com/data-x-api/ad-library-api) |

## Ready-to-run projects

Small projects, one task each: one script or one file, no dependencies, with the output of a real run in the README.

| 要办的事 / Task | Project |
|---|---|
| 每天盯同行：小红书、抖音、公众号、视频号、B 站、快手、微博、TikTok、Instagram、YouTube、X，日报推到飞书、企业微信、钉钉、Slack、Discord / Watch competitors on TikTok, Instagram, YouTube, X and seven Chinese platforms every day | [social-media-monitor](https://github.com/data-x-api/social-media-monitor) · `uvx social-media-monitor` |
| 浏览器插件：打开网页点一下，导出抖音、小红书等 27 个平台的评论，视频转文字 / Browser extension: export comments to Excel and videos to text from the page you are on | [comment-exporter-extension](https://github.com/data-x-api/comment-exporter-extension) |
| 批量视频转文字：小红书、B 站、抖音、快手、视频号、TikTok、YouTube，贴链接或给一个博主 / Bulk video transcripts from links or a creator, YouTube and TikTok included | [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts) · `uvx bulk-video-transcripts` |
| 公众号历史文章批量导出，按词和按号查漏 / Export a WeChat Official Account's articles | [wechat-article-export](https://github.com/data-x-api/wechat-article-export) · `uvx wechat-article-export` |
| 把公众号变成 RSS 订阅 / WeChat Official Accounts as RSS feeds | [wechat-rss](https://github.com/data-x-api/wechat-rss) · `uvx wechat-rss` |
| 不用登录的小红书 MCP / Xiaohongshu MCP with no login | [xiaohongshu-mcp-no-login](https://github.com/data-x-api/xiaohongshu-mcp-no-login) |
| 小红书按关键词搜笔记，再取同一篇的详情和评论 / Xiaohongshu (RedNote) search, note details and comments to CSV | [xiaohongshu-search-comments](https://github.com/data-x-api/xiaohongshu-search-comments) · `uvx xiaohongshu-search-comments` |
| 小红书、抖音达人报价批量查，按类目、粉丝数、报价找 / Find RedNote and Douyin influencers with their rates, to CSV | [xiaohongshu-douyin-influencer-rates](https://github.com/data-x-api/xiaohongshu-douyin-influencer-rates) · `uvx xiaohongshu-douyin-influencer-rates` |
| 竞品广告：一个官网同时查 Meta、Google、TikTok、LinkedIn / A competitor's ads from four ad libraries in one CSV | [competitor-ads-finder](https://github.com/data-x-api/competitor-ads-finder) · `uvx competitor-ads-finder` |
| 找低粉爆款：一个关键词，找出粉丝不多却火了的内容 / Viral video finder: outliers on TikTok, YouTube, RedNote and Douyin | [viral-video-finder](https://github.com/data-x-api/viral-video-finder) · `uvx viral-video-finder` |
| 导出一个视频号的全部作品，可补逐字稿、存视频 / Export every video of a WeChat Channels account to CSV | [wechat-channels-videos-export](https://github.com/data-x-api/wechat-channels-videos-export) · `uvx wechat-channels-videos-export` |
| 查蒲公英达人的报价和数据 / Xiaohongshu PGY creator rates and data | [pugongying-api](https://github.com/data-x-api/pugongying-api) |
| 查抖音指数和巨量算数 / Douyin index keyword trends | [douyin-index-api](https://github.com/data-x-api/douyin-index-api) |
| B 站视频评论导出，可带楼中楼回复 / Export Bilibili video comments and replies to CSV | [bilibili-comments-export](https://github.com/data-x-api/bilibili-comments-export) · `uvx bilibili-comments-export` |
| 抖音博主作品导出 / Export a Douyin creator's videos to CSV | [douyin-user-videos-export](https://github.com/data-x-api/douyin-user-videos-export) · `uvx douyin-user-videos-export` |
| 抖音评论批量导出，可带楼中楼回复 / Export Douyin comments and replies in bulk to CSV | [douyin-comments-export](https://github.com/data-x-api/douyin-comments-export) · `uvx douyin-comments-export` |
| 按视频号作品导出评论和回复，支持断点续取 / Export WeChat Channels comments and replies to CSV | [wechat-channels-video-comments](https://github.com/data-x-api/wechat-channels-video-comments) · `uvx wechat-channels-video-comments` |
| 导出 Reddit 原帖和讨论，保留回复层级和原文链接 / Export a Reddit thread to CSV with reply depth and source links | [reddit-thread-export](https://github.com/data-x-api/reddit-thread-export) · `uvx reddit-thread-export` |
| 自媒体数据技能合集：找爆款选题、导评论、视频转文字、盯同行 / Skills for Chinese social media data | [zimeiti-skills](https://github.com/data-x-api/zimeiti-skills) |

## Links

[Pricing](https://dataxapi.com/pricing/?ref=gh-dataxapi) · [Docs](https://dataxapi.com/docs/?ref=gh-dataxapi) · [All endpoints](https://dataxapi.com/apis/?ref=gh-dataxapi) ·
[MCP](https://dataxapi.com/mcp/?ref=gh-dataxapi) · [Skills](https://dataxapi.com/skills/?ref=gh-dataxapi) · [Status](https://dataxapi.com/status/?ref=gh-dataxapi) ·
[Changelog](https://dataxapi.com/changelog/?ref=gh-dataxapi) · [中文](https://dataxapi.com/zh/?ref=gh-dataxapi)

## 中文

DataXAPI 是给 AI 的市场数据层：抖音、小红书、TikTok、微信公众号和视频号、快手、B站、微博、知乎、X、YouTube 等平台的公开市场数据，你的 AI 和代码用一把 Key、同一种返回结构实时取回，按次付费，一次 $0.0003 起；调用失败不收费。新账户免费试用，最多 333 次，不用绑卡。社媒是最大的品类，另有星图和蒲公英的达人报价、巨量算数的关键词指数、广告库和电商商品。接进 AI：把上面那段提示词（换成你自己的 Key）贴给你的 agent。中文文档：[dataxapi.com/zh/docs](https://dataxapi.com/zh/docs/?ref=gh-dataxapi)。

每个接口的中文文档在这个仓库里也有一份：目录是 [`docs/zh/apis.md`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/apis.md)，每个接口一页在 [`docs/zh/apis/`](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/apis/)，写明参数、返回字段、价格和一段录下来的真实返回。给模型读的索引是 [`docs/zh/llms.txt`](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/llms.txt)。

## Licence

MIT
