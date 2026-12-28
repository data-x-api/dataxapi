# Google 搜索结果 API 多少钱：5 家按每月 1 万次对比

每月查 1 万次 Google，各家实付最低 $9、最高 $150。DataXAPI 自然结果 $9.00，整页（还在问、相关搜索、视频、商品）$13.8，按次付，没有月费；这个月只查 1,000 次，就只付 $0.9。DataXAPI 这里用到的接口一次 $0.0003 起，失败不收费；别家的情况核对于 2026-12-22，出处列在页末。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词取 Google 自然搜索结果：名次、标题、链接和摘要，可指定国家、语言和城市，最多翻两页 | [`google_search.results.search`](../apis/google_search/results/search.md) | $0.0009 / 次 |
| 一次取 Google 美国搜索结果整页：自然结果和名次，加上大家还在问、相关搜索、视频和商品 | [`google_search.full.results.search`](../apis/google_search/full/results/search.md) | $0.00138 / 次 |
| 查一个搜索词在 Google 上有没有出现 AI 概览，取回概览全文和它引用的网页 | [`google_search.ai_overviews.get`](../apis/google_search/ai_overviews/get.md) | $0.00192 / 次 |
| 按关键词和城市取 Google 搜索给出的本地商户，一次 20 家，含地址、评分、评价数和经纬度 | [`google_search.local_results.search`](../apis/google_search/local_results/search.md) | $0.0003 / 次 |
| 按关键词搜 Google 新闻，返回标题、媒体、发布时间和链接，有摘要的带摘要，一次最多 20 条 | [`google_search.news.search`](../apis/google_search/news/search.md) | $0.0007 / 次 |
| 按关键词搜 Google 图片，返回原图链接、尺寸、缩略图和图片所在的网页，一次 20 张 | [`google_search.images.search`](../apis/google_search/images/search.md) | $0.0009 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 每月 1 万次，实付多少？

价格读于 2026 年 12 月 22 日各家价格页，都按“一次查询、第一页结果”算，选能装下这个量的最便宜一档，月费按整月付。第一次要付的钱和这个月用掉的钱分开列：包月的，没用完的次数也已经付了钱。

| 服务 | 第一次要付 | 查 1 万次，用掉 | 查 1,000 次，用掉 | 怎么计费 |
| --- | --- | --- | --- | --- |
| **DataXAPI** | 先用 $0.1 免费额度，之后最低充 $10 | $9.00（整页 $13.8） | $0.9（整页 $1.38） | 按次，没有月费 |
| Oxylabs | $15 | $15 | $15 | $15/月起，Google 不渲染 $1.00/千条 |
| SearchApi | $40 | $40 | $40 | $40/月含 1 万次 |
| HasData | $49 | $49 | $49 | $49/月含 2 万次 Google 结果 |
| SerpApi | $150（1,000 次的档 $25） | $150 | $25 | $25/月含 1,000 次，$75 含 5,000 次，$150 含 1.5 万次 |

## Google 官方的接口还能用吗？

Custom Search JSON API 已经不收新客户，老客户要在 2027 年 1 月 1 日前迁走。Google 推荐的替代 Vertex AI Search 最多搜 50 个指定网站，需要全网搜索的，它请你单独联系。

## 除了网页结果，还要看什么？

很多搜索最上面是 AI 概览。同一个 Key 可以把几种结果一起取：AI 概览每千次 $1.92，地图商户每千次 $0.3，新闻每千次 $0.7，图片每千次 $0.9。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Google 搜索结果，$0.0009 / 次
npx dataxapi call google_search.results.search 'query=ceramic pour over'

# Google 搜索结果整页（SERP），$0.00138 / 次
npx dataxapi call google_search.full.results.search 'query=coffee grinder'

# Google AI 概览（AI Overviews），$0.00192 / 次
npx dataxapi call google_search.ai_overviews.get 'prompt=What is the best CRM software for small businesses?'

# Google 搜索结果连取 5 页，花到上限就停，存成文件
npx dataxapi call google_search.results.search 'query=ceramic pour over' --pages 5 --max-spend 0.0045 --out 结果.json
```

AI 回答、生图、生视频这类接口，命令会先报价，你确认了才下单。

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/google_search/results/search" \
  --data-urlencode "query=ceramic pour over" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`google_search.results.search` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "32d6ed64-9eea-4fb4-bbb5-dd205ee141d8",
  "data": {
    "items": [
      {
        "url": "https://www.dataxapi.com/examples/1966862550875733",
        "title": "Ceramic pour over: a beginner's guide in 8 minutes",
        "position": 1,
        "snippet": "My honest take on ceramic pour over, a month in.",
        "related_searches": [
          "ceramic pour over for beginners",
          "ceramic pour over near me",
          // … 另有 6 条
        ]
      },
      // … 另有 7 条
    ]
  },
  "page": {
    "next_cursor": "c1.HRtsfIpQdMOrZSL80aDtTii1yREFc4HU0pi6GeU-",
    "cursor_expires_at": "2026-12-24T22:44:31.000Z",
    "has_more": true,
    "returned": 8
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.results.search",
    "result_status": "complete",
    "fetched_at": "2026-12-24T21:44:31.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": { "published_at": "capability", "excerpt": "capability" },
    "billing": {
      "amount": "0.0009",
      "currency": "USD",
      "balance_after": "9.9991"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-22。

- Google：Custom Search JSON API
- Oxylabs 价格页
- SearchApi 价格页
- HasData 价格页
- SerpApi 价格页

## 接着看

- [Google AI 概览（AI Overviews）怎么用 API 抓取？](../answers/google-ai-overviews-api.md)
- [DuckDuckGo 有搜索 API 吗？官方接口能拿到什么](../answers/duckduckgo-search-api.md)
- [怎么用程序检查我的产品有没有被 AI 推荐？](../answers/check-if-ai-recommends-your-brand.md)
- [各家 AI 爱引用哪些网站？57 道题、554 条回答实测](../answers/which-websites-ai-assistants-cite.md)
- [哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全](../answers/which-ai-assistants-have-an-answers-api.md)
- 各平台一张表：[AI 回答接口：DeepSeek、豆包、元宝、千问、文心、ChatGPT、Gemini、Perplexity 的回答和引用](../data-types/ai-answers.md)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/compare/google-serp-apis/
