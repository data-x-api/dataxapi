# Google 学术有没有 API？怎么批量查论文和被引次数

Google 学术没有官方 API，也不提供批量访问。用 DataXAPI 按关键词查，一页 10 篇，带标题、年份、出处、被引次数、摘要和 PDF 链接，每次 $0.002，1,000 次 $2.00。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词搜 Google 学术，返回论文标题、年份、出处、被引次数、摘要和 PDF 链接 | [`google_search.scholar.search`](../apis/google_search/scholar/search.md) | $0.002 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 用 DataXAPI 查一次，拿回什么？

2026 年 12 月 17 日搜 attention is all you need，返回 10 篇，8 篇带 PDF 链接。前几条是：

| 论文 | 年份 | 被引 |
| --- | --- | --- |
| Attention is all you need | 2017 | 289,688 |
| Is Attention All You Need? | 2025 | 17 |
| Tensor product attention is all you need | 2026 | 66 |
| Attention is all you need in speech separation | 2021 | 1,207 |

## 要做文献综述，一批词要花多少？

先列 20 个关键词，每个词翻 5 页，一共 1,000 条结果，合计 $0.2。按标题去重，再按被引次数和年份排序，就是一份初筛清单。结果的顺序由 Google 学术决定，不是按被引次数排的，所以排序要自己做。

同名论文、预印本和正式发表版常常各占一条，被引数也分开算。去重时把标题统一成小写、去掉标点，再对年份，准确得多。

## 能交给 AI 做吗？

能。把 DataXAPI 的 MCP 接进 Claude、ChatGPT 或 Cursor，说一句：“在 Google 学术上查 retrieval augmented generation evaluation 近三年的论文，翻 3 页，去重后按被引次数列前 15 篇，带 PDF 链接，花费不超过 $0.02。”

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Google 学术搜索，$0.002 / 次
npx dataxapi call google_search.scholar.search 'query=ceramic pour over'
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/google_search/scholar/search" \
  --data-urlencode "query=ceramic pour over" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`google_search.scholar.search` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "dddf2654-22af-49e7-8eb3-12fa42610c1b",
  "data": {
    "items": [
      {
        "id": "1789570860271626",
        "title": "Ceramic pour over: a beginner's guide in 8 minutes",
        "url": "https://www.dataxapi.com/examples/1789570860271626",
        "year": 2017,
        "citations": 291327,
        "publication": "Northside Coffee - Field Research Letters, 2025",
        "pdf_url": "https://www.dataxapi.com/examples/1789570860271626",
        "snippet": "My honest take on ceramic pour over, a month in."
      },
      // … 另有 9 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 10
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.scholar.search",
    "result_status": "complete",
    "fetched_at": "2026-12-22T22:26:20.302Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
    "billing": {
      "amount": "0.002",
      "currency": "USD",
      "balance_after": "9.998"
    }
  }
}
```

## 让 AI 替你做

先把 DataXAPI 接进你的 AI，只接一次。WorkBuddy、Claude Code、Codex、Cursor 用一条命令：[免费注册](https://dataxapi.com/zh/signin/?button=gh-answers)，电脑装好 Node.js 20 以上，把客户端打开过一次再退出，在终端运行 `npx -y dataxapi@latest connect`，在浏览器里点同意，不用复制 Key。[ChatGPT、Claude 网页版、扣子、Dify 等各自怎么填](../integrations/README.md)。

接好以后，把这篇的链接和你的要求一起发给它，加一句“先报总价，我同意了再调用”。查接口和价格不花钱，只有取数收费。

## 出处

本页写到的别家的情况，都来自对方自己的页面和文档，读取于 2026-12-22。

- [Google 学术帮助：不提供批量访问](https://scholar.google.com/intl/en/scholar/help.html)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/google-scholar-api/
