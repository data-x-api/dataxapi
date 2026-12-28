# Google 专利有没有 API？按关键词批量查专利

Google 专利网站没有关键词搜索 API，官方给的是 BigQuery 里的公开数据集，要写 SQL。用 DataXAPI 直接按关键词查，一次 25 件，带公开号、申请人、发明人、申请日、公开日和 PDF 链接，每次 $0.0009。试用金 $0.1，按所选接口单价扣费，失败不收费。

## 用哪个接口，多少钱

| 取什么 | 接口 | 价格 |
|---|---|---|
| 按关键词搜 Google 专利，返回公开号、标题、申请人、发明人、申请日、公开日和 PDF 链接 | [`google_search.patents.search`](../apis/google_search/patents/search.md) | $0.0009 / 次 |

出错、超时不收费。参数和返回字段点接口编号看。

## 两条路怎么选？

看你是要全量分析，还是要按词找。

|  | BigQuery 公开数据集 | DataXAPI 专利搜索 |
| --- | --- | --- |
| 怎么查 | 写 SQL | 传关键词 |
| 要准备什么 | Google Cloud 项目和计费账号 | 一个 Key |
| 适合 | 几百万件专利的统计分析 | 查新、盯竞品、给 AI 找资料 |
| 费用 | 按扫描的数据量 | 每次 $0.0009，1,000 次 $0.9 |

## 用 DataXAPI 实查：“wireless charging”是谁在申请？

2026 年 12 月 17 日查一次，返回 25 件：美国 18 件、韩国 3 件、欧盟外观 2 件、欧洲和日本各 1 件；LG 电子 5 件，三星 6 件（写法有两种，合并前要先统一公司名）。18 件带 PDF 链接。申请日从 2018 年 4 月到 2025 年 10 月。

## 怎么盯竞品的新专利？

用“公司名 + 技术词”每周查一次，按公开号去重，只看上周之后公开的。专利从申请到公开通常要隔一段时间，所以看的是公开日 `published_at`，别用申请日判断“新不新”。20 组词每周一次，一个月 $0.072。

## 直接跑

先登录一次：`npx dataxapi login`，在浏览器里点同意，不用复制 Key。下面是示例参数，换成你自己的。

```bash
# Google 专利搜索，$0.0009 / 次
npx dataxapi call google_search.patents.search 'query=ceramic pour over'
```

不想装东西，用 cURL 也一样，Key 在[控制台](https://dataxapi.com/zh/console/?ref=gh-answers)拿：

```bash
curl -G "https://api.dataxapi.com/v1/google_search/patents/search" \
  --data-urlencode "query=ceramic pour over" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

## 返回长什么样

`google_search.patents.search` 录下的返回，数字和日期是真的，名称和文字是示意：

```jsonc
{
  "code": "ok",
  "request_id": "34dbc504-332b-414b-a229-67ea30d1341c",
  "data": {
    "items": [
      {
        "id": "1606613530579152",
        "title": "Ceramic pour over, explained start to finish",
        "url": "https://www.dataxapi.com/examples/1606613530579152",
        "filed_at": "2025-10-21T00:00:00.000Z",
        "published_at": "2025-10-27T00:00:00.000Z",
        "inventor": "Trail & Lens",
        "assignee": "Lumen Outdoor",
        "pdf_url": null,
        "snippet": null
      },
      // … 另有 24 条
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 25
  },
  "warnings": [],
  "meta": {
    "capability": "google_search.patents.search",
    "result_status": "complete",
    "fetched_at": "2026-12-17T23:39:00.000Z",
    "cached": false,
    "replayed": false,
    "unavailable": {},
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

- [Google Cloud：Google Patents 公开数据集](https://cloud.google.com/blog/topics/public-datasets/google-patents-public-datasets-connecting-public-paid-and-private-patent-data)

---

价格是 2026-12-28 的价目。官网上的这一篇：https://dataxapi.com/zh/answers/google-patents-api/
