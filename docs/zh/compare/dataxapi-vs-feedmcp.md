# DataXAPI 和 FeedMCP 有什么区别？社媒数据 API 选哪家

两家用法很像：都是一把 Key 取多平台公开数据，有 REST 接口也有远程 MCP，按次付费，出错不收费。主要差在三处：

- **接口数**：DataXAPI 495 个，FeedMCP 194 个。
- **价格**：158 个接口两家编号相同、都按次计费。逐个相比，DataXAPI 每一个都更便宜，中位数是 FeedMCP 的三分之二。
- **品类**：DataXAPI 除了社媒，还有电商、AI 回答、搜索结果和应用评价。

本文由 DataXAPI 写。数字是两家 2026-12-25 的公开标价，没有算充值赠送；价格会变，以当天的价目为准：[DataXAPI](https://dataxapi.com/prices.json)、[FeedMCP](https://feedmcp.com/prices.json)。

## 常用接口的价格

| 取什么 | 接口编号（两家相同） | DataXAPI | FeedMCP |
|---|---|---:|---:|
| 小红书笔记搜索 | `xiaohongshu.notes.search` | $0.02 | $0.04，用到备用线路时最高 $0.12 |
| 小红书笔记评论 | `xiaohongshu.notes.comments.list` | $0.02 | $0.03，最高 $0.10 |
| 公众号文章正文 | `wechat_mp.articles.get` | $0.02 | $0.03，最高 $0.08 |
| 公众号文章列表 | `wechat_mp.accounts.articles.list` | $0.02 | $0.03，最高 $0.06 |
| 抖音视频搜索 | `douyin.videos.search` | $0.02 | $0.03 |
| 抖音视频评论 | `douyin.videos.comments.list` | $0.002 | $0.003 |
| 微博评论 | `weibo.posts.comments.list` | $0.002 | $0.003 |
| B 站视频评论 | `bilibili.videos.comments.list` | $0.002 | $0.003 |
| TikTok 视频评论 | `tiktok.videos.comments.list` | $0.002 | $0.003 |

FeedMCP 的部分接口标了备用价：主线路取不到、自动换备用线路时按更高的价收，把单次限价设成基础价可以关掉。DataXAPI 的这些接口都是一个价。

按量算：每天搜 10 个小红书关键词、每个 3 页，30 天是 900 次，按基础价，DataXAPI 是 $18，FeedMCP 是 $36。

## 能取的数据

| | DataXAPI | FeedMCP |
|---|---|---|
| 接口数 | 495 | 194 |
| 社媒平台：小红书、抖音、公众号、视频号、微博、B 站、知乎、快手、TikTok、YouTube、X 等 | 有 | 有 |
| 达人投放：星图、蒲公英 | 有 | 有 |
| 电商：淘宝、京东、1688、抖音商城、亚马逊、eBay、TikTok Shop 等 | 有 | 只有 TikTok Shop |
| AI 回答和引用：DeepSeek、豆包、元宝、千问、ChatGPT 等 | 有 | 没有 |
| 搜索结果：Google、必应、Brave 等 | 有 | 没有 |
| 应用商店评价 | 有 | 没有 |
| 免费看的热榜网页 | 抖音、微博、知乎、B 站、小红书、快手、Reddit 和 X 各国 | 抖音、微博、知乎、B 站、快手、X |

## 用起来

| | DataXAPI | FeedMCP |
|---|---|---|
| 远程 MCP、REST、OpenAPI | 有 | 有 |
| OAuth 登录，ChatGPT 和 Claude 里不用贴 Key | 有 | 有 |
| 每把 Key 的花费上限、单次限价、24 小时内重发不重复扣 | 有 | 有 |
| 请求 `Accept: text/markdown` 直接拿 Markdown | 有 | 有 |
| 热榜按日存档 | 有 | 有，近 90 天，可以按词查 |
| 免费试用 | $0.10，不绑卡 | $0.10，不绑卡 |

DataXAPI 的 Markdown 和热榜存档可以自己验：

```bash
curl -sI -H 'Accept: text/markdown' https://dataxapi.com/zh/mcp/ | grep -i content-type    # text/markdown
```

热榜存档在[热搜页](https://dataxapi.com/zh/tools/hot-search/?ref=gh-answer-feedmcp)，每个榜下面按日期列着。

## DataXAPI 适合谁

- 一次要取很多页、单价要低的：评论、搜索结果、账号作品。
- 社媒以外还要电商、AI 回答、搜索结果或应用评价，想用一把 Key 的。
- 要一条命令导出成表的：[15 个平台一个脚本](https://github.com/data-x-api/dataxapi/tree/main/examples/export)。

免费试用 $0.10，拿你自己的词跑一次，看字段、速度和扣费：

```bash
curl -G "https://api.dataxapi.com/v1/xiaohongshu/notes/search" --data-urlencode "query=咖啡" -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 出处

2026-12-25 读取：两家的 `prices.json`；FeedMCP 的[价格页](https://feedmcp.com/zh/pricing/)和[接口目录](https://feedmcp.com/zh/apis/)。

更多：[按任务找教程](https://github.com/data-x-api/dataxapi/tree/main/docs/zh/guides) · [DataXAPI 全部接口](../README.md) · [对比和选型](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/compare/README.md) · [接进你的 AI](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/integrations/README.md)

DataXAPI 团队
