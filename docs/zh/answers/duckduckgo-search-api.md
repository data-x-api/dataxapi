# DuckDuckGo 有搜索 API 吗？官方接口能拿到什么

DuckDuckGo 自己的公开接口只返回词条式的即时答案，不返回网页搜索结果。要网页结果，用 DataXAPI 按关键词查，一次 20 条，带名次、标题、链接和摘要，每次 $0.0015，支持 site: 限定网站。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词取 DuckDuckGo 的网页结果：名次、标题、链接和摘要，支持用 site: 限定网站，一次 20 条 | [`duckduckgo.results.search`](../apis/duckduckgo/results/search.md) | $0.0015 / 次 |
| 按关键词取 Google 自然搜索结果：名次、标题、链接和摘要，可指定国家、语言和城市，最多翻两页 | [`google_search.results.search`](../apis/google_search/results/search.md) | $0.0009 / 次 |
| 按关键词取 Brave 搜索的网页结果：名次、标题、链接和摘要，可指定国家，一次 20 条 | [`brave.results.search`](../apis/brave/results/search.md) | $0.0013 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 实测：同一个词，官方接口和 DataXAPI 各返回什么？

2026 年 12 月 22 日，两个词各查一次：

| 搜的词 | 官方 api.duckduckgo.com | DataXAPI |
| --- | --- | --- |
| python asyncio tutorial | 各项都是空的，没有结果 | 20 条网页，第 1 条是 realpython.com |
| python | 消歧义页，10 个相关主题 | 网页搜索结果 |

## 和 Google 的结果差多少？

差得很多。我们拿 10 个英文词两边各查一次，只看前 10 条：平均 2.3 个网站相同，1.6 个网址相同；第一名相同的只有 1 个词。所以看排名要分开看，别用一家代替另一家；给 AI 查资料，两家一起搜能多看到不少来源。

| 搜索结果接口 | 接口 | 一次返回 | 每次 |
| --- | --- | --- | --- |
| DuckDuckGo | [`duckduckgo.results.search`](../apis/duckduckgo/results/search.md) | 20 条 | $0.0015 |
| Google | [`google_search.results.search`](../apis/google_search/results/search.md) | 一页，可选国家、语言、城市 | $0.0009 |
| Brave | [`brave.results.search`](../apis/brave/results/search.md) | 最多 20 条，可选国家 | $0.0013 |

## 怎么用它盯一个网站被收录了什么？

在关键词里写 `site:example.com 你的词`，就只搜这个网站。每周查一次，存下名次和链接，就能看出新页有没有进 DuckDuckGo。50 个词每周一次，一个月 $0.3。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# DuckDuckGo 搜索结果，$0.0015 / 次
npx dataxapi call duckduckgo.results.search 'query=ceramic pour over'

# Google 搜索结果，$0.0009 / 次
npx dataxapi call google_search.results.search 'query=ceramic pour over'

# Brave 搜索结果，$0.0013 / 次
npx dataxapi call brave.results.search 'query=ceramic pour over'

# Google 搜索结果连取 5 页，花到上限就停，存成文件
npx dataxapi call google_search.results.search 'query=ceramic pour over' --pages 5 --max-spend 0.0045 --out 结果.json
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/duckduckgo/results/search" \
  --data-urlencode "query=ceramic pour over" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`duckduckgo.results.search` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "3ea4a1c5-3de3-4af4-839c-ccae4743a739",
  "data": {
    "items": [
      {
        "url": "https://www.dataxapi.com/examples/1516682496594170",
        "title": "I tried ceramic pour over for 30 days. Here is what happened",
        "position": 1,
        "snippet": "Everything I wish I knew about ceramic pour over before starting."
      },
      // … 另有 19 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 20
  },
  "warnings": [],
  "meta": {
    "capability": "duckduckgo.results.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:38:26.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {
      "published_at": "capability",
      "excerpt": "capability",
      "related_searches": "capability"
    },
    "billing": {
      "amount": "0.0015",
      "currency": "USD",
      "balance_after": "9.9985"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-22。

- [DuckDuckGo 即时答案接口](https://api.duckduckgo.com/?q=python&format=json)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/duckduckgo-search-api/
