# 在 AI 里用 TikTok 数据

问 AI TikTok 上的事，它用实时数据回答：39 个接口，通过 5 个 MCP 工具或一个技能包（Skill），一次 $0.0010 起。贴一段带 Key 的提示词就接好，失败的调用不收费。

更新于 2026-12-22

- 接口：39 (TikTok，同一种返回格式)
- 价格：$0.0010 起 (按接口各自的标价；失败不收费)
- MCP 工具：`find`, `describe`, `call`, `read_more`, `account` (其中 4 个免费，不用 Key)
- 技能包：[dataxapi-tiktok](https://dataxapi.com/skills/dataxapi-tiktok.zip)

## 复制这段提示词

> 读 https://dataxapi.com/agents.md，在这个 agent 里帮我接好 DataXAPI。我的 API Key 是 dx_…，之后所有 DataXAPI 的调用都用它。

贴给你的 AI. 它会去读提示词指向的那一页，自己接好。

问 TikTok 上的事：

- 找 TikTok 上讲露营咖啡的视频。
- 这条 TikTok 视频的评论里大家在说什么？
- TikTok Shop 上搜“便携榨汁杯”有哪些商品？
- 把这条 TikTok 视频的字幕取下来。

## 问 TikTok 什么，由哪个接口回答

你的 AI 会自己挑接口，拿不准时用 `find` 找。下面是它会找到的那个，和一次调用的价格。

| 你问 | 接口 | 价格 |
| --- | --- | --- |
| 找 TikTok 上讲露营咖啡的视频。 | [TikTok 视频搜索](https://dataxapi.com/zh/apis/tiktok/videos/search/) `tiktok.videos.search` | $0.0020 |
| 这条 TikTok 视频的评论里大家在说什么？ | [TikTok 视频评论](https://dataxapi.com/zh/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list` | $0.0020 |
| TikTok Shop 上搜“便携榨汁杯”有哪些商品？ | [TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/) `tiktok.shop.products.search` | $0.0020 |
| 把这条 TikTok 视频的字幕取下来。 | [TikTok 视频字幕](https://dataxapi.com/zh/apis/tiktok/videos/transcript/get/) `tiktok.videos.transcript.get` | $0.0020 |

## 一句问话，两次工具调用

问一句 TikTok 上的事时发生了什么：AI 免费找到接口，只为一次调用付钱。从清单里一眼看得出该用哪个接口时，连找都省了。

> 找 TikTok 上讲露营咖啡的视频。

|  |  |  |
| --- | --- | --- |
| `find({ query: "找 TikTok 上讲露营咖啡的视频。", platform: "tiktok" })` | 找到 tiktok.videos.search · 一次 $0.0020 | 免费 |
| `call({ capability: "tiktok.videos.search", query: "space station", max_price: "0.002" })` | 最多 30 条内容 · 精简档 | $0.0020 |

2 次工具调用 · 1 次扣费 · $0.0020. 拿到最多 30 条内容，都是标准格式。AI 据此回答，并说明这次花了多少。

## TikTok 技能包

给会读技能的 agent（Claude Code、Codex、Cursor）：一个 SKILL.md，列出 TikTok 的 39 个接口和价格，怎么用 MCP、命令行或 REST 调用，怎么翻页，以及哪个接口回答哪类问题。

对你的 AI 说：帮我从 https://dataxapi.com/skills/dataxapi-tiktok.zip 装上 DataXAPI 技能 dataxapi-tiktok。

## AI 能调的 TikTok 接口，全部 39 个

每一个都是 AI 传给 `call` 的接口编号。点名字进接口页：参数、字段和一份录好的返回。

| 接口 | 接口编号 | 价格 |
| --- | --- | --- |
| [TikTok 广告库搜索](https://dataxapi.com/zh/apis/tiktok/ads/search/) | `tiktok.ads.search` | $0.0020 |
| [TikTok 广告库按国家搜索](https://dataxapi.com/zh/apis/tiktok/ads/region/search/) | `tiktok.ads.region.search` | $0.0020 |
| [TikTok 广告库广告详情](https://dataxapi.com/zh/apis/tiktok/ads/get/) | `tiktok.ads.get` | $0.0020 |
| [TikTok 评论回复](https://dataxapi.com/zh/apis/tiktok/comments/replies/list/) | `tiktok.comments.replies.list` | $0.0020 |
| [TikTok 创意中心热门广告详情](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/get/) | `tiktok.creative_center.ads.get` | $0.0020 |
| [TikTok 创意中心热门广告逐秒表现](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/metrics/) | `tiktok.creative_center.ads.metrics` | $0.0020 |
| [TikTok 创意中心热门广告素材详情](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/get/) | `tiktok.creative_center.ads.top.get` | $0.0020 |
| [TikTok 创意中心按国家查热门广告](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/list/) | `tiktok.creative_center.ads.top.list` | $0.0700 |
| [TikTok 热门广告搜索（关键词与投放国家）](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/top/search/) | `tiktok.creative_center.ads.top.search` | $0.12 |
| [TikTok 创意中心热门广告搜索](https://dataxapi.com/zh/apis/tiktok/creative_center/ads/search/) | `tiktok.creative_center.ads.search` | $0.0020 |
| [TikTok 话题作品](https://dataxapi.com/zh/apis/tiktok/hashtags/videos/list/) | `tiktok.hashtags.videos.list` | $0.0020 |
| [TikTok 用户资料](https://dataxapi.com/zh/apis/tiktok/users/get/) | `tiktok.users.get` | $0.0020 |
| [TikTok 用户搜索](https://dataxapi.com/zh/apis/tiktok/users/search/) | `tiktok.users.search` | $0.0020 |
| [TikTok 用户作品](https://dataxapi.com/zh/apis/tiktok/users/videos/list/) | `tiktok.users.videos.list` | $0.0020 |
| [TikTok 视频评论](https://dataxapi.com/zh/apis/tiktok/videos/comments/list/) | `tiktok.videos.comments.list` | $0.0020 |
| [TikTok 视频详情](https://dataxapi.com/zh/apis/tiktok/videos/get/) | `tiktok.videos.get` | $0.0020 |
| [TikTok 视频搜索](https://dataxapi.com/zh/apis/tiktok/videos/search/) | `tiktok.videos.search` | $0.0020 |
| [TikTok 视频字幕](https://dataxapi.com/zh/apis/tiktok/videos/transcript/get/) | `tiktok.videos.transcript.get` | $0.0020 |
| [TikTok Shop 商品详情](https://dataxapi.com/zh/apis/tiktok/shop/products/get/) | `tiktok.shop.products.get` | $0.0020 |
| [TikTok Shop 商品评价](https://dataxapi.com/zh/apis/tiktok/shop/products/reviews/list/) | `tiktok.shop.products.reviews.list` | $0.0020 |
| [TikTok Shop 商品搜索](https://dataxapi.com/zh/apis/tiktok/shop/products/search/) | `tiktok.shop.products.search` | $0.0020 |
| [TikTok Shop 店铺商品](https://dataxapi.com/zh/apis/tiktok/shop/sellers/products/list/) | `tiktok.shop.sellers.products.list` | $0.0020 |
| [TikTok 用户粉丝列表](https://dataxapi.com/zh/apis/tiktok/users/followers/list/) | `tiktok.users.followers.list` | $0.0020 |
| [TikTok 热门话题标签](https://dataxapi.com/zh/apis/tiktok/trends/list/) | `tiktok.trends.list` | $0.0020 |
| [TikTok 用户关注列表](https://dataxapi.com/zh/apis/tiktok/users/following/list/) | `tiktok.users.following.list` | $0.0020 |
| [TikTok 推荐流视频](https://dataxapi.com/zh/apis/tiktok/videos/trending/) | `tiktok.videos.trending` | $0.0015 |
| [TikTok 音乐详情](https://dataxapi.com/zh/apis/tiktok/music/get/) | `tiktok.music.get` | $0.0010 |
| [TikTok 音乐下的视频](https://dataxapi.com/zh/apis/tiktok/music/videos/list/) | `tiktok.music.videos.list` | $0.0010 |
| [TikTok 无水印视频下载地址](https://dataxapi.com/zh/apis/tiktok/videos/media/get/) | `tiktok.videos.media.get` | $0.0020 |
| [TikTok Shop 类目列表](https://dataxapi.com/zh/apis/tiktok/shop/categories/list/) | `tiktok.shop.categories.list` | $0.0020 |
| [TikTok Shop 类目商品](https://dataxapi.com/zh/apis/tiktok/shop/categories/products/list/) | `tiktok.shop.categories.products.list` | $0.0020 |
| [TikTok Shop 达人带货数据](https://dataxapi.com/zh/apis/tiktok/shop/creators/get/) | `tiktok.shop.creators.get` | $0.0015 |
| [TikTok Shop 达人橱窗商品](https://dataxapi.com/zh/apis/tiktok/shop/creators/products/list/) | `tiktok.shop.creators.products.list` | $0.0025 |
| [TikTok Shop 搜索联想词](https://dataxapi.com/zh/apis/tiktok/shop/keywords/related/) | `tiktok.shop.keywords.related` | $0.0020 |
| [TikTok Shop 商品规格价格](https://dataxapi.com/zh/apis/tiktok/shop/products/skus/list/) | `tiktok.shop.products.skus.list` | $0.0020 |
| [TikTok Shop 热销榜](https://dataxapi.com/zh/apis/tiktok/shop/products/trending/) | `tiktok.shop.products.trending` | $0.0020 |
| [TikTok 达人粉丝国家分布](https://dataxapi.com/zh/apis/tiktok/users/audience/metrics/) | `tiktok.users.audience.metrics` | $0.0350 |
| [TikTok 账号所属地区](https://dataxapi.com/zh/apis/tiktok/users/region/get/) | `tiktok.users.region.get` | $0.0025 |
| [TikTok 话题榜历史快照](https://dataxapi.com/zh/apis/tiktok/trends/history/list/) | `tiktok.trends.history.list` | $0.0020 |

[TikTok 的全部价格和扣费规则 →](https://dataxapi.com/zh/pricing/tiktok/) · [TikTok API](https://dataxapi.com/zh/apis/tiktok/) · [MCP 服务](https://dataxapi.com/zh/mcp/)

## 常见问题

### 在 AI 里问 TikTok 要花多少钱？

找接口、看参数、接着读已有结果都免费。一次调用 $0.0010 起，TikTok 的每个接口各有标价。失败的调用不收费。

### 需要 TikTok 账号吗？

不需要。不用登录 TikTok，也不用交 Cookie：AI 只用你的 DataXAPI Key。

### 哪些 AI 客户端能用？

支持 MCP 的都能用。贴上那段提示词，Claude Code、Cursor、Codex 会自己接好；提示词里有你的 Key，只发给你自己的 AI。网页版的连接器在浏览器里授权，其他客户端手动填服务地址和 Key。

### 有了 MCP 还要装技能包吗？

二选一就够。MCP 给 AI 工具；技能包告诉会读技能的 agent 该用哪个接口、花多少钱，在它调用之前。

### AI 会不会花超？

每把 Key 可以设每天或每月的预算，每次调用可以带 `max_price`。余额用完调用就停，不会赊账。

## 其他平台也能这样接进 AI

[抖音](https://dataxapi.com/zh/mcp/douyin/) · [B站](https://dataxapi.com/zh/mcp/bilibili/) · [快手](https://dataxapi.com/zh/mcp/kuaishou/) · [Telegram](https://dataxapi.com/zh/mcp/telegram/) · [X（推特）](https://dataxapi.com/zh/mcp/x/) · [Facebook](https://dataxapi.com/zh/mcp/facebook/) · [Google 广告](https://dataxapi.com/zh/mcp/google/) · [LinkedIn](https://dataxapi.com/zh/mcp/linkedin/) · [Meta 广告库](https://dataxapi.com/zh/mcp/meta/) · [Threads](https://dataxapi.com/zh/mcp/threads/) · [Instagram](https://dataxapi.com/zh/mcp/instagram/) · [微博](https://dataxapi.com/zh/mcp/weibo/) · [小红书](https://dataxapi.com/zh/mcp/xiaohongshu/) · [YouTube](https://dataxapi.com/zh/mcp/youtube/) · [微信视频号](https://dataxapi.com/zh/mcp/wechat_channels/) · [微信搜一搜](https://dataxapi.com/zh/mcp/wechat/) · [微信公众号](https://dataxapi.com/zh/mcp/wechat_mp/) · [Reddit](https://dataxapi.com/zh/mcp/reddit/) · [知乎](https://dataxapi.com/zh/mcp/zhihu/) · [Pinterest](https://dataxapi.com/zh/mcp/pinterest/) · [拼多多](https://dataxapi.com/zh/mcp/pinduoduo/)

---

按目录修订号 25282316053e765a、价目版本 196生成。 [网页版](https://dataxapi.com/zh/mcp/tiktok/)
