# 按任务找教程

抖音、小红书、公众号、热榜、达人报价、Instagram，还有电商、AI 回答、搜索和应用评价：按你要做的事找。每篇第一段先说能不能做、大概多少钱，再给能直接复制的脚本、命令或配置。教程在这个文件夹，问答在 [`../answers/`](../answers/)。

| 你想做什么 | 看这里 | 大约花多少 |
|---|---|---|
| **社交媒体** | | |
| 每天盯同行的小红书、抖音、公众号，日报推到飞书、企业微信、钉钉 | [一份名单盯三个平台](watch-competitors-on-xiaohongshu-douyin-wechat.md) | 3 个关键词加 15 个账号，一个月约 $8 到 $12 |
| 把一批小红书、B 站、抖音、快手视频转成文字，或转一个博主最近几十条 | [贴链接，批量转文字](video-to-text-xiaohongshu-bilibili-douyin.md) | 3 分钟一条：抖音 $0.0134，B 站 $0.0154，小红书最多 $0.0314 |
| 订阅一批公众号，转成 RSS，更新推到飞书 | [wewe-rss 失效后怎么换](wechat-to-rss-and-feishu.md) | 每个号查一次 $0.02；20 个号每天一次，一个月约 $12 |
| 把抖音、微博、知乎、B 站、小红书、快手的热榜存成一张表 | [热榜存成一张表](hot-lists-to-one-table.md) | 6 张榜一次 $0.03 |
| 导出一个 Instagram 账号的帖子和评论 | [导出 Instagram 账号](export-instagram-posts-and-comments.md) | 100 篇帖子、每篇 3 页评论约 $0.62 |
| 弄清官方开放平台够不够用 | [抖音、小红书、微信官方能拿到什么](../answers/official-open-platforms.md) | 数据接口一页 $0.002~$0.02 |
| 下载无水印视频，把视频里说的话转成文字 | [一条命令下载、转文字](https://github.com/data-x-api/dataxapi#download-a-video-or-get-what-is-said-in-it-下载无水印视频视频转文字) | 抖音下载一条 $0.002 |
| **达人投放** | | |
| 批量查星图、蒲公英达人的报价和数据 | [一次查一批博主](creator-rates-xingtu-pgy.md) | 已有 200 个编号：星图 $0.016，蒲公英 $8；按词搜 10 页（最多 200 位）：$0.04 / $0.40 |
| 蝉妈妈、千瓜、新榜、飞瓜、灰豚的数据想用程序取 | [五家有没有 API，换什么取](../answers/chanmama-qiangua-newrank-feigua-huitun-api.md) | 四个来源各取一页 $0.085 |
| **接进工具和 AI** | | |
| 在 Dify、扣子、n8n 里用小红书、抖音、公众号数据 | [三个工具各怎么接](social-data-in-dify-coze-n8n.md) | 每天取三页，一个月 $1.80 |
| 让 WorkBuddy、Claude Code、Cursor、DeepSeek Harness 自己取数 | [一段话四处用](data-for-ai-assistants.md) | 一份竞品日报 $0.06，模型费另算 |
| **电商** | | |
| 每天盯淘宝、京东、1688、闲鱼的竞品价格 | [一个词查四个平台，再固定几件看涨跌](price-monitoring-taobao-jd-1688-xianyu.md) | 一个词四个平台 $0.072；盯 30 件一个月 $7.50 |
| 比较同款商品在亚马逊和 eBay 的标价 | [示例脚本](https://github.com/data-x-api/dataxapi/tree/main/examples/marketplace-prices/) | 两站各一页 $0.0006 |
| 查 eBay 最近卖出的价格 | [网页工具](https://dataxapi.com/zh/tools/ebay-sold-prices/?ref=gh-dataxapi) | 每天免费查 3 个词 |
| 盯亚马逊竞品的价格、跟卖和搜索排名 | [官网教程](https://dataxapi.com/zh/guides/track-amazon-competitor-prices/?ref=gh-dataxapi) | 示例 41 次调用 $0.11 |
| 一个 Key 查亚马逊、沃尔玛、eBay、Temu、Shopee | [官网问答](https://dataxapi.com/zh/answers/one-api-for-amazon-walmart-ebay-temu-shopee/?ref=gh-dataxapi) | 七家各搜一次 $0.031 |
| **AI 回答** | | |
| 查品牌有没有被豆包、DeepSeek、ChatGPT 推荐，引用了谁 | [一条命令问三家](is-my-brand-recommended-by-ai.md) | 20 个问题问三家 $0.65 |
| 看 ChatGPT 回答一个问题时引用了哪些网页 | [示例脚本](https://github.com/data-x-api/dataxapi/tree/main/examples/ai-answers/) | 一个问题 $0.00216 |
| 查 AI 的回答里有没有引用我的网站 | [网页工具](https://dataxapi.com/zh/tools/ai-citation-checker/?ref=gh-dataxapi) | 每天免费问 3 次 |
| 每周测一次豆包、元宝、ChatGPT 提没提到我的品牌 | [官网教程](https://dataxapi.com/zh/guides/check-brand-in-ai-answers-weekly/?ref=gh-dataxapi) | 30 道题问三家 $1.44 |
| **搜索和网页** | | |
| 给 AI Agent 加联网搜索 | [官网问答](https://dataxapi.com/zh/answers/web-search-api-for-ai-agents/?ref=gh-dataxapi) | 每千次 $0.90 起 |
| 必应搜索 API 停了，换一个 | [20 行代码换掉旧接口](../answers/bing-search-api-alternative.md) | 每千次：Google 或 Brave 结果 $0.90，必应结果 $4.50 |
| 给一个网址，截整页长图 | [官网问答](https://dataxapi.com/zh/answers/website-screenshot-api/?ref=gh-dataxapi) | 一张 $0.00234 |
| **应用评价** | | |
| 批量导出 App Store、Google Play 评价，按版本看差评 | [一条命令存成 CSV](export-app-store-google-play-reviews.md) | Google Play 200 条 $0.015；App Store 500 条 $0.051 |
| 导出一个应用最近 100 条评价 | [网页工具](https://dataxapi.com/zh/tools/app-review-export/?ref=gh-dataxapi) | 每天免费 3 次 |
| 从一二星评价里找竞品的短板 | [官网教程](https://dataxapi.com/zh/guides/find-complaints-in-app-reviews/?ref=gh-dataxapi) | 示例 60 次调用 $0.18 |

第一次用：在[控制台](https://dataxapi.com/zh/console/keys/?ref=gh-dataxapi)建一把 Key，新账户免费试用最多 333 次、共 $0.10，不用绑卡。每个接口的参数和返回字段见[接口目录](../README.md)。
