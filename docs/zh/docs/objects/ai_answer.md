# AI answer and sources（AI 回答与来源）对象

29 个平台的 52 个接口都返回 AI answer and sources（AI 回答与来源）对象，169 个字段名完全一样，给一个平台写的代码不用改就能读其他平台。每次调用 $0.00156 起。它是预览结构，之后可能调整。

给机器读：[ai_answer schema](https://dataxapi.com/openapi.json#/components/schemas/ai_answer)、[openapi.json](https://dataxapi.com/openapi.json)、[对象表（JSON）](https://api.dataxapi.com/v1/catalog/objects)、[llms.txt](https://dataxapi.com/zh/llms.txt)

## 字段

平台给不了的字段不会出现在这条数据里，而是写在 `meta.unavailable` 里。不会用猜的数或 0 顶上。

| 字段 | 类型 | 起始档位 | 说明 |
| --- | --- | --- | --- |
| `prompt` | 文本 | `compact` | 原问题 |
| `status` | 文本 | `compact` | answered 有回答，no_answer 没触发回答，refused 明确拒答：`answered`、`no_answer`、`refused` |
| `text` | 文本 | `compact` | 回答正文，无正文时为 null |
| `search_queries` | 文本列表 | `compact` | 检索词，按原顺序返回，未提供时为 null |
| `sources` | 对象列表 | `compact` | 来源，未提供时为 null，明确没有时为空数组 |
| `sources[].url` | 链接 | `compact` | 来源链接 |
| `sources[].title` | 文本 | `compact` | 来源标题 |
| `sources[].usage` | 文本 | `compact` | cited 用进回答，found 只搜到，unknown 无法区分：`cited`、`found`、`unknown` |
| `sources[].position` | 整数 | `standard` | 显示顺序 |
| `sources[].domain` | 文本 | `standard` | 域名 |
| `sources[].snippet` | 文本 | `standard` | 来源摘要 |
| `sources[].site_name` | 文本 | `standard` | 站名 |
| `sources[].platform` | 文本 | `standard` | 平台 |
| `sources[].author` | 文本 | `standard` | 作者 |
| `sources[].published_at` | 文本 | `standard` | 发布时间原文 |
| `sources[].quotes` | 文本列表 | `standard` | 引用原句 |
| `sources[].anchors` | 对象列表 | `standard` | 引用标记 |
| `sources[].anchors[].text` | 文本 | `standard` | 标记原文 |
| `sources[].anchors[].offset` | 整数 | `standard` | 字符位置 |
| `actual` | 对象 | `compact` | 实际地区，无法确认的字段为 null |
| `actual.country` | 文本 | `compact` | 国家码 |
| `actual.region` | 文本 | `compact` | 省或城市 |
| `follow_ups` | 文本列表 | `standard` | 推荐追问 |
| `reasoning` | 文本 | `standard` | 公开展示的推理过程 |
| `search_steps` | 对象列表 | `standard` | 检索步骤 |
| `search_steps[].queries` | 文本列表 | `standard` | 检索词 |
| `search_steps[].results` | 对象列表 | `standard` | 检索结果 |
| `search_steps[].results[].url` | 链接 | `standard` | 链接 |
| `search_steps[].results[].title` | 文本 | `standard` | 标题 |
| `products` | 对象列表 | `standard` | 推荐商品 |
| `products[].position` | 整数 | `standard` | 显示顺序 |
| `products[].markdown_offsets` | 整数列表 | `standard` | 在 Markdown 中的位置 |
| `products[].title` | 文本 | `standard` | 标题 |
| `products[].url` | 链接 | `standard` | 链接 |
| `products[].product_id` | 文本 | `standard` | 商品编号 |
| `products[].price` | 数字 | `standard` | 价格 |
| `products[].price_text` | 文本 | `standard` | 原始价格文字 |
| `products[].currency` | 文本 | `standard` | 币种 |
| `products[].seller` | 文本 | `standard` | 卖家 |
| `products[].platform` | 文本 | `standard` | 平台 |
| `products[].image_url` | 链接 | `standard` | 图片链接 |
| `products[].review_count` | 整数 | `standard` | 评价数 |
| `products[].label` | 文本 | `standard` | 标签 |
| `products[].original_price` | 数字 | `standard` | 原价 |
| `products[].rating` | 数字 | `standard` | 评分 |
| `products[].sku_id` | 文本 | `standard` | 规格编号 |
| `products[].brand` | 文本 | `standard` | 品牌 |
| `products[].promotion_tags` | 文本列表 | `standard` | 促销 |
| `products[].service_tags` | 文本列表 | `standard` | 服务 |
| `products[].availability` | 文本 | `standard` | 供货情况 |
| `products[].delivery` | 文本 | `standard` | 配送 |
| `products[].discount` | 文本 | `standard` | 折扣 |
| `products[].sponsored` | 是否 | `standard` | 是否推广 |
| `products[].offers` | 对象列表 | `standard` | 不同卖家的报价 |
| `products[].offers[].seller` | 文本 | `standard` | 卖家 |
| `products[].offers[].price` | 数字 | `standard` | 价格 |
| `products[].offers[].currency` | 文本 | `standard` | 币种 |
| `products[].offers[].price_text` | 文本 | `standard` | 原始价格文字 |
| `products[].offers[].url` | 链接 | `standard` | 链接 |
| `products[].offers[].label` | 文本 | `standard` | 标签 |
| `products[].offers[].available` | 是否 | `standard` | 是否有货 |
| `videos` | 对象列表 | `standard` | 视频 |
| `videos[].position` | 整数 | `standard` | 显示顺序 |
| `videos[].markdown_offsets` | 整数列表 | `standard` | 在 Markdown 中的位置 |
| `videos[].title` | 文本 | `standard` | 标题 |
| `videos[].url` | 链接 | `standard` | 链接 |
| `videos[].platform` | 文本 | `standard` | 平台 |
| `videos[].author` | 文本 | `standard` | 作者 |
| `videos[].published_at` | 文本 | `standard` | 发布时间原文 |
| `videos[].video_id` | 文本 | `standard` | 视频编号 |
| `videos[].duration_seconds` | 整数 | `standard` | 时长（秒） |
| `videos[].views` | 整数 | `standard` | 播放量 |
| `images` | 对象列表 | `standard` | 图片 |
| `images[].position` | 整数 | `standard` | 显示顺序 |
| `images[].markdown_offsets` | 整数列表 | `standard` | 在 Markdown 中的位置 |
| `images[].image_url` | 链接 | `standard` | 图片链接 |
| `images[].page_url` | 链接 | `standard` | 所在页面 |
| `images[].title` | 文本 | `standard` | 标题 |
| `images[].site_name` | 文本 | `standard` | 站名 |
| `images[].width` | 整数 | `standard` | 宽度 |
| `images[].height` | 整数 | `standard` | 高度 |
| `places` | 对象列表 | `standard` | 门店和地点 |
| `places[].position` | 整数 | `standard` | 显示顺序 |
| `places[].name` | 文本 | `standard` | 店名 |
| `places[].category` | 文本 | `standard` | 类别 |
| `places[].address` | 文本 | `standard` | 地址 |
| `places[].phone` | 文本 | `standard` | 公开营业电话 |
| `places[].rating` | 数字 | `standard` | 评分 |
| `places[].review_count` | 整数 | `standard` | 评价数 |
| `places[].price_text` | 文本 | `standard` | 原始价格文字 |
| `places[].open_status` | 文本 | `standard` | 营业状态 |
| `places[].description` | 文本 | `standard` | 简介 |
| `places[].website` | 链接 | `standard` | 官网 |
| `places[].url` | 链接 | `standard` | 链接 |
| `places[].latitude` | 数字 | `standard` | 纬度 |
| `places[].longitude` | 数字 | `standard` | 经度 |
| `places[].image_url` | 链接 | `standard` | 图片链接 |
| `live_rooms` | 对象列表 | `standard` | 直播间 |
| `live_rooms[].position` | 整数 | `standard` | 显示顺序 |
| `live_rooms[].platform` | 文本 | `standard` | 平台 |
| `live_rooms[].room_id` | 文本 | `standard` | 直播间编号 |
| `live_rooms[].title` | 文本 | `standard` | 标题 |
| `live_rooms[].account` | 文本 | `standard` | 主播账号 |
| `live_rooms[].status` | 文本 | `standard` | 直播状态 |
| `live_rooms[].products` | 对象列表 | `standard` | 直播商品 |
| `live_rooms[].products[].product_id` | 文本 | `standard` | 商品编号 |
| `live_rooms[].products[].title` | 文本 | `standard` | 标题 |
| `live_rooms[].products[].sales_text` | 文本 | `standard` | 销量原文 |
| `local_deals` | 对象列表 | `standard` | 到店团购 |
| `local_deals[].position` | 整数 | `standard` | 显示顺序 |
| `local_deals[].markdown_offsets` | 整数列表 | `standard` | 在 Markdown 中的位置 |
| `local_deals[].store_name` | 文本 | `standard` | 店名 |
| `local_deals[].store_id` | 文本 | `standard` | 门店编号 |
| `local_deals[].image_url` | 链接 | `standard` | 图片链接 |
| `local_deals[].price_text` | 文本 | `standard` | 原始价格文字 |
| `local_deals[].price_per_person` | 数字 | `standard` | 人均价格 |
| `local_deals[].currency` | 文本 | `standard` | 币种 |
| `local_deals[].review_count` | 整数 | `standard` | 评价数 |
| `local_deals[].platform` | 文本 | `standard` | 平台 |
| `local_deals[].package_count` | 整数 | `standard` | 套餐数 |
| `local_deals[].packages` | 对象列表 | `standard` | 套餐 |
| `local_deals[].packages[].product_id` | 文本 | `standard` | 商品编号 |
| `local_deals[].packages[].title` | 文本 | `standard` | 标题 |
| `local_deals[].packages[].price_text` | 文本 | `standard` | 原始价格文字 |
| `ads` | 对象列表 | `standard` | 广告和咨询卡 |
| `ads[].position` | 整数 | `standard` | 显示顺序 |
| `ads[].markdown_offsets` | 整数列表 | `standard` | 在 Markdown 中的位置 |
| `ads[].title` | 文本 | `standard` | 标题 |
| `ads[].url` | 链接 | `standard` | 链接 |
| `ads[].advertiser` | 文本 | `standard` | 广告主 |
| `ads[].text` | 文本 | `standard` | 正文 |
| `ads[].block` | 文本 | `standard` | 所在区域 |
| `ads[].sitelinks` | 文本列表 | `standard` | 子链接 |
| `ads[].badges` | 文本列表 | `standard` | 标记 |
| `entities` | 对象列表 | `standard` | 提及的实体 |
| `entities[].name` | 文本 | `standard` | 名称 |
| `entities[].type` | 文本 | `standard` | 类型 |
| `search_page` | 对象 | `full` | 同时展示的搜索结果页 |
| `search_page.results` | 对象列表 | `compact` | 自然结果 |
| `search_page.results[].position` | 整数 | `compact` | 位置 |
| `search_page.results[].title` | 文本 | `compact` | 标题 |
| `search_page.results[].url` | 链接 | `compact` | 链接 |
| `search_page.results[].domain` | 文本 | `compact` | 域名 |
| `search_page.results[].snippet` | 文本 | `compact` | 摘要 |
| `search_page.results[].published_at` | 文本 | `compact` | 日期 |
| `search_page.features` | 对象列表 | `compact` | 搜索引擎自带板块 |
| `search_page.features[].type` | 文本 | `compact` | 板块类型 |
| `search_page.features[].title` | 文本 | `compact` | 标题 |
| `search_page.features[].url` | 链接 | `compact` | 链接 |
| `search_page.ads` | 对象列表 | `compact` | 广告 |
| `search_page.ads[].position` | 整数 | `compact` | 位置 |
| `search_page.ads[].title` | 文本 | `compact` | 标题 |
| `search_page.ads[].url` | 链接 | `compact` | 链接 |
| `search_page.ads[].advertiser` | 文本 | `compact` | 广告主 |
| `search_page.ads[].text` | 文本 | `compact` | 正文 |
| `search_page.ads[].block` | 文本 | `compact` | 所在区域 |
| `search_page.ads[].sitelinks` | 文本列表 | `compact` | 子链接 |
| `search_page.ads[].badges` | 文本列表 | `compact` | 标记 |
| `search_page.related_searches` | 文本列表 | `compact` | 相关搜索 |
| `search_page.people_also_ask` | 文本列表 | `compact` | 相关问题 |
| `search_page.videos` | 对象列表 | `compact` | 视频 |
| `search_page.videos[].position` | 整数 | `compact` | 位置 |
| `search_page.videos[].title` | 文本 | `compact` | 标题 |
| `search_page.videos[].url` | 链接 | `compact` | 链接 |
| `search_page.videos[].platform` | 文本 | `compact` | 平台 |
| `search_page.videos[].author` | 文本 | `compact` | 作者 |
| `search_page.videos[].published_at` | 文本 | `compact` | 日期 |
| `search_page.videos[].duration_seconds` | 整数 | `compact` | 时长（秒） |
| `search_page.products` | 对象列表 | `compact` | 商品 |
| `search_page.products[].position` | 整数 | `compact` | 位置 |
| `search_page.products[].title` | 文本 | `compact` | 标题 |
| `search_page.products[].url` | 链接 | `compact` | 链接 |
| `search_page.products[].product_id` | 文本 | `compact` | 商品编号 |
| `search_page.products[].price` | 数字 | `compact` | 价格 |
| `search_page.products[].price_text` | 文本 | `compact` | 原始价格文字 |
| `search_page.products[].original_price` | 数字 | `compact` | 原价 |
| `search_page.products[].currency` | 文本 | `compact` | 币种 |
| `search_page.products[].seller` | 文本 | `compact` | 卖家 |
| `search_page.products[].brand` | 文本 | `compact` | 品牌 |
| `search_page.products[].image_url` | 链接 | `compact` | 图片 |
| `search_page.products[].review_count` | 整数 | `compact` | 评价数 |
| `search_page.products[].rating` | 数字 | `compact` | 评分 |
| `search_page.products[].sponsored` | 是否 | `compact` | 是否推广位 |
| `search_page.ai_summary` | 对象 | `compact` | AI 摘要 |
| `search_page.ai_summary.text` | 文本 | `compact` | 正文 |
| `search_page.ai_summary.citations` | 对象列表 | `compact` | 来源 |
| `search_page.ai_summary.citations[].title` | 文本 | `compact` | 标题 |
| `search_page.ai_summary.citations[].url` | 链接 | `compact` | 链接 |
| `search_page.ai_summary.citations[].usage` | 文本 | `compact` | 用途 |
| `thinking` | 是否 | `compact` | 实际是否深度思考，无法确认时为 null |
| `share_url` | 链接 | `standard` | 平台官方分享链接，拿到才给 |
| `screenshot` | 对象 | `standard` | 整屏截图，保存 7 天 |
| `screenshot.url` | 链接 | `standard` | 下载链接 |
| `screenshot.expires_at` | 时间 | `standard` | 失效时间 |

## 哪些平台给不了哪些字段

一个平台的所有接口都给不了某个字段时，它才列在那个字段后面。

| 字段 | 给不了的平台 |
| --- | --- |
| `follow_ups` | ChatGPT、DeepSeek、千问、百度、Copilot、Claude、Meta AI、必应、Naver、智谱、秘塔、蚂蚁阿福、小红书、Kimi、讯飞星火、必应国内版、微博 |
| `reasoning` | ChatGPT、Gemini、Perplexity、Google 搜索、千问、文心、豆包、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、必应国内版、微博、知乎、微信搜一搜 |
| `search_steps[].queries` | ChatGPT、Gemini、Perplexity、Google 搜索、千问、文心、豆包、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、必应国内版、微博、知乎、微信搜一搜 |
| `search_steps[].results[].url` | ChatGPT、Gemini、Perplexity、Google 搜索、千问、文心、豆包、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、必应国内版、微博、知乎、微信搜一搜 |
| `search_steps[].results[].title` | ChatGPT、Gemini、Perplexity、Google 搜索、千问、文心、豆包、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、必应国内版、微博、知乎、微信搜一搜 |
| `products[].position` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].markdown_offsets` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].title` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].url` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].product_id` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].price` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].price_text` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].currency` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].seller` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].platform` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].image_url` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].review_count` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].label` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].original_price` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].rating` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].sku_id` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].brand` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].promotion_tags` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].service_tags` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].availability` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].delivery` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].discount` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].sponsored` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].offers[].seller` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].offers[].price` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].offers[].currency` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].offers[].price_text` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].offers[].url` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].offers[].label` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `products[].offers[].available` | Gemini、Perplexity、DeepSeek、百度、Copilot、Claude、必应、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `videos[].position` | ChatGPT、Perplexity、Google 搜索、DeepSeek、百度、Copilot、Claude、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、小红书、Grok、Kimi、讯飞星火、必应国内版、知乎、微信搜一搜 |
| `videos[].markdown_offsets` | ChatGPT、Perplexity、Google 搜索、DeepSeek、百度、Copilot、Claude、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、小红书、Grok、Kimi、讯飞星火、必应国内版、知乎、微信搜一搜 |
| `videos[].title` | ChatGPT、Perplexity、Google 搜索、DeepSeek、百度、Copilot、Claude、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、小红书、Grok、Kimi、讯飞星火、必应国内版、知乎、微信搜一搜 |
| `videos[].url` | ChatGPT、Perplexity、Google 搜索、DeepSeek、百度、Copilot、Claude、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、小红书、Grok、Kimi、讯飞星火、必应国内版、知乎、微信搜一搜 |
| `videos[].platform` | ChatGPT、Perplexity、Google 搜索、DeepSeek、百度、Copilot、Claude、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、小红书、Grok、Kimi、讯飞星火、必应国内版、知乎、微信搜一搜 |
| `videos[].author` | ChatGPT、Perplexity、Google 搜索、DeepSeek、百度、Copilot、Claude、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、小红书、Grok、Kimi、讯飞星火、必应国内版、知乎、微信搜一搜 |
| `videos[].published_at` | ChatGPT、Perplexity、Google 搜索、DeepSeek、百度、Copilot、Claude、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、小红书、Grok、Kimi、讯飞星火、必应国内版、知乎、微信搜一搜 |
| `videos[].video_id` | ChatGPT、Perplexity、Google 搜索、DeepSeek、百度、Copilot、Claude、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、小红书、Grok、Kimi、讯飞星火、必应国内版、知乎、微信搜一搜 |
| `videos[].duration_seconds` | ChatGPT、Perplexity、Google 搜索、DeepSeek、百度、Copilot、Claude、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、小红书、Grok、Kimi、讯飞星火、必应国内版、知乎、微信搜一搜 |
| `videos[].views` | ChatGPT、Perplexity、Google 搜索、DeepSeek、百度、Copilot、Claude、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、小红书、Grok、Kimi、讯飞星火、必应国内版、知乎、微信搜一搜 |
| `images[].position` | Gemini、Perplexity、Google 搜索、DeepSeek、豆包、百度、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、抖音、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `images[].markdown_offsets` | Gemini、Perplexity、Google 搜索、DeepSeek、豆包、百度、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、抖音、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `images[].image_url` | Gemini、Perplexity、Google 搜索、DeepSeek、豆包、百度、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、抖音、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `images[].page_url` | Gemini、Perplexity、Google 搜索、DeepSeek、豆包、百度、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、抖音、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `images[].title` | Gemini、Perplexity、Google 搜索、DeepSeek、豆包、百度、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、抖音、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `images[].site_name` | Gemini、Perplexity、Google 搜索、DeepSeek、豆包、百度、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、抖音、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `images[].width` | Gemini、Perplexity、Google 搜索、DeepSeek、豆包、百度、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、抖音、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `images[].height` | Gemini、Perplexity、Google 搜索、DeepSeek、豆包、百度、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、抖音、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].position` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].name` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].category` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].address` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].phone` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].rating` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].review_count` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].price_text` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].open_status` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].description` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].website` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].url` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].latitude` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].longitude` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `places[].image_url` | Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `live_rooms[].position` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `live_rooms[].platform` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `live_rooms[].room_id` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `live_rooms[].title` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `live_rooms[].account` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `live_rooms[].status` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `live_rooms[].products[].product_id` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `live_rooms[].products[].title` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `live_rooms[].products[].sales_text` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `local_deals[].position` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `local_deals[].markdown_offsets` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `local_deals[].store_name` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `local_deals[].store_id` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `local_deals[].image_url` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `local_deals[].price_text` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `local_deals[].price_per_person` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `local_deals[].currency` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `local_deals[].review_count` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `local_deals[].platform` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `local_deals[].package_count` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `local_deals[].packages[].product_id` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `local_deals[].packages[].title` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `local_deals[].packages[].price_text` | ChatGPT、Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `ads[].position` | Gemini、Perplexity、Google 搜索、DeepSeek、千问、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `ads[].markdown_offsets` | Gemini、Perplexity、Google 搜索、DeepSeek、千问、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `ads[].title` | Gemini、Perplexity、Google 搜索、DeepSeek、千问、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `ads[].url` | Gemini、Perplexity、Google 搜索、DeepSeek、千问、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `ads[].advertiser` | Gemini、Perplexity、Google 搜索、DeepSeek、千问、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `ads[].text` | Gemini、Perplexity、Google 搜索、DeepSeek、千问、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `ads[].block` | Gemini、Perplexity、Google 搜索、DeepSeek、千问、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `ads[].sitelinks` | Gemini、Perplexity、Google 搜索、DeepSeek、千问、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `ads[].badges` | Gemini、Perplexity、Google 搜索、DeepSeek、千问、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `entities[].name` | Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、豆包、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `entities[].type` | Gemini、Perplexity、Google 搜索、DeepSeek、千问、文心、豆包、百度、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.results[].position` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.results[].title` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.results[].url` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.results[].domain` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.results[].snippet` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.results[].published_at` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.features[].type` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.features[].title` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.features[].url` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.ads[].position` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.ads[].title` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.ads[].url` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.ads[].advertiser` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.ads[].text` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.ads[].block` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.ads[].sitelinks` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.ads[].badges` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.related_searches` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.people_also_ask` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.videos[].position` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.videos[].title` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.videos[].url` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.videos[].platform` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.videos[].author` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.videos[].published_at` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.videos[].duration_seconds` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.products[].position` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.products[].title` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.products[].url` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.products[].product_id` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.products[].price` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.products[].price_text` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.products[].original_price` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.products[].currency` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.products[].seller` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.products[].brand` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.products[].image_url` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.products[].review_count` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.products[].rating` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.products[].sponsored` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.ai_summary.text` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.ai_summary.citations[].title` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.ai_summary.citations[].url` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `search_page.ai_summary.citations[].usage` | ChatGPT、Gemini、Perplexity、DeepSeek、千问、文心、豆包、Copilot、Claude、元宝、Meta AI、必应、Naver、亚马逊、智谱、秘塔、蚂蚁阿福、夸克、抖音、小红书、Grok、Kimi、讯飞星火、必应国内版、微博、知乎、微信搜一搜 |
| `share_url` | ChatGPT、Gemini、Perplexity、Google 搜索、千问、百度、Copilot、Claude、Meta AI、必应、Naver、亚马逊、Grok、必应国内版、微博、知乎、微信搜一搜 |
| `screenshot.url` | 百度、Copilot、Claude、Naver、亚马逊、智谱、秘塔、讯飞星火、知乎 |
| `screenshot.expires_at` | 百度、Copilot、Claude、Naver、亚马逊、智谱、秘塔、讯飞星火、知乎 |

同一个平台上，可能一个接口给不了、另一个接口能给：每个接口的页面列着它给不了的字段，每次返回也都写在 `meta.unavailable` 里。

## 返回 AI answer and sources（AI 回答与来源）的接口

### ChatGPT

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [ChatGPT 网页版回答与引用](https://dataxapi.com/zh/apis/chatgpt/answers/get.md) | `POST /v1/chatgpt/answers/get` | AI 回答与来源 | $0.00216 / 次 |
| [ChatGPT 手机网页版回答（完整档）](https://dataxapi.com/zh/apis/chatgpt/full/answers/get.md) | `POST /v1/chatgpt/full/answers/get` | AI 回答与来源 | $0.0027 / 次 |

### Gemini

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Gemini 网页版回答与引用](https://dataxapi.com/zh/apis/gemini/answers/get.md) | `POST /v1/gemini/answers/get` | AI 回答与来源 | $0.0027 / 次 |

### Perplexity

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Perplexity 网页版回答与引用](https://dataxapi.com/zh/apis/perplexity/answers/get.md) | `POST /v1/perplexity/answers/get` | AI 回答与来源 | $0.00384 / 次 |
| [Perplexity Sonar 接口回答](https://dataxapi.com/zh/apis/perplexity/api/answers/get.md) | `POST /v1/perplexity/api/answers/get` | AI 回答与来源 | $0.01104 / 次 |

### Google 搜索

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Google AI 概览（AI Overviews）](https://dataxapi.com/zh/apis/google_search/ai_overviews/get.md) | `POST /v1/google_search/ai_overviews/get` | AI 回答与来源 | $0.00192 / 次 |
| [Google AI 模式回答（AI Mode）](https://dataxapi.com/zh/apis/google_search/ai_mode/get.md) | `POST /v1/google_search/ai_mode/get` | AI 回答与来源 | $0.00372 / 次 |
| [Google AI 概览（完整档）](https://dataxapi.com/zh/apis/google_search/full/ai_overviews/get.md) | `POST /v1/google_search/full/ai_overviews/get` | AI 回答与来源 | $0.00564 / 次 |

### DeepSeek

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [DeepSeek 联网回答（官方接口）](https://dataxapi.com/zh/apis/deepseek/answers/get.md) | `POST /v1/deepseek/answers/get` | AI 回答与来源 | $0.00768 / 次 |
| [DeepSeek App 回答与引用](https://dataxapi.com/zh/apis/deepseek/app/answers/get.md) | `POST /v1/deepseek/app/answers/get` | AI 回答与来源 | $0.02652 / 次 |
| [DeepSeek 网页版回答与引用](https://dataxapi.com/zh/apis/deepseek/web/answers/get.md) | `POST /v1/deepseek/web/answers/get` | AI 回答与来源 | $0.02292 / 次 |

### 千问

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [千问网页版回答与引用](https://dataxapi.com/zh/apis/qwen/answers/get.md) | `POST /v1/qwen/answers/get` | AI 回答与来源 | $0.0075 / 次 |
| [千问 App 回答与引用](https://dataxapi.com/zh/apis/qwen/app/answers/get.md) | `POST /v1/qwen/app/answers/get` | AI 回答与来源 | $0.02292 / 次 |
| [千问网页版回答与截图](https://dataxapi.com/zh/apis/qwen/web/answers/get.md) | `POST /v1/qwen/web/answers/get` | AI 回答与来源 | $0.02292 / 次 |

### 文心

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [文心网页版回答与引用](https://dataxapi.com/zh/apis/ernie/answers/get.md) | `POST /v1/ernie/answers/get` | AI 回答与来源 | $0.00252 / 次 |
| [文心 App 回答与引用](https://dataxapi.com/zh/apis/ernie/app/answers/get.md) | `POST /v1/ernie/app/answers/get` | AI 回答与来源 | $0.02652 / 次 |
| [文心网页版回答（完整档）](https://dataxapi.com/zh/apis/ernie/full/answers/get.md) | `POST /v1/ernie/full/answers/get` | AI 回答与来源 | $0.0075 / 次 |
| [文心网页版回答与截图](https://dataxapi.com/zh/apis/ernie/web/answers/get.md) | `POST /v1/ernie/web/answers/get` | AI 回答与来源 | $0.02292 / 次 |

### 豆包

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [豆包网页版回答（未登录）](https://dataxapi.com/zh/apis/doubao/answers/get.md) | `POST /v1/doubao/answers/get` | AI 回答与来源 | $0.0075 / 次 |
| [豆包网页版回答与引用](https://dataxapi.com/zh/apis/doubao/web/answers/get.md) | `POST /v1/doubao/web/answers/get` | AI 回答与来源 | $0.02292 / 次 |
| [豆包 App 回答与引用](https://dataxapi.com/zh/apis/doubao/app/answers/get.md) | `POST /v1/doubao/app/answers/get` | AI 回答与来源 | $0.02292 / 次 |

### 百度

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [百度 AI 搜索回答](https://dataxapi.com/zh/apis/baidu/answers/get.md) | `POST /v1/baidu/answers/get` | AI 回答与来源 | $0.0075 / 次 |

### Copilot

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微软 Copilot 回答与引用](https://dataxapi.com/zh/apis/copilot/answers/get.md) | `POST /v1/copilot/answers/get` | AI 回答与来源 | $0.00498 / 次 |

### Claude

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Claude 联网回答](https://dataxapi.com/zh/apis/claude/answers/get.md) | `POST /v1/claude/answers/get` | AI 回答与来源 | $0.02268 / 次 |
| [Claude 网页版回答与来源](https://dataxapi.com/zh/apis/claude/web/answers/get.md) | `POST /v1/claude/web/answers/get` | AI 回答与来源 | $0.00936 / 次 |

### 元宝

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [元宝网页版回答与引用](https://dataxapi.com/zh/apis/yuanbao/answers/get.md) | `POST /v1/yuanbao/answers/get` | AI 回答与来源 | $0.02292 / 次 |
| [元宝 App 回答与引用](https://dataxapi.com/zh/apis/yuanbao/app/answers/get.md) | `POST /v1/yuanbao/app/answers/get` | AI 回答与来源 | $0.02292 / 次 |

### Meta AI

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Meta AI 回答与引用](https://dataxapi.com/zh/apis/meta_ai/answers/get.md) | `POST /v1/meta_ai/answers/get` | AI 回答与来源 | $0.0045 / 次 |
| [Meta AI 网页版回答（完整档）](https://dataxapi.com/zh/apis/meta_ai/full/answers/get.md) | `POST /v1/meta_ai/full/answers/get` | AI 回答与来源 | $0.0045 / 次 |

### 必应

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [必应 Copilot 搜索回答](https://dataxapi.com/zh/apis/bing/copilot_search/get.md) | `POST /v1/bing/copilot_search/get` | AI 回答与来源 | $0.00156 / 次 |
| [必应 Copilot 搜索回答（完整档）](https://dataxapi.com/zh/apis/bing/full/copilot_search/get.md) | `POST /v1/bing/full/copilot_search/get` | AI 回答与来源 | $0.00564 / 次 |

### Naver

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Naver AI 简报](https://dataxapi.com/zh/apis/naver/ai_briefing/get.md) | `POST /v1/naver/ai_briefing/get` | AI 回答与来源 | $0.00252 / 次 |
| [Naver AI Tab 回答](https://dataxapi.com/zh/apis/naver/ai_tab/get.md) | `POST /v1/naver/ai_tab/get` | AI 回答与来源 | $0.00252 / 次 |
| [Naver AI 简报（完整档）](https://dataxapi.com/zh/apis/naver/full/ai_briefing/get.md) | `POST /v1/naver/full/ai_briefing/get` | AI 回答与来源 | $0.00564 / 次 |
| [Naver AI Tab 回答（完整档）](https://dataxapi.com/zh/apis/naver/full/ai_tab/get.md) | `POST /v1/naver/full/ai_tab/get` | AI 回答与来源 | $0.00564 / 次 |

### 亚马逊

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [亚马逊 AI 购物助手回答](https://dataxapi.com/zh/apis/amazon/assistant/get.md) | `POST /v1/amazon/assistant/get` | AI 回答与来源 | $0.01356 / 次 |

### 智谱

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [智谱清言回答与引用](https://dataxapi.com/zh/apis/zhipu/answers/get.md) | `POST /v1/zhipu/answers/get` | AI 回答与来源 | $0.07608 / 次 |

### 秘塔

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [秘塔 AI 搜索回答](https://dataxapi.com/zh/apis/metaso/answers/get.md) | `POST /v1/metaso/answers/get` | AI 回答与来源 | $0.07608 / 次 |

### 蚂蚁阿福

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [蚂蚁阿福回答与引用](https://dataxapi.com/zh/apis/afu/answers/get.md) | `POST /v1/afu/answers/get` | AI 回答与来源 | $0.02652 / 次 |

### 夸克

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [夸克 AI 搜索回答](https://dataxapi.com/zh/apis/quark/search/get.md) | `POST /v1/quark/search/get` | AI 回答与来源 | $0.02292 / 次 |
| [夸克对话回答](https://dataxapi.com/zh/apis/quark/chat/get.md) | `POST /v1/quark/chat/get` | AI 回答与来源 | $0.02292 / 次 |

### 抖音

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [抖音 AI 搜索回答](https://dataxapi.com/zh/apis/douyin/ai_search/get.md) | `POST /v1/douyin/ai_search/get` | AI 回答与来源 | $0.03036 / 次 |

### 小红书

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [小红书点点网页版回答](https://dataxapi.com/zh/apis/xiaohongshu/diandian/get.md) | `POST /v1/xiaohongshu/diandian/get` | AI 回答与来源 | $0.12684 / 次 |
| [小红书点点 App 回答](https://dataxapi.com/zh/apis/xiaohongshu/app/diandian/get.md) | `POST /v1/xiaohongshu/app/diandian/get` | AI 回答与来源 | $0.25356 / 次 |
| [小红书点点网页版回答与截图](https://dataxapi.com/zh/apis/xiaohongshu/web/diandian/get.md) | `POST /v1/xiaohongshu/web/diandian/get` | AI 回答与来源 | $0.25356 / 次 |

### Grok

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Grok 网页版回答与来源](https://dataxapi.com/zh/apis/grok/answers/get.md) | `POST /v1/grok/answers/get` | AI 回答与来源 | $0.00522 / 次 |

### Kimi

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [Kimi App 回答与引用](https://dataxapi.com/zh/apis/kimi/app/answers/get.md) | `POST /v1/kimi/app/answers/get` | AI 回答与来源 | $0.02292 / 次 |

### 讯飞星火

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [讯飞星火网页版回答与来源](https://dataxapi.com/zh/apis/spark/answers/get.md) | `POST /v1/spark/answers/get` | AI 回答与来源 | $0.07608 / 次 |

### 必应国内版

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [必应国内版 AI 搜索回答](https://dataxapi.com/zh/apis/bing_cn/ai_search/get.md) | `POST /v1/bing_cn/ai_search/get` | AI 回答与来源 | $0.02292 / 次 |

### 微博

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微博智搜回答与视频](https://dataxapi.com/zh/apis/weibo/ai_search/get.md) | `POST /v1/weibo/ai_search/get` | AI 回答与来源 | $0.02292 / 次 |

### 知乎

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [知乎直答回答与引文](https://dataxapi.com/zh/apis/zhihu/zhida/get.md) | `POST /v1/zhihu/zhida/get` | AI 回答与来源 | $0.00918 / 次 |

### 微信搜一搜

| 接口 | 路径 | 返回 | 价格 |
| --- | --- | --- | --- |
| [微信搜一搜 AI 回答（测试中）](https://dataxapi.com/zh/apis/wechat/ai_search/get.md) | `POST /v1/wechat/ai_search/get` | AI 回答与来源 | $0.25356 / 次 |

## 示例

`chatgpt.answers.get` 返回的一条，录制于 2026-12-22 12:00 UTC。名字、正文和编号是示例，链接也是；数字是原样。

```jsonc
{
  "prompt": "Which running shoes are best for flat feet?",
  "status": "answered",
  "text": "Two names come up most often. Pinebridge is the easy first choice; Sailpage does more and costs more. If you are unsure, start from the one thing you care about most. See https://guide.example.org/ and https://reviews.example.org/.",
  "search_queries": ["buying guide 2026"],
  "sources": [
    {
      "url": "https://guide.example.org/",
      "title": "Pinebridge buying guide",
      "usage": "cited",
      "position": 1,
      "domain": "guide.example.org",
      "snippet": "The usual choices side by side, compared on price and on how they are to use.",
      "site_name": "Pinebridge buying guide",
      "platform": null,
      "author": null,
      "published_at": "2026-06-12",
      "quotes": null,
      "anchors": null
    },
    {
      "url": "https://reviews.example.org/",
      "title": "Sailpage side-by-side review",
      "usage": "cited",
      "position": 2,
      "domain": "reviews.example.org",
      "snippet": "The usual choices side by side, compared on price and on how they are to use.",
      "site_name": "Sailpage side-by-side review",
      "platform": null,
      "author": null,
      "published_at": "2026-06-12",
      "quotes": null,
      "anchors": null
    },
    // … 另有 10 条
  ],
  "actual": { "country": null, "region": null },
  "products": [
    {
      "position": 1,
      "markdown_offsets": null,
      "title": "Pinebridge One",
      "url": null,
      "product_id": null,
      "price": null,
      "price_text": null,
      "currency": null,
      "seller": null,
      "platform": null,
      "image_url": "https://guide.example.org/",
      "review_count": null,
      "label": "Best to start with",
      "original_price": null,
      "rating": null,
      "sku_id": null,
      "brand": null,
      "promotion_tags": null,
      "service_tags": null,
      "availability": null,
      "delivery": null,
      "discount": null,
      "sponsored": null,
      "offers": null
    },
    {
      "position": 2,
      "markdown_offsets": null,
      "title": "Sailpage Pro",
      "url": "https://reviews.example.org/",
      "product_id": "item-2",
      "price": 155,
      "price_text": "$155.00",
      "currency": "USD",
      "seller": "Example Store",
      "platform": null,
      "image_url": "https://reviews.example.org/",
      "review_count": null,
      "label": "Does the most",
      "original_price": null,
      "rating": null,
      "sku_id": null,
      "brand": null,
      "promotion_tags": null,
      "service_tags": null,
      "availability": null,
      "delivery": null,
      "discount": null,
      "sponsored": null,
      "offers": null
    },
    // … 另有 2 条
  ],
  "images": [
    {
      "position": null,
      "markdown_offsets": null,
      "image_url": "https://guide.example.org/",
      "page_url": "https://guide.example.org/",
      "title": "Pinebridge",
      "site_name": null,
      "width": null,
      "height": null
    },
    {
      "position": null,
      "markdown_offsets": null,
      "image_url": "https://reviews.example.org/",
      "page_url": "https://reviews.example.org/",
      "title": "Sailpage",
      "site_name": null,
      "width": null,
      "height": null
    },
    // … 另有 3 条
  ],
  "places": null,
  "entities": [
    { "name": "Pinebridge", "type": "product" },
    { "name": "Sailpage", "type": "product" },
    // … 另有 2 条
  ],
  "thinking": null
}
```

[完整的返回在这个接口的页面上 →](https://dataxapi.com/zh/apis/chatgpt/answers/get.md)

## 相关

- [全部接口](https://dataxapi.com/zh/apis/): 目录里写明每个接口返回什么对象、多少钱。

## 其他对象

[Group-buy offer（拼单商品）对象](https://dataxapi.com/zh/docs/objects/group_offer/)、[Subsidy status（百亿补贴标记）对象](https://dataxapi.com/zh/docs/objects/subsidy_status/)、[Post（内容）对象](https://dataxapi.com/zh/docs/objects/post/)、[Comment（评论）对象](https://dataxapi.com/zh/docs/objects/comment/)、[Account（账号）对象](https://dataxapi.com/zh/docs/objects/account/)、[Trend（热点）对象](https://dataxapi.com/zh/docs/objects/trend/)、[Transcript（逐字稿）对象](https://dataxapi.com/zh/docs/objects/transcript/)、[Media files（视频和图片文件）对象](https://dataxapi.com/zh/docs/objects/media/)、[Music（音乐）对象](https://dataxapi.com/zh/docs/objects/music/)、[Creator rates（达人报价）对象](https://dataxapi.com/zh/docs/objects/creator_rates/)、[Community（社区）对象](https://dataxapi.com/zh/docs/objects/community/)、[Product（商品）对象](https://dataxapi.com/zh/docs/objects/product/)、[Review（评价）对象](https://dataxapi.com/zh/docs/objects/review/)、[Keyword index history（关键词指数历史）对象](https://dataxapi.com/zh/docs/objects/keyword_history/)、[Related keyword（关联词）对象](https://dataxapi.com/zh/docs/objects/keyword_related/)、[Keyword audience（关键词人群画像）对象](https://dataxapi.com/zh/docs/objects/keyword_audience/)、[Account recent change（账号近期变化）对象](https://dataxapi.com/zh/docs/objects/account_history/)、[Brand index history（品牌指数历史）对象](https://dataxapi.com/zh/docs/objects/brand_history/)、[Brand index averages（品牌指数均值）对象](https://dataxapi.com/zh/docs/objects/brand_metrics/)、[Creator（达人）对象](https://dataxapi.com/zh/docs/objects/creator/)、[Audience（粉丝画像）对象](https://dataxapi.com/zh/docs/objects/audience/)、[Xingtu creator metrics（星图达人传播数据）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_metrics/)、[Xingtu creator video（星图达人作品）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_post/)、[PGY creator metrics（蒲公英博主数据表现）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_metrics/)、[PGY creator note（蒲公英博主笔记）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_post/)、[PGY note detail（蒲公英笔记详情）对象](https://dataxapi.com/zh/docs/objects/pgy_note/)、[Ad（广告）对象](https://dataxapi.com/zh/docs/objects/ad/)、[Advertiser（广告主）对象](https://dataxapi.com/zh/docs/objects/advertiser/)、[Douyin trend-index creator metrics（巨量算数达人核心指标）对象](https://dataxapi.com/zh/docs/objects/index_creator_metrics/)、[Xingtu creator content keywords（星图达人内容热词）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_keywords/)、[Xingtu creator scores（星图达人指数）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_scores/)、[Xingtu creator content mix（星图达人内容分布）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_content_mix/)、[Xingtu creator conversion（星图达人转化能力）对象](https://dataxapi.com/zh/docs/objects/xingtu_creator_conversion/)、[Xingtu campaign（星图营销活动）对象](https://dataxapi.com/zh/docs/objects/xingtu_campaign/)、[Channels collection（视频号合集）对象](https://dataxapi.com/zh/docs/objects/channels_collection/)、[Channels share link（视频号分享链接）对象](https://dataxapi.com/zh/docs/objects/channels_share_link/)、[Topic（话题）对象](https://dataxapi.com/zh/docs/objects/topic/)、[Account owner（账号主体）对象](https://dataxapi.com/zh/docs/objects/account_owner/)、[Mini program（小程序）对象](https://dataxapi.com/zh/docs/objects/miniprogram/)、[Follower history（粉丝数变化）对象](https://dataxapi.com/zh/docs/objects/follower_history/)、[PGY creator costs and summary（蒲公英博主合作成本和数据概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_costs/)、[PGY creator follower summary（蒲公英博主粉丝概览）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_followers/)、[PGY creator core figures history（蒲公英博主核心数据趋势）对象](https://dataxapi.com/zh/docs/objects/pgy_creator_cost_history/)

---

最后核对于 2026-12-30 06:16 UTC。目录修订号 25282316053e765a。 [网页版](https://dataxapi.com/zh/docs/objects/ai_answer/)
