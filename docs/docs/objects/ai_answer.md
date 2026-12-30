# AI answer and sources object

52 endpoints on 29 platforms return the AI answer and sources object with the same 169 fields, so code written for one platform reads the others unchanged. A call costs from $0.00156. It is a preview structure and may still change.

For machines: [ai_answer schema](https://dataxapi.com/openapi.json#/components/schemas/ai_answer), [openapi.json](https://dataxapi.com/openapi.json), [Object table (JSON)](https://api.dataxapi.com/v1/catalog/objects), [llms.txt](https://dataxapi.com/llms.txt)

## Fields

A field the platform cannot give is left out of the item and named in `meta.unavailable`. It is never filled with a guess or a zero.

| Field | Type | From view | Description |
| --- | --- | --- | --- |
| `prompt` | text | `compact` | Original question |
| `status` | text | `compact` | answered, no_answer when no answer was triggered, or an explicit refusal (refused): `answered`, `no_answer`, `refused` |
| `text` | text | `compact` | Answer text, null if absent |
| `search_queries` | list of text | `compact` | Search queries in original order, null if unavailable |
| `sources` | list of object | `compact` | Sources, null if unavailable, empty if there were none |
| `sources[].url` | link | `compact` | Source URL |
| `sources[].title` | text | `compact` | Source title |
| `sources[].usage` | text | `compact` | cited in the answer, found only in search, or unknown if the two cannot be distinguished: `cited`, `found`, `unknown` |
| `sources[].position` | integer | `standard` | Display order |
| `sources[].domain` | text | `standard` | Domain |
| `sources[].snippet` | text | `standard` | Source snippet |
| `sources[].site_name` | text | `standard` | Site name |
| `sources[].platform` | text | `standard` | Platform |
| `sources[].author` | text | `standard` | Author |
| `sources[].published_at` | text | `standard` | Publication date as shown |
| `sources[].quotes` | list of text | `standard` | Quoted passages |
| `sources[].anchors` | list of object | `standard` | Citation anchors |
| `sources[].anchors[].text` | text | `standard` | Anchor text |
| `sources[].anchors[].offset` | integer | `standard` | Character offset |
| `actual` | object | `compact` | Actual location, null for each unconfirmed field |
| `actual.country` | text | `compact` | Country code |
| `actual.region` | text | `compact` | Province or city |
| `follow_ups` | list of text | `standard` | Suggested follow-ups |
| `reasoning` | text | `standard` | Reasoning shown by the platform |
| `search_steps` | list of object | `standard` | Search steps |
| `search_steps[].queries` | list of text | `standard` | Queries |
| `search_steps[].results` | list of object | `standard` | Search results |
| `search_steps[].results[].url` | link | `standard` | URL |
| `search_steps[].results[].title` | text | `standard` | Title |
| `products` | list of object | `standard` | Product cards |
| `products[].position` | integer | `standard` | Display order |
| `products[].markdown_offsets` | list of integer | `standard` | Markdown offsets |
| `products[].title` | text | `standard` | Title |
| `products[].url` | link | `standard` | URL |
| `products[].product_id` | text | `standard` | Product ID |
| `products[].price` | number | `standard` | Price |
| `products[].price_text` | text | `standard` | Displayed price |
| `products[].currency` | text | `standard` | Currency |
| `products[].seller` | text | `standard` | Seller |
| `products[].platform` | text | `standard` | Platform |
| `products[].image_url` | link | `standard` | Image URL |
| `products[].review_count` | integer | `standard` | Review count |
| `products[].label` | text | `standard` | Label |
| `products[].original_price` | number | `standard` | Original price |
| `products[].rating` | number | `standard` | Rating |
| `products[].sku_id` | text | `standard` | SKU ID |
| `products[].brand` | text | `standard` | Brand |
| `products[].promotion_tags` | list of text | `standard` | Promotions |
| `products[].service_tags` | list of text | `standard` | Services |
| `products[].availability` | text | `standard` | Availability |
| `products[].delivery` | text | `standard` | Delivery |
| `products[].discount` | text | `standard` | Discount |
| `products[].sponsored` | yes/no | `standard` | Sponsored |
| `products[].offers` | list of object | `standard` | Seller offers |
| `products[].offers[].seller` | text | `standard` | Seller |
| `products[].offers[].price` | number | `standard` | Price |
| `products[].offers[].currency` | text | `standard` | Currency |
| `products[].offers[].price_text` | text | `standard` | Displayed price |
| `products[].offers[].url` | link | `standard` | URL |
| `products[].offers[].label` | text | `standard` | Label |
| `products[].offers[].available` | yes/no | `standard` | In stock |
| `videos` | list of object | `standard` | Videos |
| `videos[].position` | integer | `standard` | Display order |
| `videos[].markdown_offsets` | list of integer | `standard` | Markdown offsets |
| `videos[].title` | text | `standard` | Title |
| `videos[].url` | link | `standard` | URL |
| `videos[].platform` | text | `standard` | Platform |
| `videos[].author` | text | `standard` | Author |
| `videos[].published_at` | text | `standard` | Publication date as shown |
| `videos[].video_id` | text | `standard` | Video ID |
| `videos[].duration_seconds` | integer | `standard` | Duration in seconds |
| `videos[].views` | integer | `standard` | Views |
| `images` | list of object | `standard` | Images |
| `images[].position` | integer | `standard` | Display order |
| `images[].markdown_offsets` | list of integer | `standard` | Markdown offsets |
| `images[].image_url` | link | `standard` | Image URL |
| `images[].page_url` | link | `standard` | Source page |
| `images[].title` | text | `standard` | Title |
| `images[].site_name` | text | `standard` | Site name |
| `images[].width` | integer | `standard` | Width |
| `images[].height` | integer | `standard` | Height |
| `places` | list of object | `standard` | Local places |
| `places[].position` | integer | `standard` | Display order |
| `places[].name` | text | `standard` | Name |
| `places[].category` | text | `standard` | Category |
| `places[].address` | text | `standard` | Address |
| `places[].phone` | text | `standard` | Business phone |
| `places[].rating` | number | `standard` | Rating |
| `places[].review_count` | integer | `standard` | Review count |
| `places[].price_text` | text | `standard` | Displayed price |
| `places[].open_status` | text | `standard` | Open status |
| `places[].description` | text | `standard` | Description |
| `places[].website` | link | `standard` | Website |
| `places[].url` | link | `standard` | URL |
| `places[].latitude` | number | `standard` | Latitude |
| `places[].longitude` | number | `standard` | Longitude |
| `places[].image_url` | link | `standard` | Image URL |
| `live_rooms` | list of object | `standard` | Live streams |
| `live_rooms[].position` | integer | `standard` | Display order |
| `live_rooms[].platform` | text | `standard` | Platform |
| `live_rooms[].room_id` | text | `standard` | Room ID |
| `live_rooms[].title` | text | `standard` | Title |
| `live_rooms[].account` | text | `standard` | Host account |
| `live_rooms[].status` | text | `standard` | Stream status |
| `live_rooms[].products` | list of object | `standard` | Featured products |
| `live_rooms[].products[].product_id` | text | `standard` | Product ID |
| `live_rooms[].products[].title` | text | `standard` | Title |
| `live_rooms[].products[].sales_text` | text | `standard` | Sales as displayed |
| `local_deals` | list of object | `standard` | Local deals |
| `local_deals[].position` | integer | `standard` | Display order |
| `local_deals[].markdown_offsets` | list of integer | `standard` | Markdown offsets |
| `local_deals[].store_name` | text | `standard` | Store |
| `local_deals[].store_id` | text | `standard` | Store ID |
| `local_deals[].image_url` | link | `standard` | Image URL |
| `local_deals[].price_text` | text | `standard` | Displayed price |
| `local_deals[].price_per_person` | number | `standard` | Price per person |
| `local_deals[].currency` | text | `standard` | Currency |
| `local_deals[].review_count` | integer | `standard` | Review count |
| `local_deals[].platform` | text | `standard` | Platform |
| `local_deals[].package_count` | integer | `standard` | Package count |
| `local_deals[].packages` | list of object | `standard` | Packages |
| `local_deals[].packages[].product_id` | text | `standard` | Product ID |
| `local_deals[].packages[].title` | text | `standard` | Title |
| `local_deals[].packages[].price_text` | text | `standard` | Displayed price |
| `ads` | list of object | `standard` | Ads and consultation cards |
| `ads[].position` | integer | `standard` | Display order |
| `ads[].markdown_offsets` | list of integer | `standard` | Markdown offsets |
| `ads[].title` | text | `standard` | Title |
| `ads[].url` | link | `standard` | URL |
| `ads[].advertiser` | text | `standard` | Advertiser |
| `ads[].text` | text | `standard` | Ad text |
| `ads[].block` | text | `standard` | Placement |
| `ads[].sitelinks` | list of text | `standard` | Sitelinks |
| `ads[].badges` | list of text | `standard` | Badges |
| `entities` | list of object | `standard` | Entities |
| `entities[].name` | text | `standard` | Name |
| `entities[].type` | text | `standard` | Type |
| `search_page` | object | `full` | Search results accompanying the answer |
| `search_page.results` | list of object | `compact` | Organic results |
| `search_page.results[].position` | integer | `compact` | Position |
| `search_page.results[].title` | text | `compact` | Title |
| `search_page.results[].url` | link | `compact` | URL |
| `search_page.results[].domain` | text | `compact` | Domain |
| `search_page.results[].snippet` | text | `compact` | Snippet |
| `search_page.results[].published_at` | text | `compact` | Date |
| `search_page.features` | list of object | `compact` | Search engine blocks |
| `search_page.features[].type` | text | `compact` | Block type |
| `search_page.features[].title` | text | `compact` | Title |
| `search_page.features[].url` | link | `compact` | URL |
| `search_page.ads` | list of object | `compact` | Ads |
| `search_page.ads[].position` | integer | `compact` | Position |
| `search_page.ads[].title` | text | `compact` | Title |
| `search_page.ads[].url` | link | `compact` | URL |
| `search_page.ads[].advertiser` | text | `compact` | Advertiser |
| `search_page.ads[].text` | text | `compact` | Ad text |
| `search_page.ads[].block` | text | `compact` | Placement |
| `search_page.ads[].sitelinks` | list of text | `compact` | Sitelinks |
| `search_page.ads[].badges` | list of text | `compact` | Badges |
| `search_page.related_searches` | list of text | `compact` | Related searches |
| `search_page.people_also_ask` | list of text | `compact` | People also ask |
| `search_page.videos` | list of object | `compact` | Videos |
| `search_page.videos[].position` | integer | `compact` | Position |
| `search_page.videos[].title` | text | `compact` | Title |
| `search_page.videos[].url` | link | `compact` | URL |
| `search_page.videos[].platform` | text | `compact` | Platform |
| `search_page.videos[].author` | text | `compact` | Author |
| `search_page.videos[].published_at` | text | `compact` | Date |
| `search_page.videos[].duration_seconds` | integer | `compact` | Duration in seconds |
| `search_page.products` | list of object | `compact` | Products |
| `search_page.products[].position` | integer | `compact` | Position |
| `search_page.products[].title` | text | `compact` | Title |
| `search_page.products[].url` | link | `compact` | URL |
| `search_page.products[].product_id` | text | `compact` | Product ID |
| `search_page.products[].price` | number | `compact` | Price |
| `search_page.products[].price_text` | text | `compact` | Price text |
| `search_page.products[].original_price` | number | `compact` | Original price |
| `search_page.products[].currency` | text | `compact` | Currency |
| `search_page.products[].seller` | text | `compact` | Seller |
| `search_page.products[].brand` | text | `compact` | Brand |
| `search_page.products[].image_url` | link | `compact` | Image |
| `search_page.products[].review_count` | integer | `compact` | Review count |
| `search_page.products[].rating` | number | `compact` | Rating |
| `search_page.products[].sponsored` | yes/no | `compact` | Sponsored placement |
| `search_page.ai_summary` | object | `compact` | AI summary |
| `search_page.ai_summary.text` | text | `compact` | Text |
| `search_page.ai_summary.citations` | list of object | `compact` | Sources |
| `search_page.ai_summary.citations[].title` | text | `compact` | Title |
| `search_page.ai_summary.citations[].url` | link | `compact` | URL |
| `search_page.ai_summary.citations[].usage` | text | `compact` | Usage |
| `thinking` | yes/no | `compact` | Whether thinking was used, null if unknown |
| `share_url` | link | `standard` | Official share link when available |
| `screenshot` | object | `standard` | Full screenshot, retained for 7 days |
| `screenshot.url` | link | `standard` | Download URL |
| `screenshot.expires_at` | time | `standard` | Expiry time |

## What a platform cannot give

A platform stands against a field when none of its endpoints gives it.

| Field | Not available on |
| --- | --- |
| `follow_ups` | ChatGPT, DeepSeek, Qwen, Baidu, Copilot, Claude, Meta AI, Bing, Naver, Zhipu, Metaso, Ant Afu, Xiaohongshu (RedNote), Kimi, iFLYTEK Spark, Bing China, Weibo |
| `reasoning` | ChatGPT, Gemini, Perplexity, Google Search, Qwen, ERNIE, Doubao, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, Bing China, Weibo, Zhihu, WeChat Search |
| `search_steps[].queries` | ChatGPT, Gemini, Perplexity, Google Search, Qwen, ERNIE, Doubao, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, Bing China, Weibo, Zhihu, WeChat Search |
| `search_steps[].results[].url` | ChatGPT, Gemini, Perplexity, Google Search, Qwen, ERNIE, Doubao, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, Bing China, Weibo, Zhihu, WeChat Search |
| `search_steps[].results[].title` | ChatGPT, Gemini, Perplexity, Google Search, Qwen, ERNIE, Doubao, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].position` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].markdown_offsets` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].title` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].url` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].product_id` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].price` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].price_text` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].currency` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].seller` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].platform` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].image_url` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].review_count` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].label` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].original_price` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].rating` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].sku_id` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].brand` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].promotion_tags` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].service_tags` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].availability` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].delivery` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].discount` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].sponsored` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].offers[].seller` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].offers[].price` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].offers[].currency` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].offers[].price_text` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].offers[].url` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].offers[].label` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `products[].offers[].available` | Gemini, Perplexity, DeepSeek, Baidu, Copilot, Claude, Bing, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `videos[].position` | ChatGPT, Perplexity, Google Search, DeepSeek, Baidu, Copilot, Claude, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Zhihu, WeChat Search |
| `videos[].markdown_offsets` | ChatGPT, Perplexity, Google Search, DeepSeek, Baidu, Copilot, Claude, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Zhihu, WeChat Search |
| `videos[].title` | ChatGPT, Perplexity, Google Search, DeepSeek, Baidu, Copilot, Claude, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Zhihu, WeChat Search |
| `videos[].url` | ChatGPT, Perplexity, Google Search, DeepSeek, Baidu, Copilot, Claude, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Zhihu, WeChat Search |
| `videos[].platform` | ChatGPT, Perplexity, Google Search, DeepSeek, Baidu, Copilot, Claude, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Zhihu, WeChat Search |
| `videos[].author` | ChatGPT, Perplexity, Google Search, DeepSeek, Baidu, Copilot, Claude, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Zhihu, WeChat Search |
| `videos[].published_at` | ChatGPT, Perplexity, Google Search, DeepSeek, Baidu, Copilot, Claude, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Zhihu, WeChat Search |
| `videos[].video_id` | ChatGPT, Perplexity, Google Search, DeepSeek, Baidu, Copilot, Claude, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Zhihu, WeChat Search |
| `videos[].duration_seconds` | ChatGPT, Perplexity, Google Search, DeepSeek, Baidu, Copilot, Claude, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Zhihu, WeChat Search |
| `videos[].views` | ChatGPT, Perplexity, Google Search, DeepSeek, Baidu, Copilot, Claude, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Zhihu, WeChat Search |
| `images[].position` | Gemini, Perplexity, Google Search, DeepSeek, Doubao, Baidu, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Douyin, Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `images[].markdown_offsets` | Gemini, Perplexity, Google Search, DeepSeek, Doubao, Baidu, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Douyin, Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `images[].image_url` | Gemini, Perplexity, Google Search, DeepSeek, Doubao, Baidu, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Douyin, Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `images[].page_url` | Gemini, Perplexity, Google Search, DeepSeek, Doubao, Baidu, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Douyin, Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `images[].title` | Gemini, Perplexity, Google Search, DeepSeek, Doubao, Baidu, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Douyin, Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `images[].site_name` | Gemini, Perplexity, Google Search, DeepSeek, Doubao, Baidu, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Douyin, Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `images[].width` | Gemini, Perplexity, Google Search, DeepSeek, Doubao, Baidu, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Douyin, Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `images[].height` | Gemini, Perplexity, Google Search, DeepSeek, Doubao, Baidu, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Douyin, Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].position` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].name` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].category` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].address` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].phone` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].rating` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].review_count` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].price_text` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].open_status` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].description` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].website` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].url` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].latitude` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].longitude` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `places[].image_url` | Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `live_rooms[].position` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `live_rooms[].platform` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `live_rooms[].room_id` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `live_rooms[].title` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `live_rooms[].account` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `live_rooms[].status` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `live_rooms[].products[].product_id` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `live_rooms[].products[].title` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `live_rooms[].products[].sales_text` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `local_deals[].position` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `local_deals[].markdown_offsets` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `local_deals[].store_name` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `local_deals[].store_id` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `local_deals[].image_url` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `local_deals[].price_text` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `local_deals[].price_per_person` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `local_deals[].currency` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `local_deals[].review_count` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `local_deals[].platform` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `local_deals[].package_count` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `local_deals[].packages[].product_id` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `local_deals[].packages[].title` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `local_deals[].packages[].price_text` | ChatGPT, Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `ads[].position` | Gemini, Perplexity, Google Search, DeepSeek, Qwen, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `ads[].markdown_offsets` | Gemini, Perplexity, Google Search, DeepSeek, Qwen, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `ads[].title` | Gemini, Perplexity, Google Search, DeepSeek, Qwen, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `ads[].url` | Gemini, Perplexity, Google Search, DeepSeek, Qwen, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `ads[].advertiser` | Gemini, Perplexity, Google Search, DeepSeek, Qwen, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `ads[].text` | Gemini, Perplexity, Google Search, DeepSeek, Qwen, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `ads[].block` | Gemini, Perplexity, Google Search, DeepSeek, Qwen, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `ads[].sitelinks` | Gemini, Perplexity, Google Search, DeepSeek, Qwen, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `ads[].badges` | Gemini, Perplexity, Google Search, DeepSeek, Qwen, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `entities[].name` | Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Doubao, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `entities[].type` | Gemini, Perplexity, Google Search, DeepSeek, Qwen, ERNIE, Doubao, Baidu, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.results[].position` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.results[].title` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.results[].url` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.results[].domain` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.results[].snippet` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.results[].published_at` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.features[].type` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.features[].title` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.features[].url` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.ads[].position` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.ads[].title` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.ads[].url` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.ads[].advertiser` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.ads[].text` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.ads[].block` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.ads[].sitelinks` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.ads[].badges` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.related_searches` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.people_also_ask` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.videos[].position` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.videos[].title` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.videos[].url` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.videos[].platform` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.videos[].author` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.videos[].published_at` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.videos[].duration_seconds` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.products[].position` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.products[].title` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.products[].url` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.products[].product_id` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.products[].price` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.products[].price_text` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.products[].original_price` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.products[].currency` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.products[].seller` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.products[].brand` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.products[].image_url` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.products[].review_count` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.products[].rating` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.products[].sponsored` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.ai_summary.text` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.ai_summary.citations[].title` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.ai_summary.citations[].url` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `search_page.ai_summary.citations[].usage` | ChatGPT, Gemini, Perplexity, DeepSeek, Qwen, ERNIE, Doubao, Copilot, Claude, Yuanbao, Meta AI, Bing, Naver, Amazon, Zhipu, Metaso, Ant Afu, Quark, Douyin, Xiaohongshu (RedNote), Grok, Kimi, iFLYTEK Spark, Bing China, Weibo, Zhihu, WeChat Search |
| `share_url` | ChatGPT, Gemini, Perplexity, Google Search, Qwen, Baidu, Copilot, Claude, Meta AI, Bing, Naver, Amazon, Grok, Bing China, Weibo, Zhihu, WeChat Search |
| `screenshot.url` | Baidu, Copilot, Claude, Naver, Amazon, Zhipu, Metaso, iFLYTEK Spark, Zhihu |
| `screenshot.expires_at` | Baidu, Copilot, Claude, Naver, Amazon, Zhipu, Metaso, iFLYTEK Spark, Zhihu |

One endpoint may still leave out a field another gives: each endpoint's page lists what it cannot give, and every answer says so in `meta.unavailable`.

## Endpoints that return AI answer and sources

### ChatGPT

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [ChatGPT answers with citations](https://dataxapi.com/apis/chatgpt/answers/get.md) | `POST /v1/chatgpt/answers/get` | AI answer and sources | $0.00216 / call |
| [ChatGPT mobile web answers (full)](https://dataxapi.com/apis/chatgpt/full/answers/get.md) | `POST /v1/chatgpt/full/answers/get` | AI answer and sources | $0.0027 / call |

### Gemini

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Gemini answers with citations](https://dataxapi.com/apis/gemini/answers/get.md) | `POST /v1/gemini/answers/get` | AI answer and sources | $0.0027 / call |

### Perplexity

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Perplexity answers with citations](https://dataxapi.com/apis/perplexity/answers/get.md) | `POST /v1/perplexity/answers/get` | AI answer and sources | $0.00384 / call |
| [Perplexity Sonar API answers](https://dataxapi.com/apis/perplexity/api/answers/get.md) | `POST /v1/perplexity/api/answers/get` | AI answer and sources | $0.01104 / call |

### Google Search

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get.md) | `POST /v1/google_search/ai_overviews/get` | AI answer and sources | $0.00192 / call |
| [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get.md) | `POST /v1/google_search/ai_mode/get` | AI answer and sources | $0.00372 / call |
| [Google AI Overviews (full)](https://dataxapi.com/apis/google_search/full/ai_overviews/get.md) | `POST /v1/google_search/full/ai_overviews/get` | AI answer and sources | $0.00564 / call |

### DeepSeek

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [DeepSeek API answers with web search](https://dataxapi.com/apis/deepseek/answers/get.md) | `POST /v1/deepseek/answers/get` | AI answer and sources | $0.00768 / call |
| [DeepSeek app answers](https://dataxapi.com/apis/deepseek/app/answers/get.md) | `POST /v1/deepseek/app/answers/get` | AI answer and sources | $0.02652 / call |
| [DeepSeek web answers](https://dataxapi.com/apis/deepseek/web/answers/get.md) | `POST /v1/deepseek/web/answers/get` | AI answer and sources | $0.02292 / call |

### Qwen

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Qwen web answers](https://dataxapi.com/apis/qwen/answers/get.md) | `POST /v1/qwen/answers/get` | AI answer and sources | $0.0075 / call |
| [Qwen app answers](https://dataxapi.com/apis/qwen/app/answers/get.md) | `POST /v1/qwen/app/answers/get` | AI answer and sources | $0.02292 / call |
| [Qwen web answers with optional screenshots](https://dataxapi.com/apis/qwen/web/answers/get.md) | `POST /v1/qwen/web/answers/get` | AI answer and sources | $0.02292 / call |

### ERNIE

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [ERNIE web answers](https://dataxapi.com/apis/ernie/answers/get.md) | `POST /v1/ernie/answers/get` | AI answer and sources | $0.00252 / call |
| [ERNIE app answers](https://dataxapi.com/apis/ernie/app/answers/get.md) | `POST /v1/ernie/app/answers/get` | AI answer and sources | $0.02652 / call |
| [ERNIE web answers (full)](https://dataxapi.com/apis/ernie/full/answers/get.md) | `POST /v1/ernie/full/answers/get` | AI answer and sources | $0.0075 / call |
| [ERNIE web answers with optional screenshots](https://dataxapi.com/apis/ernie/web/answers/get.md) | `POST /v1/ernie/web/answers/get` | AI answer and sources | $0.02292 / call |

### Doubao

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Doubao web answers, signed out](https://dataxapi.com/apis/doubao/answers/get.md) | `POST /v1/doubao/answers/get` | AI answer and sources | $0.0075 / call |
| [Doubao web answers](https://dataxapi.com/apis/doubao/web/answers/get.md) | `POST /v1/doubao/web/answers/get` | AI answer and sources | $0.02292 / call |
| [Doubao app answers](https://dataxapi.com/apis/doubao/app/answers/get.md) | `POST /v1/doubao/app/answers/get` | AI answer and sources | $0.02292 / call |

### Baidu

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Baidu AI Search answers](https://dataxapi.com/apis/baidu/answers/get.md) | `POST /v1/baidu/answers/get` | AI answer and sources | $0.0075 / call |

### Copilot

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Copilot answers with citations](https://dataxapi.com/apis/copilot/answers/get.md) | `POST /v1/copilot/answers/get` | AI answer and sources | $0.00498 / call |

### Claude

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Claude answers with web search](https://dataxapi.com/apis/claude/answers/get.md) | `POST /v1/claude/answers/get` | AI answer and sources | $0.02268 / call |
| [Claude web answers](https://dataxapi.com/apis/claude/web/answers/get.md) | `POST /v1/claude/web/answers/get` | AI answer and sources | $0.00936 / call |

### Yuanbao

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Yuanbao web answers](https://dataxapi.com/apis/yuanbao/answers/get.md) | `POST /v1/yuanbao/answers/get` | AI answer and sources | $0.02292 / call |
| [Yuanbao app answers](https://dataxapi.com/apis/yuanbao/app/answers/get.md) | `POST /v1/yuanbao/app/answers/get` | AI answer and sources | $0.02292 / call |

### Meta AI

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Meta AI answers](https://dataxapi.com/apis/meta_ai/answers/get.md) | `POST /v1/meta_ai/answers/get` | AI answer and sources | $0.0045 / call |
| [Meta AI web answers (full)](https://dataxapi.com/apis/meta_ai/full/answers/get.md) | `POST /v1/meta_ai/full/answers/get` | AI answer and sources | $0.0045 / call |

### Bing

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Bing Copilot Search answers](https://dataxapi.com/apis/bing/copilot_search/get.md) | `POST /v1/bing/copilot_search/get` | AI answer and sources | $0.00156 / call |
| [Bing Copilot Search answers (full)](https://dataxapi.com/apis/bing/full/copilot_search/get.md) | `POST /v1/bing/full/copilot_search/get` | AI answer and sources | $0.00564 / call |

### Naver

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Naver AI Briefing](https://dataxapi.com/apis/naver/ai_briefing/get.md) | `POST /v1/naver/ai_briefing/get` | AI answer and sources | $0.00252 / call |
| [Naver AI Tab answers](https://dataxapi.com/apis/naver/ai_tab/get.md) | `POST /v1/naver/ai_tab/get` | AI answer and sources | $0.00252 / call |
| [Naver AI Briefing (full)](https://dataxapi.com/apis/naver/full/ai_briefing/get.md) | `POST /v1/naver/full/ai_briefing/get` | AI answer and sources | $0.00564 / call |
| [Naver AI Tab answers (full)](https://dataxapi.com/apis/naver/full/ai_tab/get.md) | `POST /v1/naver/full/ai_tab/get` | AI answer and sources | $0.00564 / call |

### Amazon

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Amazon AI shopping assistant answers](https://dataxapi.com/apis/amazon/assistant/get.md) | `POST /v1/amazon/assistant/get` | AI answer and sources | $0.01356 / call |

### Zhipu

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Zhipu AI answers](https://dataxapi.com/apis/zhipu/answers/get.md) | `POST /v1/zhipu/answers/get` | AI answer and sources | $0.07608 / call |

### Metaso

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Metaso AI search answers](https://dataxapi.com/apis/metaso/answers/get.md) | `POST /v1/metaso/answers/get` | AI answer and sources | $0.07608 / call |

### Ant Afu

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Ant Afu answers](https://dataxapi.com/apis/afu/answers/get.md) | `POST /v1/afu/answers/get` | AI answer and sources | $0.02652 / call |

### Quark

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Quark AI search answers](https://dataxapi.com/apis/quark/search/get.md) | `POST /v1/quark/search/get` | AI answer and sources | $0.02292 / call |
| [Quark chat answers](https://dataxapi.com/apis/quark/chat/get.md) | `POST /v1/quark/chat/get` | AI answer and sources | $0.02292 / call |

### Douyin

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get.md) | `POST /v1/douyin/ai_search/get` | AI answer and sources | $0.03036 / call |

### Xiaohongshu (RedNote)

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Xiaohongshu Diandian answers](https://dataxapi.com/apis/xiaohongshu/diandian/get.md) | `POST /v1/xiaohongshu/diandian/get` | AI answer and sources | $0.12684 / call |
| [Xiaohongshu Diandian app answers](https://dataxapi.com/apis/xiaohongshu/app/diandian/get.md) | `POST /v1/xiaohongshu/app/diandian/get` | AI answer and sources | $0.25356 / call |
| [Xiaohongshu Diandian web answers with screenshots](https://dataxapi.com/apis/xiaohongshu/web/diandian/get.md) | `POST /v1/xiaohongshu/web/diandian/get` | AI answer and sources | $0.25356 / call |

### Grok

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Grok web answers](https://dataxapi.com/apis/grok/answers/get.md) | `POST /v1/grok/answers/get` | AI answer and sources | $0.00522 / call |

### Kimi

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Kimi app answers](https://dataxapi.com/apis/kimi/app/answers/get.md) | `POST /v1/kimi/app/answers/get` | AI answer and sources | $0.02292 / call |

### iFLYTEK Spark

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [iFLYTEK Spark web answers](https://dataxapi.com/apis/spark/answers/get.md) | `POST /v1/spark/answers/get` | AI answer and sources | $0.07608 / call |

### Bing China

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Bing China AI Search answers](https://dataxapi.com/apis/bing_cn/ai_search/get.md) | `POST /v1/bing_cn/ai_search/get` | AI answer and sources | $0.02292 / call |

### Weibo

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Weibo AI Search answers and videos](https://dataxapi.com/apis/weibo/ai_search/get.md) | `POST /v1/weibo/ai_search/get` | AI answer and sources | $0.02292 / call |

### Zhihu

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [Zhihu Zhida answers and quotes](https://dataxapi.com/apis/zhihu/zhida/get.md) | `POST /v1/zhihu/zhida/get` | AI answer and sources | $0.00918 / call |

### WeChat Search

| Endpoint | Path | Returns | Price |
| --- | --- | --- | --- |
| [WeChat AI Search answers (beta)](https://dataxapi.com/apis/wechat/ai_search/get.md) | `POST /v1/wechat/ai_search/get` | AI answer and sources | $0.25356 / call |

## Example

One item from `chatgpt.answers.get`, as recorded 2026-12-22 12:00 UTC. Names, text, IDs and links are examples; the figures are as recorded.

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
    // … 10 more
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
    // … 2 more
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
    // … 3 more
  ],
  "places": null,
  "entities": [
    { "name": "Pinebridge", "type": "product" },
    { "name": "Sailpage", "type": "product" },
    // … 2 more
  ],
  "thinking": null
}
```

[The whole response is on the endpoint's page →](https://dataxapi.com/apis/chatgpt/answers/get.md)

## Related

- [All endpoints](https://dataxapi.com/apis/): The directory lists what every endpoint returns, with its price.

## Other objects

[Group-buy offer object](https://dataxapi.com/docs/objects/group_offer/), [Subsidy status object](https://dataxapi.com/docs/objects/subsidy_status/), [Post object](https://dataxapi.com/docs/objects/post/), [Comment object](https://dataxapi.com/docs/objects/comment/), [Account object](https://dataxapi.com/docs/objects/account/), [Trend object](https://dataxapi.com/docs/objects/trend/), [Transcript object](https://dataxapi.com/docs/objects/transcript/), [Media files object](https://dataxapi.com/docs/objects/media/), [Music object](https://dataxapi.com/docs/objects/music/), [Creator rates object](https://dataxapi.com/docs/objects/creator_rates/), [Community object](https://dataxapi.com/docs/objects/community/), [Product object](https://dataxapi.com/docs/objects/product/), [Review object](https://dataxapi.com/docs/objects/review/), [Keyword index history object](https://dataxapi.com/docs/objects/keyword_history/), [Related keyword object](https://dataxapi.com/docs/objects/keyword_related/), [Keyword audience object](https://dataxapi.com/docs/objects/keyword_audience/), [Account recent change object](https://dataxapi.com/docs/objects/account_history/), [Brand index history object](https://dataxapi.com/docs/objects/brand_history/), [Brand index averages object](https://dataxapi.com/docs/objects/brand_metrics/), [Creator object](https://dataxapi.com/docs/objects/creator/), [Audience object](https://dataxapi.com/docs/objects/audience/), [Xingtu creator metrics object](https://dataxapi.com/docs/objects/xingtu_creator_metrics/), [Xingtu creator video object](https://dataxapi.com/docs/objects/xingtu_creator_post/), [PGY creator metrics object](https://dataxapi.com/docs/objects/pgy_creator_metrics/), [PGY creator note object](https://dataxapi.com/docs/objects/pgy_creator_post/), [PGY note detail object](https://dataxapi.com/docs/objects/pgy_note/), [Ad object](https://dataxapi.com/docs/objects/ad/), [Advertiser object](https://dataxapi.com/docs/objects/advertiser/), [Douyin trend-index creator metrics object](https://dataxapi.com/docs/objects/index_creator_metrics/), [Xingtu creator content keywords object](https://dataxapi.com/docs/objects/xingtu_creator_keywords/), [Xingtu creator scores object](https://dataxapi.com/docs/objects/xingtu_creator_scores/), [Xingtu creator content mix object](https://dataxapi.com/docs/objects/xingtu_creator_content_mix/), [Xingtu creator conversion object](https://dataxapi.com/docs/objects/xingtu_creator_conversion/), [Xingtu campaign object](https://dataxapi.com/docs/objects/xingtu_campaign/), [Channels collection object](https://dataxapi.com/docs/objects/channels_collection/), [Channels share link object](https://dataxapi.com/docs/objects/channels_share_link/), [Topic object](https://dataxapi.com/docs/objects/topic/), [Account owner object](https://dataxapi.com/docs/objects/account_owner/), [Mini program object](https://dataxapi.com/docs/objects/miniprogram/), [Follower history object](https://dataxapi.com/docs/objects/follower_history/), [PGY creator costs and summary object](https://dataxapi.com/docs/objects/pgy_creator_costs/), [PGY creator follower summary object](https://dataxapi.com/docs/objects/pgy_creator_followers/), [PGY creator core figures history object](https://dataxapi.com/docs/objects/pgy_creator_cost_history/)

---

Last checked 2026-12-30 06:16 UTC. Catalog revision 25282316053e765a. [HTML version](https://dataxapi.com/docs/objects/ai_answer/)
